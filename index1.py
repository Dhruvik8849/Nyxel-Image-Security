import os

def png_to_binary(png_path, binary_txt_path):
    print(f"--- converting PNG to Binary ---")
    print(f"Reading image: {png_path}")

    if not os.path.exists(png_path):
        print(f"Error: Image file {png_path} not found.")
        return

    with open(png_path, "rb") as img:
        data = img.read()

    binary_data = ''.join(format(byte, '08b') for byte in data)

    with open(binary_txt_path, "w", encoding="utf-8") as f:
        f.write(binary_data)

    print("PNG -> Binary conversion done")
    print(f"Saved binary to {binary_txt_path}")

if __name__ == "__main__":
 
    test_image = "image.png"
    if os.path.exists(test_image):
        png_to_binary(test_image, "text1.txt")
    else:
        print("Test image 'image.png' not found.")