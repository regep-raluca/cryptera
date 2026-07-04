import time
import hashlib
import json
import sys

def run_hash_compare():
    if len(sys.argv) > 1:
        plaintext = sys.argv[1]
    else:
        plaintext = "CryptoDemo"
    
    data = plaintext.encode('utf-8')
    results = {}

    # MD5
    start = time.perf_counter()
    md5_digest = hashlib.md5(data).hexdigest()
    md5_time = time.perf_counter() - start
    results["MD5"] = {
        "digest": md5_digest,
        "time": round(md5_time, 6),
        "bits": 128
    }

    # SHA-256
    start = time.perf_counter()
    sha256_digest = hashlib.sha256(data).hexdigest()
    sha256_time = time.perf_counter() - start
    results["SHA256"] = {
        "digest": sha256_digest,
        "time": round(sha256_time, 6),
        "bits": 256
    }

    # SHA-512
    start = time.perf_counter()
    sha512_digest = hashlib.sha512(data).hexdigest()
    sha512_time = time.perf_counter() - start
    results["SHA512"] = {
        "digest": sha512_digest,
        "time": round(sha512_time, 6),
        "bits": 512
    }

    output = {
        "status": "success",
        "input_text": plaintext,
        "results": results
    }

    print(json.dumps(output))

if __name__ == "__main__":
    try:
        run_hash_compare()
    except Exception as e:
        print(json.dumps({"status": "error", "message": str(e)}))
