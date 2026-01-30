from argon2.low_level import hash_secret_raw, Type
import hashlib
import os

def generate_key(password, user_salt, input_file, output_file):
    
    print(f"--- Argon Key 2 Started (Decryption) ---")
    print(f"Reading from: {input_file}")

    if not os.path.exists(input_file):
        print(f"Error: {input_file} not found.")
        return

    with open(input_file, "r", encoding="utf-8") as f:

        input_bits = f.read().replace("\n", "").replace("\r", "").replace(" ", "")
    
    target_length = len(input_bits)
    
    if target_length <= 0:
        print("Error: Input file is empty.")
        return

    print(f"Input bit count: {target_length}")
    print("Generating Argon2 key... please wait")


    salt = hashlib.sha256(user_salt.encode("utf-8")).digest()[:16]


    required_bytes = (target_length + 7) // 8
    if required_bytes < 8: 
        required_bytes = 8


    raw_key_bytes = hash_secret_raw(
        secret=password.encode("utf-8"),
        salt=salt,
        time_cost=3,
        memory_cost=65536,   
        parallelism=4,
        hash_len=required_bytes, 
        type=Type.ID
    )


    full_key_string = ''.join(f'{byte:08b}' for byte in raw_key_bytes)


    final_key_string = full_key_string[:target_length]


    with open(output_file, "w", encoding="utf-8") as f:
        f.write(final_key_string)

    print("SUCCESS")
    print("Key file created at:", output_file)
    print(f"Input Length : {target_length}")
    print(f"Key Length   : {len(final_key_string)}")
    
    if target_length == len(final_key_string):
        print(">> LENGTHS MATCH PERFECTLY <<")
    else:
        print(">> WARNING: LENGTH MISMATCH <<")



if __name__ == "__main__":
    print("This script is now a module. Run app.py instead.")