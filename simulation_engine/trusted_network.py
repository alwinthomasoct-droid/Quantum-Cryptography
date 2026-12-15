"""
Trusted-Node QKD Network Simulation Engine.
Inspired by the isometric Alice-Charlie-Bob architectural relay layout:
- Physical links generate point-to-point BB84 keys between adjacent nodes.
- To establish an end-to-end key K_AB across untrusted distances, trusted relay nodes
  XOR-forward the session key: C_relay = K_session XOR K_link.
- Explicitly audits trust assumptions: every intermediate node briefly possesses K_session in plaintext.
"""
from collections import deque
import hashlib
import numpy as np
from .bb84 import run_bb84


DEFAULT_NODES = [
    {"id": "Alice", "role": "endpoint", "x": 18, "y": 55, "status": "online", "trusted": True},
    {"id": "Charlie", "role": "trusted_relay", "x": 65, "y": 72, "status": "online", "trusted": True},
    {"id": "Bob", "role": "endpoint", "x": 78, "y": 22, "status": "online", "trusted": True},
]

DEFAULT_LINKS = [
    {"from": "Alice", "to": "Charlie", "distance_m": 12.0, "noise": 0.01, "eve": 0.0},
    {"from": "Charlie", "to": "Bob", "distance_m": 14.0, "noise": 0.01, "eve": 0.0},
]


def find_route(nodes: list[dict], links: list[dict], source: str, target: str) -> list[str]:
    """Find shortest path of online nodes between source and target using BFS."""
    online_ids = {n["id"] for n in nodes if n.get("status", "online") == "online"}
    if source not in online_ids or target not in online_ids:
        return []
    adj: dict[str, list[str]] = {nid: [] for nid in online_ids}
    for lnk in links:
        u, v = lnk["from"], lnk["to"]
        if u in online_ids and v in online_ids:
            adj[u].append(v)
            adj[v].append(u)

    q = deque([[source]])
    visited = {source}
    while q:
        path = q.popleft()
        cur = path[-1]
        if cur == target:
            return path
        for nxt in adj.get(cur, []):
            if nxt not in visited:
                visited.add(nxt)
                q.append(path + [nxt])
    return []


def simulate_trusted_network_relay(
    nodes: list[dict] | None = None,
    links: list[dict] | None = None,
    source: str = "Alice",
    target: str = "Bob",
    qubits_per_hop: int = 96,
    seed: int | None = None,
) -> dict:
    """
    Simulate hop-by-hop QKD key generation and trusted-node XOR key forwarding.
    """
    nodes = nodes if nodes is not None else [dict(n) for n in DEFAULT_NODES]
    links = links if links is not None else [dict(l) for l in DEFAULT_LINKS]

    if seed is None:
        seed = int(np.random.SeedSequence().entropy % (2**31 - 1))
    rng = np.random.default_rng(seed)

    route = find_route(nodes, links, source, target)
    if len(route) < 2:
        return {
            "success": False,
            "error": f"No online QKD path found between {source} and {target}.",
            "route": route,
            "hops": [],
        }

    # Generate an end-to-end random session key at Alice (128-bit hex)
    session_key_bytes = bytes(int(x) for x in rng.integers(0, 256, size=16))
    session_key_hex = session_key_bytes.hex()

    link_lookup = {}
    for lnk in links:
        link_lookup[(lnk["from"], lnk["to"])] = lnk
        link_lookup[(lnk["to"], lnk["from"])] = lnk

    hops = []
    compromised_trust_nodes = []
    aborted = False

    for idx in range(len(route) - 1):
        u, v = route[idx], route[idx + 1]
        lnk = link_lookup.get((u, v), {"distance_m": 10.0, "noise": 0.01, "eve": 0.0})
        hop_res = run_bb84(
            num_qubits=qubits_per_hop,
            eve_intercept_prob=float(lnk.get("eve", 0.0)),
            channel_noise_prob=float(lnk.get("noise", 0.01)),
            seed=seed + idx + 1,
        )
        hop_aborted = hop_res["metrics"]["aborted"] or hop_res["metrics"]["final_secret_key_bits"] == 0
        if hop_aborted:
            aborted = True

        # Derive 16-byte link mask from hop QKD key for educational OTP relay demo
        link_key_material = hashlib.sha256(
            (hop_res["keys"]["final_key_hex"] or f"aborted-{idx}").encode("utf-8")
        ).digest()[:16]
        masked_transport = bytes(a ^ b for a, b in zip(session_key_bytes, link_key_material)).hex()

        if idx > 0:
            compromised_trust_nodes.append(u)

        hops.append({
            "hop_index": idx + 1,
            "from": u,
            "to": v,
            "distance_m": lnk.get("distance_m", 10.0),
            "qber_pct": hop_res["metrics"]["qber_estimated_pct"],
            "sifted_bits": hop_res["metrics"]["sifted_length"],
            "final_link_key_bits": hop_res["metrics"]["final_secret_key_bits"],
            "link_status": hop_res["metrics"]["security_status"],
            "encrypted_relay_token_preview": masked_transport[:16] + "...",
            "aborted": hop_aborted,
        })

    return {
        "success": not aborted,
        "seed": int(seed),
        "source": source,
        "target": target,
        "route": route,
        "intermediate_trusted_relays": compromised_trust_nodes,
        "hops": hops,
        "session_key_fingerprint": hashlib.sha256(session_key_bytes).hexdigest()[:16],
        "trust_warning": (
            f"Trusted-node assumption: Intermediate node(s) {compromised_trust_nodes or ['None (direct link)']} "
            "decrypt and re-encrypt the session key in classical memory. Physical security of every relay "
            "facility is mandatory until quantum repeaters replace trusted relays."
        ),
    }
