---
title: Quantum Research
emoji: 🔐
colorFrom: indigo
colorTo: purple
sdk: docker
app_port: 7860
pinned: false
---

# Post-Quantum Cryptographic Migration Portal

[![Live Demo](https://img.shields.io/badge/Live%20Demo-Hugging%20Face%20Spaces-blue)](https://huggingface.co/spaces/itsmevikashkumarsingh/quantum-research)
[![Web Portal](https://img.shields.io/badge/Web%20Portal-Direct%20Link-green)](https://itsmevikashkumarsingh-quantum-research.hf.space)

A research-oriented cryptographic evaluation engine and dashboard designed to analyze key size overheads, evaluate transaction latencies, and simulate post-quantum cryptography (PQC) migration pathways. This portal compares NIST-standardized lattice-based algorithms against legacy classical primitives.

---

## Introduction

As quantum computing architectures advance, they pose an existential threat to modern secure communications. This portal provides an interactive evaluation suite to prototype and benchmark the next generation of quantum-safe cryptographic primitives against classical algorithms. 

By comparing Module-Lattice-Based Key-Encapsulation (ML-KEM) and Digital Signature Algorithms (ML-DSA) against classical RSA and Elliptic Curve Cryptography (ECC), this framework illustrates the trade-offs of post-quantum migration.

---

## Problem Statement

Modern public-key cryptography (RSA, ECDH, ECDSA) relies on the computational difficulty of prime factorization and discrete logarithms. 
*   **Shor's Algorithm:** A sufficiently large quantum computer running Shor's algorithm can solve these mathematical assumptions in polynomial time, rendering RSA and ECC obsolete.
*   **Store Now, Decrypt Later (SNDL):** Adversaries are actively intercepting and storing encrypted data today. Once cryptanalytically relevant quantum computers (CRQC) are built, this data will be decrypted retrospectively. 
*   **The Migration Deadline:** Systems securing long-term sensitive data, customer records, and transaction histories must migrate to quantum-safe structures immediately.

---

## NIST PQC Standards

In August 2024, the National Institute of Standards and Technology (NIST) released its finalized Federal Information Processing Standards (FIPS) for post-quantum cryptography:
1.  **ML-KEM (FIPS 203):** Standardized Module-Lattice-Based Key-Encapsulation Mechanism (derived from CRYSTALS-Kyber). Replaces classical Diffie-Hellman and RSA key transport.
2.  **ML-DSA (FIPS 204):** Standardized Module-Lattice-Based Digital Signature Algorithm (derived from CRYSTALS-Dilithium). Replaces RSA and ECDSA signatures.

These schemes derive security from the hardness of high-dimensional geometric lattice problems (specifically Module Learning With Errors, or M-LWE), which are currently thought to be secure against both classical and quantum attacks.

---

## Architecture Diagram

The diagram below illustrates the flow of cryptographic operations, REST endpoints, and plotting pipelines:

```mermaid
graph TD
    User([User / Browser]) <-->|HTTPS / REST| API[FastAPI Server]
    subgraph Backend Container
        API <--> Router[API Routers]
        Router <--> Engine[Crypto Engine]
        Engine <-->|Local C-Bindings| OQS[liboqs C Library]
        Engine <-->|DER Serialization| Cryptography[cryptography python library]
        Router <--> Plotter[Matplotlib Plotter]
        Plotter -->|Saves Static Charts| Static[Static Assets Directory]
        API -->|Serves Dashboard Template| UI[Jinja2 HTML Templates]
    end
    UI <-->|Fetches Live Analytics| API
```

---

## Implementation

The system is designed as a modular Python backend running FastAPI, backed by native C bindings:
*   **Core Native Bindings:** Invokes the `liboqs` C library via python wrappers to run optimized, hardware-accelerated lattice calculations.
*   **Classical Layer:** Uses the Python `cryptography` package to serialize RSA and Elliptic Curve keys into standard Distinguished Encoding Rules (DER) formats for accurate size measurements.
*   **Interactive Simulation Console:** A live web terminal records and prints cryptographic trace logs (hex values, exact sizes, execution speeds) dynamically as operations run in the sandbox.

---

## Performance Results & Comparison Tables

Lattice-based algorithms provide fast processing speeds but introduce significant key and signature size overheads:

| Cryptographic Primitive | Mathematical Basis | Public Key Size | Private Key Size | Ciphertext / Signature |
| :--- | :--- | :--- | :--- | :--- |
| **ECC P-256** (Classical) | Discrete Logarithms | 65 Bytes | 32 Bytes | 64 Bytes (Sig) |
| **RSA-2048** (Classical) | Prime Factorization | 294 Bytes | 1,200 Bytes | 256 Bytes (Ct) |
| **ML-KEM-768** (Post-Quantum)| Module-LWE | 1,184 Bytes | 2,400 Bytes | 1,088 Bytes (Ct) |
| **ML-DSA-65** (Post-Quantum) | Module-LWE | 1,952 Bytes | 4,032 Bytes | 3,300 Bytes (Sig) |

*   **Key Size Overhead:** Public keys for ML-KEM-768 are ~4x larger than RSA-2048 and ~18x larger than ECC P-256. This requires networks to support larger MTU packets.
*   **Computational Latencies:** Despite larger keys, lattice operations are significantly faster than RSA. Key generation and encapsulation bypass modular exponentiation of large primes in favor of polynomial arithmetic, resulting in up to 10x faster execution.

---

## Banking Use Cases

Integrating post-quantum primitives is critical for securing financial infrastructure:
1.  **SWIFT and Interbank Messaging:** Secure transfer systems must transition to hybrid key agreements (e.g., combining ECDH with ML-KEM) to prevent historical message capture and retrospective decryption.
2.  **Central Bank Digital Currencies (CBDC):** Ledger validation, block signing, and wallet authentication must adopt ML-DSA signatures to maintain long-term ledger security.
3.  **Real-Time Gross Settlement (RTGS):** Interbank payment authorization lines must transition to quantum-safe structures to protect transaction authorization channels.

---

## Future Scope

1.  **Hybrid Protocols (TLS 1.3):** Incorporate dual-algorithm handshakes (such as X25519 + ML-KEM-768) to protect communications even if one mathematical assumption is compromised.
2.  **Stateful Signatures (LMS/XMSS):** Implement hash-based signature schemes (FIPS 208) for firmware verification and cold boot records.
3.  **Hardware Accelerator Offloading:** Benchmark performance under specific CPU extensions (AVX2, ARM Neon) to optimize processing on cloud nodes.

---

## How to Run

### Docker Deployment (Recommended)
This approach builds the native C dependencies locally.
1.  Verify Docker Desktop is running on your host system.
2.  Launch the application using Docker Compose:
    ```bash
    docker compose up --build -d
    ```
3.  Open `http://localhost:8000` to access the interactive dashboard.

---

## Deployment on Free Cloud Platforms (Render)

Render's free tier does not support custom Docker builds. However, the portal includes an automatic fallback mechanism. If `liboqs` is not detected, the application runs using simulated NIST parameters. This enables successful deployment as a standard Python service on Render's free tier.

### Render Setup Steps
1.  Fork this repository to your GitHub account.
2.  Log in to your [Render Dashboard](https://dashboard.render.com/) and click **New > Web Service**.
3.  Connect your GitHub repository.
4.  Configure the service details:
    *   **Runtime:** `Python 3` (or `Python`)
    *   **Build Command:** `pip install -r requirements.txt`
    *   **Start Command:** `uvicorn src.main:app --host 0.0.0.0 --port $PORT`
5.  Add the following Environment Variable to optimize execution:
    *   `OQS_AVAILABLE` = `False`
6.  Click **Deploy Web Service**. Render will install the dependencies and expose your dashboard.
