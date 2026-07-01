import time
import json
import sys
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

def run_rsa_compare():
    if len(sys.argv) > 1:
        plaintext = sys.argv[1].encode('utf-8')
    else:
        plaintext = b"CryptoDemo"
        
    plaintext = plaintext[:80]
    results = {}
    
    # RSA-1024
    start = time.perf_counter()
    key_1024 = RSA.generate(1024)
    cipher_1024 = PKCS1_OAEP.new(key_1024.publickey())
    ciphertext_1024 = cipher_1024.encrypt(plaintext)
    time_1024 = time.perf_counter() - start
    
    results["RSA-1024"] = {
        "ciphertext": ciphertext_1024.hex(),
        "time": round(time_1024, 6),
        "key_size": 1024
    }
    
    # RSA-2048
    start = time.perf_counter()
    key_2048 = RSA.generate(2048)
    cipher_2048 = PKCS1_OAEP.new(key_2048.publickey())
    ciphertext_2048 = cipher_2048.encrypt(plaintext)
    time_2048 = time.perf_counter() - start
    
    results["RSA-2048"] = {
        "ciphertext": ciphertext_2048.hex(),
        "time": round(time_2048, 6),
        "key_size": 2048
    }
    
    # RSA-4096
    start = time.perf_counter()
    key_4096 = RSA.generate(4096)
    cipher_4096 = PKCS1_OAEP.new(key_4096.publickey())
    ciphertext_4096 = cipher_4096.encrypt(plaintext)
    time_4096 = time.perf_counter() - start
    
    results["RSA-4096"] = {
        "ciphertext": ciphertext_4096.hex(),
        "time": round(time_4096, 6),
        "key_size": 4096
    }
    
    output = {
        "status": "success",
        "input_text": plaintext.decode('utf-8'),
        "results": results
    }

    print(json.dumps(output))

if __name__ == "__main__":
    try:
        run_rsa_compare()
    except Exception as e:
        print(json.dumps({"status": "error", "message": str(e)}))
       

