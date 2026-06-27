# NIST Post-Quantum Cryptography Standards

## Overview
Post-quantum cryptography (PQC) refers to cryptographic algorithms (usually public-key algorithms) that are thought to be secure against a cryptanalytic attack by a quantum computer. This document details the standards finalized by the National Institute of Standards and Technology (NIST) in August 2024.

---

## The Core Math: Lattice-Based Cryptography
Most of the standardized PQC algorithms rely on lattice-based cryptography, specifically the hardness of the **Learning With Errors (LWE)** problem and its algebraic variants (Ring-LWE and Module-LWE).

### Learning With Errors (LWE)
Given a secret vector $s \in \mathbb{Z}_q^n$, a random matrix $A$, and an error vector $e$ with small coefficients, the LWE problem is to find $s$ given $(A, A\cdot s + e \pmod q)$. 
Without the error vector $e$, this is a simple system of linear equations solvable via Gaussian elimination. The addition of the small noise $e$ makes the problem computationally intractable for both classical and quantum computers when the dimensions are sufficiently large.

### Module-LWE (M-LWE)
M-LWE is a variant that operates over modules (vectors of polynomials over a ring) rather than integers. This structure enables much smaller key sizes and faster polynomial multiplication using the Number Theoretic Transform (NTT), which is the basis for ML-KEM and ML-DSA.

---

## Standardized Algorithms

### 1. ML-KEM (Module-Lattice-Based Key-Encapsulation Mechanism)
Standardized in FIPS 203. Based on the Kyber algorithm.
*   **Purpose:** Secure key exchange (replacing ECDH and RSA-OAEP).
*   **Mechanics:**
    1.  **KeyGen:** Generates a module-lattice public key and private key.
    2.  **Encapsulate:** Takes the public key and generates a random shared secret alongside a ciphertext.
    3.  **Decapsulate:** Takes the ciphertext and private key to recover the identical shared secret.
*   **Parameter Sets:**
    *   `ML-KEM-512`: Security equivalent to AES-128.
    *   `ML-KEM-768`: Security equivalent to AES-192. Recommended for general use.
    *   `ML-KEM-1024`: Security equivalent to AES-256. Recommended for high-security applications.

### 2. ML-DSA (Module-Lattice-Based Digital Signature Algorithm)
Standardized in FIPS 204. Based on the Dilithium algorithm.
*   **Purpose:** Identity verification and message authentication (replacing RSA-PSS and ECDSA).
*   **Mechanics:** Uses the "Fiat-Shamir with Aborts" framework. It generates signatures using short vectors and rejects/retries (aborts) if the signatures leak details about the private key.
*   **Parameter Sets:**
    *   `ML-DSA-44`: Security equivalent to AES-128.
    *   `ML-DSA-65`: Security equivalent to AES-192. Recommended for general use.
    *   `ML-DSA-87`: Security equivalent to AES-256.

---

## Performance and Key Size Trade-offs
A critical hurdle in PQC migration is the physical size of keys and ciphertexts/signatures:

| Algorithm | Public Key Size (Bytes) | Private Key Size (Bytes) | Ciphertext / Signature (Bytes) |
| :--- | :--- | :--- | :--- |
| **RSA-2048** (Classical) | 294 | 1,200 | 256 |
| **ECC P-256** (Classical) | 65 | 32 | 64 |
| **ML-KEM-768** (Quantum-Safe) | 1,184 | 2,400 | 1,088 |
| **ML-DSA-65** (Quantum-Safe) | 1,952 | 4,032 | 3,300 |

While lattice-based algorithms have larger key and ciphertext sizes, they are computationally highly efficient. Key generation and encapsulation can be up to 10 times faster than equivalent RSA operations because they rely on simple modular polynomial multiplication rather than exponentiation of large integers.
