import os

def xor_process(data_file, key_file, output_file):
    print(f"--- XOR 1 Started (Encryption) ---")
    print(f"Processing: {data_file} XOR {key_file}")

    if not os.path.exists(data_file) or not os.path.exists(key_file):
        print("Error: Input files for XOR not found.")
        return

    with open(data_file, "r", encoding="utf-8") as f1, \
         open(key_file, "r", encoding="utf-8") as f2, \
         open(output_file, "w", encoding="utf-8") as out:

        while True:
            chunk1 = f1.read(4096)
            chunk2 = f2.read(4096)

            if not chunk1 or not chunk2:
                break

            result_chunk = []

            for b1, b2 in zip(chunk1, chunk2):
                if b1 not in ('0', '1') or b2 not in ('0', '1'):
                    continue

                xor_val = int(b1) ^ int(b2)
                result_chunk.append(str(xor_val))

            out.write("".join(result_chunk))

    print("SUCCESS: XOR completed.")
    print("Result saved to:", output_file)

if __name__ == "__main__":
    print("This script is now a module. Run app.py instead.")
