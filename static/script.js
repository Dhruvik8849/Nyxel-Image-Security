function showTab(mode) {
    const encSection = document.getElementById('encrypt-section');
    const decSection = document.getElementById('decrypt-section');
    const buttons = document.querySelectorAll('.tab-btn');

    if (mode === 'encrypt') {
        encSection.classList.remove('hidden');
        decSection.classList.add('hidden');
        buttons[0].classList.add('active');
        buttons[1].classList.remove('active');
    } else {
        encSection.classList.add('hidden');
        decSection.classList.remove('hidden');
        buttons[0].classList.remove('active');
        buttons[1].classList.add('active');
    }
}

function downloadBlob(blob, filename) {
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.style.display = 'none';
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    window.URL.revokeObjectURL(url);
    a.remove();
}

async function processEncrypt() {
    const fileInput = document.getElementById('enc-file');
    const p1 = document.getElementById('enc-pass1').value;
    const p2 = document.getElementById('enc-pass2').value;
    const resultBox = document.getElementById('enc-result');
    const downloadLink = document.getElementById('enc-download');
    const btn = document.getElementById('enc-submit');

    if (fileInput.files.length === 0) { alert("Please select a PNG image."); return; }
    if (!p1 || !p2) { alert("Please enter both passwords."); return; }

    const formData = new FormData();
    formData.append('file', fileInput.files[0]);
    formData.append('pass1', p1);
    formData.append('pass2', p2);

    const originalText = btn.innerText;
    btn.innerText = "Processing...";
    btn.disabled = true;

    try {
        const resp = await fetch('/encrypt', { method: 'POST', body: formData });
        if (!resp.ok) {
            const text = await resp.text();
            throw new Error(text || 'Encryption failed');
        }

        const blob = await resp.blob();
        const url = window.URL.createObjectURL(blob);
        downloadBlob(blob, 'secure_data.txt');

        resultBox.classList.remove('hidden');
        downloadLink.href = url;
        downloadLink.style.display = 'inline-block';
        downloadLink.textContent = 'Download Text File';

        setTimeout(() => { try { window.URL.revokeObjectURL(url); } catch (e) {} }, 60 * 1000);
    } catch (err) {
        alert('Encryption error: ' + err.message);
        console.error(err);
    } finally {
        btn.innerText = originalText;
        btn.disabled = false;
    }
}

async function processDecrypt() {
    const fileInput = document.getElementById('dec-file');
    const p1 = document.getElementById('dec-pass1').value;
    const p2 = document.getElementById('dec-pass2').value;
    const resultBox = document.getElementById('dec-result');
    const imgPreview = document.getElementById('restored-image');
    const downloadLink = document.getElementById('dec-download');
    const btn = document.getElementById('dec-submit');

    if (fileInput.files.length === 0) { alert("Please select the text file."); return; }
    if (!p1 || !p2) { alert("Please enter both passwords."); return; }

    const formData = new FormData();
    formData.append('file', fileInput.files[0]);
    formData.append('pass1', p1);
    formData.append('pass2', p2);

    const originalText = btn.innerText;
    btn.innerText = "Decrypting...";
    btn.disabled = true;

    try {
        const resp = await fetch('/decrypt', { method: 'POST', body: formData });
        if (!resp.ok) {
            const text = await resp.text();
            throw new Error(text || 'Decryption failed');
        }

        const blob = await resp.blob();
        const url = window.URL.createObjectURL(blob);
        imgPreview.src = url;

        resultBox.classList.remove('hidden');
        downloadLink.href = url;
        downloadLink.style.display = 'inline-block';
        downloadLink.textContent = 'Download Image';

        setTimeout(() => { try { window.URL.revokeObjectURL(url); } catch (e) {} }, 60 * 1000);
    } catch (err) {
        alert('Decryption error: ' + err.message);
        console.error(err);
    } finally {
        btn.innerText = originalText;
        btn.disabled = false;
    }
}