from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class KeyGenRequest(BaseModel):
    algorithm: str = Field(..., description="Name of the cryptographic algorithm (e.g., 'rsa2048', 'ecc_p256', 'ml_kem_768', 'ml_dsa_65')")

class KeyGenResponse(BaseModel):
    algorithm: str
    public_key_hex: str
    private_key_hex: str
    public_key_size_bytes: int
    private_key_size_bytes: int
    generation_time_ms: float

class EncapsulateRequest(BaseModel):
    algorithm: str
    public_key_hex: str

class EncapsulateResponse(BaseModel):
    ciphertext_hex: str
    shared_secret_hex: str
    ciphertext_size_bytes: int
    encapsulation_time_ms: float

class DecapsulateRequest(BaseModel):
    algorithm: str
    ciphertext_hex: str
    private_key_hex: str

class DecapsulateResponse(BaseModel):
    shared_secret_hex: str
    decapsulation_time_ms: float

class SignRequest(BaseModel):
    algorithm: str
    private_key_hex: str
    message: str

class SignResponse(BaseModel):
    signature_hex: str
    signature_size_bytes: int
    signing_time_ms: float

class VerifyRequest(BaseModel):
    algorithm: str
    public_key_hex: str
    message: str
    signature_hex: str

class VerifyResponse(BaseModel):
    valid: bool
    verification_time_ms: float

class BenchmarkRequest(BaseModel):
    iterations: int = Field(50, ge=1, le=1000, description="Number of times to run the cryptographic operations")

class AlgorithmBenchmarkResult(BaseModel):
    algorithm: str
    category: str  # 'kem' or 'sig'
    keygen_time_ms: float
    encrypt_sign_time_ms: float
    decrypt_verify_time_ms: float
    pub_key_size_bytes: int
    priv_key_size_bytes: int
    output_size_bytes: int

class BenchmarkResponse(BaseModel):
    iterations: int
    results: List[AlgorithmBenchmarkResult]
