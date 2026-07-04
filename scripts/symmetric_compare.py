import time
import os
import json
import sys
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.backends import default_backend
from Crypto.Cipher import DES3
from Crypto.Util.Padding import pad
from Crypto.Random import get_random_bytes


def run_symmetric_compare():
    if len(sys.argv) > 1:
        plaintext = sys.argv[1].encode('utf-8')
    else:
        plaintext = b"CryptoDemo"

    results = {}

    # AES-CBC 
    key = os.urandom(32)
    iv = os.urandom(16)
    start = time.perf_counter()
    padder = padding.PKCS7(128).padder()
    padded = padder.update(plaintext) + padder.finalize()
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    enc = cipher.encryptor()
    ct = enc.update(padded) + enc.finalize()
    results["AES-CBC"] = {
        "time": round(time.perf_counter() - start, 6),
        "ciphertext": ct.hex(),
        "encrypted_size_bytes": len(ct),
        "complexity": "O(n)"
    }

    # AES-ECB 
    key = os.urandom(32)
    start = time.perf_counter()
    padder = padding.PKCS7(128).padder()
    padded = padder.update(plaintext) + padder.finalize()
    cipher = Cipher(algorithms.AES(key), modes.ECB(), backend=default_backend())
    enc = cipher.encryptor()
    ct = enc.update(padded) + enc.finalize()
    results["AES-ECB"] = {
        "time": round(time.perf_counter() - start, 6),
        "ciphertext": ct.hex(),
        "encrypted_size_bytes": len(ct),
        "complexity": "O(n)"
    }

    # DES-CBC 
    key = os.urandom(8)
    iv = os.urandom(8)
    start = time.perf_counter()
    padder = padding.PKCS7(64).padder()
    padded = padder.update(plaintext) + padder.finalize()
    cipher = Cipher(algorithms.TripleDES(key), modes.CBC(iv), backend=default_backend())
    enc = cipher.encryptor()
    ct = enc.update(padded) + enc.finalize()
    results["DES-CBC"] = {
        "time": round(time.perf_counter() - start, 6),
        "ciphertext": ct.hex(),
        "encrypted_size_bytes": len(ct),
        "complexity": "O(n)"
    }

    # DES-ECB 
    key = os.urandom(8)
    start = time.perf_counter()
    padder = padding.PKCS7(64).padder()
    padded = padder.update(plaintext) + padder.finalize()
    cipher = Cipher(algorithms.TripleDES(key), modes.ECB(), backend=default_backend())
    enc = cipher.encryptor()
    ct = enc.update(padded) + enc.finalize()
    results["DES-ECB"] = {
        "time": round(time.perf_counter() - start, 6),
        "ciphertext": ct.hex(),
        "encrypted_size_bytes": len(ct),
        "complexity": "O(n)"
    }

    # 3DES-CBC 
    key = DES3.adjust_key_parity(get_random_bytes(24))
    iv = get_random_bytes(8)
    cipher3 = DES3.new(key, DES3.MODE_CBC, iv)
    start = time.perf_counter()
    padded = pad(plaintext, DES3.block_size)
    ct = cipher3.encrypt(padded)
    results["3DES-CBC"] = {
        "time": round(time.perf_counter() - start, 6),
        "ciphertext": ct.hex(),
        "encrypted_size_bytes": len(ct),
        "complexity": "O(n*3)"
    }

    # 3DES-ECB
    key = DES3.adjust_key_parity(get_random_bytes(24))
    cipher3 = DES3.new(key, DES3.MODE_ECB)
    start = time.perf_counter()
    padded = pad(plaintext, DES3.block_size)
    ct = cipher3.encrypt(padded)
    results["3DES-ECB"] = {
        "time": round(time.perf_counter() - start, 6),
        "ciphertext": ct.hex(),
        "encrypted_size_bytes": len(ct),
        "complexity": "O(n*3)"
    }

    output = {
        "status": "success",
        "input_text": plaintext.decode('utf-8'),
        "results": results
    }
    print(json.dumps(output))


if __name__ == "__main__":
    try:
        run_symmetric_compare()
    except Exception as e:
        print(json.dumps({"status": "error", "message": str(e)}))
