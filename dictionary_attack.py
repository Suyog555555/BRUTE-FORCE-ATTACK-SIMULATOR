import time
from hash_utils import hash_password

def dictionary_attack(target_hash: str, wordlist: list) -> bool:
    """Try to crack password using dictionary attack."""
    start_time = time.time()
    for word in wordlist:
        word = word.strip()
        if hash_password(word) == target_hash:
            end_time = time.time()
            print(f"[+] Password found using Dictionary Attack: '{word}'")
            print(f"Time taken: {end_time - start_time:.4f} seconds\n")
            return True
    print("[-] Password not found in wordlist.\n")
    return False
