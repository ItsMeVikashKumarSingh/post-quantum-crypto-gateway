import matplotlib
matplotlib.use('Agg')  # Use non-interactive background for web servers
import matplotlib.pyplot as plt
import numpy as np
import os
from typing import List, Dict, Any

class CryptoPlotter:
    @staticmethod
    def generate_all_plots(results: List[Dict[str, Any]], output_dir: str):
        """
        Generates and saves three comparative benchmark plots:
        1. Key Sizes (Logarithmic scale due to PQC vs Classical size variance)
        2. Key Generation Speed (ms)
        3. Encrypt/Sign & Decrypt/Verify Speeds (ms)
        """
        os.makedirs(output_dir, exist_ok=True)
        
        # Set modern dark styling for plotting
        plt.style.use('dark_background')
        plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
        plt.rcParams['font.family'] = 'sans-serif'
        
        # Split results into KEM and Signature categories for clean comparison
        kem_results = [r for r in results if r["category"] == "kem"]
        sig_results = [r for r in results if r["category"] == "sig"]
        
        CryptoPlotter._plot_key_sizes(kem_results, sig_results, os.path.join(output_dir, "key_sizes.png"))
        CryptoPlotter._plot_keygen_speed(kem_results, sig_results, os.path.join(output_dir, "keygen_speed.png"))
        CryptoPlotter._plot_operation_speeds(kem_results, sig_results, os.path.join(output_dir, "operations_speed.png"))

    @staticmethod
    def _plot_key_sizes(kem_res: list, sig_res: list, path: str):
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
        
        # KEM Key Sizes
        kem_algos = [r["algorithm"].upper() for r in kem_res]
        pub_sizes = [r["pub_key_size_bytes"] for r in kem_res]
        priv_sizes = [r["priv_key_size_bytes"] for r in kem_res]
        
        x = np.arange(len(kem_algos))
        width = 0.35
        
        ax1.bar(x - width/2, pub_sizes, width, label='Public Key', color='#3b82f6')
        ax1.bar(x + width/2, priv_sizes, width, label='Private Key', color='#10b981')
        ax1.set_ylabel('Size (Bytes) - Log Scale')
        ax1.set_title('KEM Key Sizes Comparison')
        ax1.set_xticks(x)
        ax1.set_xticklabels(kem_algos, rotation=45, ha='right')
        ax1.set_yscale('log')
        ax1.legend()
        ax1.grid(True, linestyle='--', alpha=0.3)
        
        # Sig Key Sizes
        sig_algos = [r["algorithm"].upper() for r in sig_res]
        pub_sizes_sig = [r["pub_key_size_bytes"] for r in sig_res]
        priv_sizes_sig = [r["priv_key_size_bytes"] for r in sig_res]
        
        x_sig = np.arange(len(sig_algos))
        
        ax2.bar(x_sig - width/2, pub_sizes_sig, width, label='Public Key', color='#ec4899')
        ax2.bar(x_sig + width/2, priv_sizes_sig, width, label='Private Key', color='#8b5cf6')
        ax2.set_ylabel('Size (Bytes) - Log Scale')
        ax2.set_title('Signature Key Sizes Comparison')
        ax2.set_xticks(x_sig)
        ax2.set_xticklabels(sig_algos, rotation=45, ha='right')
        ax2.set_yscale('log')
        ax2.legend()
        ax2.grid(True, linestyle='--', alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(path, dpi=300, bbox_inches='tight')
        plt.close()

    @staticmethod
    def _plot_keygen_speed(kem_res: list, sig_res: list, path: str):
        fig, ax = plt.subplots(figsize=(10, 6))
        
        # Combine all unique algorithms
        all_res = kem_res + [r for r in sig_res if r["algorithm"] not in [k["algorithm"] for k in kem_res]]
        algos = [r["algorithm"].upper() for r in all_res]
        times = [r["keygen_time_ms"] for r in all_res]
        
        # Identify PQC vs Classical for coloring
        colors = ['#f43f5e' if any(p in a.lower() for p in ['kem', 'dsa', 'kyber', 'dilithium']) else '#14b8a6' for a in algos]
        
        y_pos = np.arange(len(algos))
        bars = ax.barh(y_pos, times, color=colors, height=0.6)
        
        ax.set_yticks(y_pos)
        ax.set_yticklabels(algos)
        ax.invert_yaxis()  # top-down
        ax.set_xlabel('Average KeyGen Time (ms)')
        ax.set_title('Key Generation Latency Comparison')
        
        # Add value labels to the ends of bars
        for bar in bars:
            width = bar.get_width()
            ax.text(width + (width * 0.05) + 0.05, 
                    bar.get_y() + bar.get_height()/2, 
                    f'{width:.3f} ms', 
                    va='center', ha='left', fontsize=9, color='#e2e8f0')
            
        ax.grid(True, linestyle='--', alpha=0.2)
        plt.tight_layout()
        plt.savefig(path, dpi=300, bbox_inches='tight')
        plt.close()

    @staticmethod
    def _plot_operation_speeds(kem_res: list, sig_res: list, path: str):
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
        
        # KEM Operations (Encapsulation vs Decapsulation)
        kem_algos = [r["algorithm"].upper() for r in kem_res]
        enc_times = [r["encrypt_sign_time_ms"] for r in kem_res]
        dec_times = [r["decrypt_verify_time_ms"] for r in kem_res]
        
        x = np.arange(len(kem_algos))
        width = 0.35
        
        ax1.bar(x - width/2, enc_times, width, label='Encapsulate/Encrypt', color='#60a5fa')
        ax1.bar(x + width/2, dec_times, width, label='Decapsulate/Decrypt', color='#34d399')
        ax1.set_ylabel('Execution Time (ms)')
        ax1.set_title('KEM / Asymmetric Enc/Dec Performance')
        ax1.set_xticks(x)
        ax1.set_xticklabels(kem_algos, rotation=45, ha='right')
        ax1.legend()
        ax1.grid(True, linestyle='--', alpha=0.3)
        
        # Signature Operations (Sign vs Verify)
        sig_algos = [r["algorithm"].upper() for r in sig_res]
        sign_times = [r["encrypt_sign_time_ms"] for r in sig_res]
        verify_times = [r["decrypt_verify_time_ms"] for r in sig_res]
        
        x_sig = np.arange(len(sig_algos))
        
        ax2.bar(x_sig - width/2, sign_times, width, label='Sign Message', color='#f472b6')
        ax2.bar(x_sig + width/2, verify_times, width, label='Verify Signature', color='#a78bfa')
        ax2.set_ylabel('Execution Time (ms)')
        ax2.set_title('Signature Signing & Verification Performance')
        ax2.set_xticks(x_sig)
        ax2.set_xticklabels(sig_algos, rotation=45, ha='right')
        ax2.legend()
        ax2.grid(True, linestyle='--', alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(path, dpi=300, bbox_inches='tight')
        plt.close()
