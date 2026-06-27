from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "POST-QUANTUM CRYPTOGRAPHIC GATEWAY" in response.text

def test_api_generate_keys():
    response = client.post("/api/crypto/keys/generate", json={"algorithm": "ecc_p256"})
    assert response.status_code == 200
    data = response.json()
    assert data["algorithm"] == "ecc_p256"
    assert "public_key_hex" in data
    assert "private_key_hex" in data
    assert data["public_key_size_bytes"] > 0

def test_api_invalid_algorithm():
    response = client.post("/api/crypto/keys/generate", json={"algorithm": "invalid_algo"})
    assert response.status_code == 400
    assert "Unsupported algorithm" in response.json()["detail"]

def test_api_kem_flow():
    # 1. Keygen
    kg_res = client.post("/api/crypto/keys/generate", json={"algorithm": "ml_kem_768"})
    assert kg_res.status_code == 200
    keys = kg_res.json()
    
    # 2. Encapsulate
    enc_res = client.post("/api/crypto/encrypt", json={
        "algorithm": "ml_kem_768",
        "public_key_hex": keys["public_key_hex"]
    })
    assert enc_res.status_code == 200
    enc = enc_res.json()
    assert "ciphertext_hex" in enc
    assert "shared_secret_hex" in enc
    
    # 3. Decapsulate
    dec_res = client.post("/api/crypto/decrypt", json={
        "algorithm": "ml_kem_768",
        "ciphertext_hex": enc["ciphertext_hex"],
        "private_key_hex": keys["private_key_hex"]
    })
    assert dec_res.status_code == 200
    dec = dec_res.json()
    assert dec["shared_secret_hex"] == enc["shared_secret_hex"]

def test_api_sign_flow():
    # 1. Keygen
    kg_res = client.post("/api/crypto/keys/generate", json={"algorithm": "ml_dsa_65"})
    assert kg_res.status_code == 200
    keys = kg_res.json()
    
    # 2. Sign
    message = "Important financial transaction payload"
    sign_res = client.post("/api/crypto/sign", json={
        "algorithm": "ml_dsa_65",
        "private_key_hex": keys["private_key_hex"],
        "message": message
    })
    assert sign_res.status_code == 200
    sig = sign_res.json()
    assert "signature_hex" in sig
    
    # 3. Verify
    verify_res = client.post("/api/crypto/verify", json={
        "algorithm": "ml_dsa_65",
        "public_key_hex": keys["public_key_hex"],
        "message": message,
        "signature_hex": sig["signature_hex"]
    })
    assert verify_res.status_code == 200
    assert verify_res.json()["valid"] is True

def test_api_benchmark_run():
    response = client.post("/api/benchmark/run", json={"iterations": 2})
    assert response.status_code == 200
    data = response.json()
    assert data["iterations"] == 2
    assert len(data["results"]) > 0
    assert data["results"][0]["keygen_time_ms"] >= 0.0

def test_api_run_and_plot():
    response = client.post("/api/benchmark/run-and-plot?iterations=2")
    assert response.status_code == 200
    data = response.json()
    assert data["iterations"] == 2
    assert len(data["plots"]) == 3
    assert data["plots"][0].endswith(".png")
