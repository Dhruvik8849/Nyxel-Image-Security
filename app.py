from flask import Flask, request, send_file, render_template
import os

import index1
import argon_Key1
import xor1
import argon_Key2
import xor2
import index2

app = Flask(__name__, template_folder='templates', static_folder='static')

# --- CONFIGURATION ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# --- HOME ROUTE ---
@app.route('/')
def home():
    return render_template('index.html')

# --- ENCRYPTION ROUTE ---
@app.route('/encrypt', methods=['POST'])
def encrypt_route():
    try:
        print("\n=== STARTING ENCRYPTION PROCESS ===")
        
        # 1. Get User Inputs
        if 'file' not in request.files:
            return "No file uploaded", 400
            
        file = request.files['file']
        pass1 = request.form['pass1']
        pass2 = request.form['pass2']

        if file.filename == '':
            return "No selected file", 400

        # 2. Define File Paths (All inside 'uploads' folder)
        temp_png_path  = os.path.join(UPLOAD_FOLDER, "temp_upload.png")
        text1_path     = os.path.join(UPLOAD_FOLDER, "text1.txt")
        key1_path      = os.path.join(UPLOAD_FOLDER, "key_bits1.txt")
        finnal1_path   = os.path.join(UPLOAD_FOLDER, "finnal1.txt")

        # 3. Save Uploaded Image
        file.save(temp_png_path)
        print(f"Image saved to: {temp_png_path}")

        # 4. RUN YOUR SCRIPTS (In Order)
        
        # Step A: Convert Image to Binary Text (index1.py)
        index1.png_to_binary(temp_png_path, text1_path)
        
        # Step B: Generate Key (argon_Key1.py)
        argon_Key1.generate_key(pass1, pass2, text1_path, key1_path)
        
        # Step C: Encrypt (xor1.py)
        xor1.xor_process(text1_path, key1_path, finnal1_path)

        # 5. Return the Encrypted Text File
        print("=== ENCRYPTION DONE ===")
        return send_file(finnal1_path, as_attachment=True, download_name="secure_data.txt")

    except Exception as e:
        print(f"Encryption Failed: {e}")
        return f"An error occurred during encryption: {e}"


# --- DECRYPTION ROUTE ---
@app.route('/decrypt', methods=['POST'])
def decrypt_route():
    try:
        print("\n=== STARTING DECRYPTION PROCESS ===")

        # 1. Get User Inputs
        if 'file' not in request.files:
            return "No file uploaded", 400

        file = request.files['file']
        pass1 = request.form['pass1']
        pass2 = request.form['pass2']

        # 2. Define File Paths
        text2_path    = os.path.join(UPLOAD_FOLDER, "text2.txt")
        key2_path     = os.path.join(UPLOAD_FOLDER, "key_bits2.txt")
        finnal2_path  = os.path.join(UPLOAD_FOLDER, "finnal2.txt")
        restored_path = os.path.join(UPLOAD_FOLDER, "restored_image.png")

        # 3. Save Uploaded Text File
        # We read the file content and write it to text2.txt
        file_content = file.read().decode('utf-8').strip()
        with open(text2_path, "w", encoding="utf-8") as f:
            f.write(file_content)
        
        print(f"Encrypted text saved to: {text2_path}")

        # 4. RUN YOUR SCRIPTS (In Order)

        # Step A: Generate Key (argon_Key2.py)
        argon_Key2.generate_key(pass1, pass2, text2_path, key2_path)

        # Step B: Decrypt (xor2.py)
        xor2.xor_process(text2_path, key2_path, finnal2_path)

        # Step C: Convert Binary Text back to Image (index2.py)
        # This function reads 'finnal2.txt' and creates 'restored_image.png'
        index2.binary_to_png(finnal2_path, restored_path)

        # 5. Return the Restored Image
        print("=== DECRYPTION DONE ===")
        return send_file(restored_path, mimetype='image/png', as_attachment=True, download_name="restored_image.png")

    except Exception as e:
        print(f"Decryption Failed: {e}")
        return f"An error occurred during decryption: {e}"

if __name__ == '__main__':
    # Run the server
    app.run(debug=True, port=5000)