from hash_utils import hash_password
from dictionary_attack import dictionary_attack
from brute_force import brute_force_attack

if __name__ == "__main__":
    print("=== Brute Force Attack Simulator (Ethical) ===")

    # Define sample password
    password = "abc1"
    hashed_password = hash_password(password)
    print(f"Target Hashed Password: {hashed_password}\n")

    # Load dictionary (from file)
    try:
        with open("sample_wordlist.txt", "r") as f:
            wordlist = f.readlines()
    except FileNotFoundError:
        wordlist = ["1234", "password", "admin", "abc1", "letmein"]

    # Run attacks
    dictionary_attack(hashed_password, wordlist)
    brute_force_attack(hashed_password, max_length=4, charset="abc123")
