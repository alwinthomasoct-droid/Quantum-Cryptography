"""
Authenticated Encryption & Key Derivation Helpers for Secure Communication Centre.
Uses standard HKDF-SHA256 + AES-256-GCM from the Python `cryptography` library.
Never implements custom/homemade ciphers.
"""
import base64
import hashlib
import os
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDF


def derive_aes256_key_from_qkd(qkd_final_hex: str, salt_hex: str | None = None, context: str = "qslab-aes256-gcm") -> dict:
    """
    Derive a 256-bit (32-byte) AES-GCM key from a privacy-amplified QKD key using HKDF-SHA256.
    """
    if not qkd_final_hex or len(qkd_final_hex) < 8:
        raise ValueError("Insufficient privacy-amplified QKD key material. Run QKD with QBER <= 11% first.")

    ikm = bytes.fromhex(qkd_final_hex)
    salt = bytes.fromhex(salt_hex) if salt_hex else os.urandom(16)

    hkdf = HKDF(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        info=context.encode("utf-8"),
    )
    aes_key = hkdf.derive(ikm)
    return {
        "aes_key_hex": aes_key.hex(),
        "salt_hex": salt.hex(),
        "key_fingerprint": hashlib.sha256(aes_key).hexdigest()[:16],
        "algorithm": "HKDF-SHA256 -> AES-256-GCM",
    }


def encrypt_message_aes_gcm(plaintext: str, aes_key_hex: str, aad_text: str = "QSLAB-SESSION-V1") -> dict:
    """Encrypt UTF-8 plaintext using AES-256-GCM with a fresh 96-bit random IV/nonce."""
    key = bytes.fromhex(aes_key_hex)
    if len(key) != 32:
        raise ValueError("AES-256-GCM requires a 32-byte (256-bit) key.")
    nonce = os.urandom(12)
    aesgcm = AESGCM(key)
    ct = aesgcm.encrypt(nonce, plaintext.encode("utf-8"), aad_text.encode("utf-8"))
    return {
        "nonce_b64": base64.b64encode(nonce).decode("ascii"),
        "ciphertext_b64": base64.b64encode(ct).decode("ascii"),
        "aad": aad_text,
        "cipher": "AES-256-GCM",
    }


def decrypt_message_aes_gcm(ciphertext_b64: str, nonce_b64: str, aes_key_hex: str, aad_text: str = "QSLAB-SESSION-V1") -> str:
    """Decrypt and authenticate AES-256-GCM ciphertext."""
    key = bytes.fromhex(aes_key_hex)
    nonce = base64.b64decode(nonce_b64)
    ct = base64.b64decode(ciphertext_b64)
    aesgcm = AESGCM(key)
    pt = aesgcm.decrypt(nonce, ct, aad_text.encode("utf-8"))
    return pt.decode("utf-8")
