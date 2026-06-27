import pytest
from src.benchmark.benchmarker import CryptoEngine

ALGORITHMS = ["rsa2048", "ecc_p256", "ml_kem_768", "ml_dsa_65"]

def test_keygen():
    for algo in ALGORITHMS:
        res = CryptoEngine.generate_keypair(algo)
        assert res["algorithm"] == algo
        assert "public_key_hex" in res
        assert "private_key_hex" in res
        assert res["public_key_size_bytes"] > 0
        assert res["private_key_size_bytes"] > 0
        assert res["generation_time_ms"] >= 0.0

def test_kem_flow():
    kem_algos = ["rsa2048", "ecc_p256", "ml_kem_768"]
    for algo in kem_algos:
        # Generate keys
        kp = CryptoEngine.generate_keypair(algo)
        pub_hex = kp["public_key_hex"]
        priv_hex = kp["private_key_hex"]
        
        # Encapsulate
        ct, secret_enc, t1 = CryptoEngine.encapsulate_or_encrypt(algo, pub_hex)
        assert len(ct) > 0
        assert len(secret_enc) == 32  # Negotiated secret is hashed to 32 bytes in our engine
        
        # Decapsulate
        secret_dec, t2 = CryptoEngine.decapsulate_or_decrypt(algo, ct.hex(), priv_hex)
        assert secret_enc == secret_dec

def test_signature_flow():
    sig_algos = ["rsa2048", "ecc_p256", "ml_dsa_65"]
    message = b"Test signature payload message"
    for algo in sig_algos:
        # Generate keys
        kp = CryptoEngine.generate_keypair(algo)
        pub_hex = kp["public_key_hex"]
        priv_hex = kp["private_key_hex"]
        
        # Sign
        sig, t1 = CryptoEngine.sign_message(algo, priv_hex, message)
        assert len(sig) > 0
        
        # Verify
        valid, t2 = CryptoEngine.verify_signature(algo, pub_hex, message, sig.hex())
        assert valid is True
        
        # Verify invalid message fails
        valid_bad, t3 = CryptoEngine.verify_signature(algo, pub_hex, b"Bad message", sig.hex())
        assert valid_bad is False
