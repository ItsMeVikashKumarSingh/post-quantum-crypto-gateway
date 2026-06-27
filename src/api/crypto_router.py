from fastapi import APIRouter, HTTPException
from src.benchmark.models import (
    KeyGenRequest, KeyGenResponse,
    EncapsulateRequest, EncapsulateResponse,
    DecapsulateRequest, DecapsulateResponse,
    SignRequest, SignResponse,
    VerifyRequest, VerifyResponse
)
from src.benchmark.benchmarker import CryptoEngine

router = APIRouter(prefix="/api/crypto", tags=["Cryptography Playground"])

@router.post("/keys/generate", response_model=KeyGenResponse)
def generate_keys(request: KeyGenRequest):
    try:
        res = CryptoEngine.generate_keypair(request.algorithm)
        return KeyGenResponse(**res)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Key generation failed: {str(e)}")

@router.post("/encrypt", response_model=EncapsulateResponse)
def encrypt(request: EncapsulateRequest):
    try:
        ct, secret, time_ms = CryptoEngine.encapsulate_or_encrypt(request.algorithm, request.public_key_hex)
        return EncapsulateResponse(
            ciphertext_hex=ct.hex(),
            shared_secret_hex=secret.hex(),
            ciphertext_size_bytes=len(ct),
            encapsulation_time_ms=time_ms
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Encapsulation failed: {str(e)}")

@router.post("/decrypt", response_model=DecapsulateResponse)
def decrypt(request: DecapsulateRequest):
    try:
        secret, time_ms = CryptoEngine.decapsulate_or_decrypt(
            request.algorithm, request.ciphertext_hex, request.private_key_hex
        )
        return DecapsulateResponse(
            shared_secret_hex=secret.hex(),
            decapsulation_time_ms=time_ms
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Decapsulation failed: {str(e)}")

@router.post("/sign", response_model=SignResponse)
def sign(request: SignRequest):
    try:
        sig, time_ms = CryptoEngine.sign_message(
            request.algorithm, request.private_key_hex, request.message.encode("utf-8")
        )
        return SignResponse(
            signature_hex=sig.hex(),
            signature_size_bytes=len(sig),
            signing_time_ms=time_ms
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Signing failed: {str(e)}")

@router.post("/verify", response_model=VerifyResponse)
def verify(request: VerifyRequest):
    try:
        valid, time_ms = CryptoEngine.verify_signature(
            request.algorithm, request.public_key_hex, request.message.encode("utf-8"), request.signature_hex
        )
        return VerifyResponse(
            valid=valid,
            verification_time_ms=time_ms
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Verification failed: {str(e)}")
