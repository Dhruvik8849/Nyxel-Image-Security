import os

def binary_to_png(binary_txt_path, output_png_path):
    
    print(f"--- Converting Binary to PNG ---")
    print(f"Reading from: {binary_txt_path}")

    # Check if input file exists
    if not os.path.exists(binary_txt_path):
        print(f"Error: File {binary_txt_path} not found.")
        return

    with open(binary_txt_path, "r", encoding="utf-8") as f:
        binary_data = f.read().strip() # .strip() removes accidental newlines

    # Convert binary string back to bytes
    try:
        byte_data = bytearray(
            int(binary_data[i:i+8], 2)
            for i in range(0, len(binary_data), 8)
        )

        with open(output_png_path, "wb") as img:
            img.write(byte_data)

        print("Binary -> PNG conversion done")
        print(f"Image saved as {output_png_path}")
        
    except Exception as e:
        print(f"Error converting binary to image: {e}")

# Prevent auto-run when imported by app.py
if __name__ == "__main__":
    # This block only runs if you type 'python index2.py' in terminal
    if os.path.exists("finnal2.txt"):
        binary_to_png("finnal2.txt", "restored_image.png")
    else:
        print("Test file 'finnal2.txt' not found.")