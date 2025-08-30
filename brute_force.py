import time
import itertools
from hash_utils import hash_password

def brute_force_attack(target_hash: str, max_length=4, charset="abc123") -> bool:
    """Brute force attack by generating all possible combinations."""
    start_time = time.time()
    for length in range(1, max_length + 1):
        for guess in itertools.product(charset, repeat=length):
            guess = ''.join(guess)
            if hash_password(guess) == target_hash:
                end_time = time.time()
                print(f"[+] Password found using Brute Force: '{guess}'")
                print(f"Time taken: {end_time - start_time:.4f} seconds\n")
                return True
    print("[-] Password not found with brute force.\n")
    return False
