from flask import Flask, Response

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8" />
    <title>File Encryptor - Web App</title>
    <style>
        * {
            box-sizing: border-box;
        }
        body {
            margin: 0;
            font-family: system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
            background: linear-gradient(
    135deg,
    #ffeaa7,  /* warm light yellow */
    #ffcabd,  /* light coral pink */
    #ff9ecf,  /* floral pink */
    #ffb8e6   /* soft bright pink */
);


            min-height: 100vh;
            padding: 24px;
        }
        .page {
            max-width: 900px;
            margin: 0 auto;
        }
        .card {
            background: #ffffff;
            border-radius: 24px;
            padding: 24px 24px 28px;
            box-shadow: 0 18px 40px rgba(15, 23, 42, 0.12);
            border: 1px solid #e0e7ff;
        }
        .header-icon {
            width: 56px;
            height: 56px;
            border-radius: 18px;
            background: linear-gradient(135deg, #3b82f6, #a855f7);
            display: flex;
            align-items: center;
            justify-content: center;
            margin: 0 auto 10px;
        }
        .lock-icon {
            width: 28px;
            height: 28px;
            border-radius: 8px;
            border: 2px solid #fff;
            position: relative;
        }
        .lock-icon::before {
            content: "";
            position: absolute;
            left: 50%;
            top: -8px;
            transform: translateX(-50%);
            width: 14px;
            height: 10px;
            border-radius: 14px 14px 0 0;
            border: 2px solid #fff;
            border-bottom: none;
        }
        h1 {
            text-align: center;
            font-size: 24px;
            margin: 4px 0;
            color: #111827;
        }
        .subtitle {
            text-align: center;
            font-size: 13px;
            color: #6b7280;
            margin-bottom: 20px;
        }
        .mode-toggle {
            display: flex;
            gap: 10px;
            margin-bottom: 20px;
        }
        .mode-btn {
            flex: 1;
            padding: 10px 14px;
            border-radius: 14px;
            border: none;
            cursor: pointer;
            font-weight: 600;
            font-size: 14px;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 6px;
            transition: all 0.18s ease;
        }
        .mode-btn.encrypt {
            background: #f3f4f6;
            color: #4b5563;
        }
        .mode-btn.encrypt.active {
            background: linear-gradient(135deg, #3b82f6, #a855f7);
            color: #fff;
            box-shadow: 0 10px 25px rgba(59, 130, 246, 0.35);
        }
        .mode-btn.decrypt {
            background: #f3f4f6;
            color: #4b5563;
        }
        .mode-btn.decrypt.active {
            background: linear-gradient(135deg, #22c55e, #10b981);
            color: #fff;
            box-shadow: 0 10px 25px rgba(34, 197, 94, 0.35);
        }
        .status {
            margin-bottom: 16px;
            padding: 10px 12px;
            border-radius: 12px;
            font-size: 13px;
            display: none;
            align-items: flex-start;
            gap: 8px;
        }
        .status.visible {
            display: flex;
        }
        .status.success {
            background: #ecfdf3;
            color: #166534;
            border: 1px solid #bbf7d0;
        }
        .status.error {
            background: #fef2f2;
            color: #b91c1c;
            border: 1px solid #fecaca;
        }
        .status-icon {
            font-size: 16px;
            margin-top: 1px;
        }
        .section {
            margin-bottom: 18px;
        }
        .label {
            display: block;
            font-size: 13px;
            color: #374151;
            font-weight: 600;
            margin-bottom: 6px;
        }
        .file-drop {
            border-radius: 100px;
            border: 2px dashed #93c5fd;
            background: #eff6ff;
            padding: 25px;
            display: flex;
            align-items: center;
            justify-content: center;
            cursor: pointer;
            transition: all 0.18s;
            min-height: 90px;
        }
        .file-drop:hover {
            background: #dbeafe;
        }
        .file-drop span {
            font-size: 13px;
            color: #4b5563;
        }
        .file-list {
            margin-top: 8px;
            max-height: 120px;
            overflow-y: auto;
        }
        .file-item {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 6px 8px;
            border-radius: 8px;
            background: #eff6ff;
            font-size: 13px;
            color: #374151;
            margin-bottom: 4px;
        }
        .file-item button {
            border: none;
            background: transparent;
            color: #3b82f6;
            cursor: pointer;
            font-size: 14px;
        }
        .hint {
            font-size: 11px;
            color: #6b7280;
            margin-top: 3px;
        }
        .custom-pass-box {
            border-radius: 14px;
            padding: 10px 12px;
            background: linear-gradient(135deg, #fce7f3, #fdf2f8);
            border: 1px solid #fbcfe8;
            font-size: 13px;
        }
        .custom-pass-row {
            display: flex;
            align-items: center;
            gap: 8px;
        }
        .custom-pass-row input[type="checkbox"] {
            width: 16px;
            height: 16px;
        }
        .custom-pass-row span {
            font-weight: 600;
            color: #4b5563;
        }
        .custom-pass-input {
            margin-top: 8px;
        }
        .text-input {
            width: 100%;
            padding: 8px 10px;
            border-radius: 10px;
            border: 1px solid #93c5fd;
            font-size: 13px;
            outline: none;
        }
        .text-input:focus {
            border-color: #3b82f6;
            box-shadow: 0 0 0 1px rgba(59, 130, 246, 0.2);
        }
        .primary-btn {
            width: 100%;
            margin-top: 8px;
            padding: 10px 14px;
            border-radius: 14px;
            border: none;
            font-size: 14px;
            font-weight: 600;
            cursor: pointer;
            color: #fff;
            background: linear-gradient(135deg, #3b82f6, #a855f7);
            box-shadow: 0 10px 25px rgba(59, 130, 246, 0.4);
            transition: all 0.2s;
        }
        .primary-btn:disabled {
            opacity: 0.6;
            cursor: not-allowed;
            box-shadow: none;
        }
        .primary-btn.decrypt-btn {
            background: linear-gradient(135deg, #22c55e, #10b981);
            box-shadow: 0 10px 25px rgba(34, 197, 94, 0.4);
        }
        .block-btn {
            width: 100%;
            padding: 10px 14px;
            border-radius: 14px;
            border: none;
            font-size: 14px;
            font-weight: 600;
            cursor: pointer;
            color: #fff;
            background: linear-gradient(135deg, #a855f7, #3b82f6);
            box-shadow: 0 10px 25px rgba(168, 85, 247, 0.4);
            transition: all 0.2s;
        }
        .secondary-btn {
            width: 100%;
            padding: 9px 12px;
            border-radius: 12px;
            border: none;
            background: #f3f4f6;
            color: #4b5563;
            font-size: 13px;
            cursor: pointer;
            margin-top: 6px;
        }
        .keys-box {
            border-radius: 16px;
            padding: 10px 12px;
            background: linear-gradient(135deg, #fffbeb, #fef3c7);
            border: 2px solid #fed7aa;
            margin-top: 8px;
        }
        .keys-title {
            font-size: 13px;
            font-weight: 600;
            color: #92400e;
            margin-bottom: 6px;
        }
        .key-item {
            background: #ffffff;
            border: 1px solid #fed7aa;
            border-radius: 10px;
            padding: 6px 8px;
            margin-bottom: 6px;
        }
        .key-filename {
            font-size: 11px;
            color: #6b7280;
            margin-bottom: 2px;
        }
        .key-row {
            display: flex;
            align-items: center;
            gap: 6px;
        }
        .key-code {
            flex: 1;
            background: #f9fafb;
            border-radius: 8px;
            padding: 4px 6px;
            font-family: monospace;
            font-size: 14px;
            font-weight: bold;
            color: #111827;
            letter-spacing: 0.12em;
        }
        .key-copy-btn {
            border: none;
            background: #fb923c;
            color: #fff;
            border-radius: 8px;
            padding: 5px 8px;
            font-size: 12px;
            cursor: pointer;
        }
        .keys-note {
            font-size: 11px;
            color: #b45309;
            margin-top: 4px;
            text-align: center;
        }
        .results-box {
            margin-top: 10px;
        }
        .results-banner {
            border-radius: 16px;
            padding: 12px;
            background: #ecfdf3;
            border: 1px solid #bbf7d0;
            text-align: center;
        }
        .results-banner h3 {
            margin: 4px 0;
            font-size: 15px;
            color: #14532d;
        }
        .results-banner span {
            font-size: 13px;
            color: #166534;
        }
        .decrypt-list {
            border-radius: 14px;
            padding: 10px 12px;
            background: #f0fdf4;
            border: 1px solid #bbf7d0;
            max-height: 150px;
            overflow-y: auto;
            margin-top: 6px;
        }
        .decrypt-item {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 6px 0;
            border-bottom: 1px solid #dcfce7;
            font-size: 13px;
        }
        .decrypt-item:last-child {
            border-bottom: none;
        }
        .download-btn-sm {
            border: none;
            background: #22c55e;
            color: #fff;
            border-radius: 8px;
            padding: 4px 8px;
            font-size: 11px;
            cursor: pointer;
        }
        .footer-note {
            text-align: center;
            font-size: 11px;
            color: #6b7280;
            margin-top: 10px;
        }
        .footer-note span {
            font-size: 13px;
        }
        .decrypt-key-row {
            display: flex;
            gap: 8px;
        }
        .decrypt-key-row input {
            flex: 1;
        }
        .paste-btn {
            border: none;
            background: #22c55e;
            color: #fff;
            border-radius: 10px;
            padding: 8px 10px;
            font-size: 13px;
            cursor: pointer;
        }
        .mt-8 { margin-top: 8px; }
    </style>
</head>
<body>
<div class="page">
    <div class="card">
        <div class="header">
            <div class="header-icon">
                <div class="lock-icon"></div>
            </div>
            <h1>File Encryptor</h1>
            <p class="subtitle">Secure your files easily (browser-based encryption)</p>
        </div>

        <div class="mode-toggle">
            <button id="mode-encrypt" class="mode-btn encrypt active">
                🔐 Encrypt
            </button>
            <button id="mode-decrypt" class="mode-btn decrypt">
                🔓 Decrypt
            </button>
        </div>

        <div id="status" class="status">
            <div class="status-icon">ℹ️</div>
            <div id="status-text"></div>
        </div>

        <!-- ENCRYPT SECTION -->
        <div id="encrypt-section">
            <div class="section">
                <label class="label">Select Files (single or multiple)</label>
                <label class="file-drop" for="file-input">
                    <span id="file-drop-text">Click to choose files</span>
                    <input id="file-input" type="file" multiple style="display:none;" />
                </label>
                <div id="file-list" class="file-list"></div>
            </div>

            <div class="section">
                <div class="custom-pass-box">
                    <div class="custom-pass-row">
                        <input type="checkbox" id="custom-password-checkbox" />
                        <span>Use custom password</span>
                    </div>
                    <div id="custom-pass-input-wrapper" class="custom-pass-input" style="display:none;">
                        <input id="custom-password" type="password" class="text-input" placeholder="Enter your password" />
                    </div>
                    <div id="auto-key-hint" class="hint">
                        🔑 System will generate a unique 6-character key for each file.
                    </div>
                </div>
            </div>

            <button id="encrypt-btn" class="primary-btn">
                Encrypt 0 File(s)
            </button>
        </div>

        <!-- ENCRYPT RESULTS -->
        <div id="encrypt-results" style="display:none;">
            <div class="results-box">
                <div class="results-banner">
                    <h3 id="encrypt-results-title">Files Encrypted!</h3>
                    <span>Download encrypted files and save the keys.</span>
                </div>

                <div id="keys-container" style="display:none;">
                    <div class="keys-box">
                        <div class="keys-title">Generated Keys (Copy each one!)</div>
                        <div id="keys-list"></div>
                        <div class="keys-note">⚠️ Save all keys — you'll need them to decrypt your files.</div>
                    </div>
                </div>

                <div class="mt-8">
                    <button id="download-encrypted-btn" class="block-btn">
                        ⬇️ Download All Encrypted Files
                    </button>
                    <button id="encrypt-new-btn" class="secondary-btn">
                        Encrypt New Files
                    </button>
                </div>
            </div>
        </div>

        <!-- DECRYPT SECTION -->
        <div id="decrypt-section" style="display:none;">
            <div class="section">
                <label class="label">Enter or Paste Decryption Key</label>
                <div class="decrypt-key-row">
                    <input id="decrypt-key-input" type="text" class="text-input" placeholder="Type or paste key here" />
                    <button id="paste-key-btn" class="paste-btn">Paste</button>
                </div>
                <div class="hint">
                    Enter the key that was generated during encryption.
                </div>
            </div>

            <button id="decrypt-btn" class="primary-btn decrypt-btn">
                Decrypt Files
            </button>

            <div id="decrypt-results" style="display:none;" class="mt-8">
                <div class="results-banner">
                    <h3 id="decrypt-results-title">Files Decrypted!</h3>
                </div>

                <div class="decrypt-list" id="decrypt-list"></div>

                <div class="mt-8">
                    <button id="download-decrypted-all-btn" class="block-btn">
                        ⬇️ Download All Files
                    </button>
                    <button id="decrypt-more-btn" class="secondary-btn">
                        Decrypt More Files
                    </button>
                </div>
            </div>
        </div>
    </div>

    <div class="footer-note">
        <span>🔒 Files are encrypted & decrypted locally in your browser. No data is uploaded.</span>
    </div>
</div>

<script>
    // ------ State (similar to your React useState) ------
    let mode = 'encrypt';
    let files = [];
    let useCustomPassword = false;
    let customPassword = '';
    let generatedKeys = [];
    let encryptedFiles = [];
    let allEncryptedData = [];
    let decryptedFiles = [];
    let decryptKey = '';
    let isProcessing = false;

    // ------ DOM Elements ------
    const modeEncryptBtn = document.getElementById('mode-encrypt');
    const modeDecryptBtn = document.getElementById('mode-decrypt');
    const statusBox = document.getElementById('status');
    const statusText = document.getElementById('status-text');

    const encryptSection = document.getElementById('encrypt-section');
    const encryptResults = document.getElementById('encrypt-results');
    const encryptResultsTitle = document.getElementById('encrypt-results-title');

    const decryptSection = document.getElementById('decrypt-section');
    const decryptResults = document.getElementById('decrypt-results');
    const decryptResultsTitle = document.getElementById('decrypt-results-title');

    const fileInput = document.getElementById('file-input');
    const fileDropText = document.getElementById('file-drop-text');
    const fileListEl = document.getElementById('file-list');

    const customPasswordCheckbox = document.getElementById('custom-password-checkbox');
    const customPassInputWrapper = document.getElementById('custom-pass-input-wrapper');
    const customPasswordInput = document.getElementById('custom-password');
    const autoKeyHint = document.getElementById('auto-key-hint');

    const encryptBtn = document.getElementById('encrypt-btn');
    const downloadEncryptedBtn = document.getElementById('download-encrypted-btn');
    const encryptNewBtn = document.getElementById('encrypt-new-btn');

    const keysContainer = document.getElementById('keys-container');
    const keysList = document.getElementById('keys-list');

    const decryptKeyInput = document.getElementById('decrypt-key-input');
    const pasteKeyBtn = document.getElementById('paste-key-btn');
    const decryptBtn = document.getElementById('decrypt-btn');
    const decryptList = document.getElementById('decrypt-list');
    const downloadDecryptedAllBtn = document.getElementById('download-decrypted-all-btn');
    const decryptMoreBtn = document.getElementById('decrypt-more-btn');

    // ------ Helper: status ------
    function setStatus(type, message) {
        if (!message) {
            statusBox.classList.remove('visible', 'success', 'error');
            statusText.textContent = '';
            return;
        }
        statusBox.classList.add('visible');
        statusBox.classList.remove('success', 'error');
        if (type === 'success') {
            statusBox.classList.add('success');
        } else if (type === 'error') {
            statusBox.classList.add('error');
        }
        statusText.textContent = message;
    }

    // ------ Cryptography Helpers: XOR + key hash ------
    function generateRandomKey() {
        const chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789';
        let key = '';
        for (let i = 0; i < 6; i++) {
            key += chars.charAt(Math.floor(Math.random() * chars.length));
        }
        return key;
    }

    function hashString(str) {
        const hash = new Uint8Array(32);
        for (let i = 0; i < str.length; i++) {
            hash[i % 32] = (hash[i % 32] + str.charCodeAt(i)) % 256;
        }
        return hash;
    }

    function encryptData(data, key) {
        const keyHash = hashString(key);
        const encrypted = new Uint8Array(data.length);
        for (let i = 0; i < data.length; i++) {
            encrypted[i] = data[i] ^ keyHash[i % keyHash.length];
        }
        return encrypted;
    }

    function decryptData(data, key) {
        // XOR with same key reverses
        return encryptData(data, key);
    }

    // ------ File Upload handling ------
    fileInput.addEventListener('change', (e) => {
        const uploadedFiles = Array.from(e.target.files || []);
        if (uploadedFiles.length > 0) {
            files = uploadedFiles;
            encryptedFiles = [];
            generatedKeys = [];
            fileDropText.textContent = files.length + " file(s) selected";
            renderFileList();
            setStatus('', '');
            updateEncryptButtonLabel();
        }
    });

    function renderFileList() {
        fileListEl.innerHTML = '';
        if (!files || files.length === 0) return;
        files.forEach((f, idx) => {
            const item = document.createElement('div');
            item.className = 'file-item';
            const span = document.createElement('span');
            span.textContent = f.name;
            const btn = document.createElement('button');
            btn.textContent = '✕';
            btn.onclick = () => removeFile(idx);
            item.appendChild(span);
            item.appendChild(btn);
            fileListEl.appendChild(item);
        });
    }

    function removeFile(index) {
        files.splice(index, 1);
        if (files.length === 0) {
            fileDropText.textContent = 'Click to choose files';
        } else {
            fileDropText.textContent = files.length + " file(s) selected";
        }
        renderFileList();
        updateEncryptButtonLabel();
    }

    function updateEncryptButtonLabel() {
        const count = files ? files.length : 0;
        encryptBtn.textContent = isProcessing
            ? 'Encrypting...'
            : 'Encrypt ' + count + ' File(s)';
    }

    // ------ Custom Password toggle ------
    customPasswordCheckbox.addEventListener('change', () => {
        useCustomPassword = customPasswordCheckbox.checked;
        if (useCustomPassword) {
            customPassInputWrapper.style.display = 'block';
            autoKeyHint.style.display = 'none';
        } else {
            customPassInputWrapper.style.display = 'none';
            autoKeyHint.style.display = 'block';
            customPasswordInput.value = '';
            customPassword = '';
        }
        setStatus('', '');
    });

    customPasswordInput.addEventListener('input', (e) => {
        customPassword = e.target.value;
    });

    // ------ Mode toggle ------
    function setMode(newMode) {
        mode = newMode;
        if (mode === 'encrypt') {
            modeEncryptBtn.classList.add('active');
            modeDecryptBtn.classList.remove('active');
            encryptSection.style.display = '';
            encryptResults.style.display = 'none';
            decryptSection.style.display = 'none';
            decryptResults.style.display = 'none';
            decryptedFiles = [];
            decryptKey = '';
            decryptKeyInput.value = '';
            setStatus('', '');
        } else {
            modeDecryptBtn.classList.add('active');
            modeEncryptBtn.classList.remove('active');
            encryptSection.style.display = 'none';
            encryptResults.style.display = 'none';
            decryptSection.style.display = '';
            decryptResults.style.display = 'none';
            decryptedFiles = [];
            decryptKey = '';
            decryptKeyInput.value = '';
            setStatus('', '');
        }
    }

    modeEncryptBtn.addEventListener('click', () => {
        files = [];
        encryptedFiles = [];
        generatedKeys = [];
        allEncryptedData = [];
        fileInput.value = '';
        fileDropText.textContent = 'Click to choose files';
        fileListEl.innerHTML = '';
        customPasswordCheckbox.checked = false;
        customPassInputWrapper.style.display = 'none';
        autoKeyHint.style.display = 'block';
        customPasswordInput.value = '';
        customPassword = '';
        setMode('encrypt');
        updateEncryptButtonLabel();
    });

    modeDecryptBtn.addEventListener('click', () => {
        setMode('decrypt');
    });

    // ------ Encryption ------
    encryptBtn.addEventListener('click', async () => {
        if (!files || files.length === 0) {
            setStatus('error', 'Please select at least one file.');
            return;
        }
        if (useCustomPassword && !customPassword) {
            setStatus('error', 'Please enter a password.');
            return;
        }

        isProcessing = true;
        updateEncryptButtonLabel();
        setStatus('', '');
        encryptedFiles = [];
        generatedKeys = [];
        const allData = [];

        try {
            for (const file of files) {
                const keyToUse = useCustomPassword ? customPassword : generateRandomKey();
                const arrayBuffer = await file.arrayBuffer();
                const fileData = new Uint8Array(arrayBuffer);
                const encrypted = encryptData(fileData, keyToUse);

                const metadata = {
                    fileName: file.name,
                    fileType: file.type || 'application/octet-stream',
                    fileSize: file.size,
                    encryptedData: Array.from(encrypted),
                    key: keyToUse,
                    timestamp: new Date().toISOString()
                };

                encryptedFiles.push(metadata);
                allData.push(metadata);
                if (!useCustomPassword) {
                    generatedKeys.push({ fileName: file.name, key: keyToUse });
                }
            }

            allEncryptedData = allData;
            files = [];
            fileInput.value = '';
            fileDropText.textContent = 'Click to choose files';
            fileListEl.innerHTML = '';
            customPasswordInput.value = '';
            customPassword = '';

            setStatus(
                'success',
                useCustomPassword
                    ? encryptedFiles.length + ' file(s) encrypted with your password!'
                    : encryptedFiles.length + ' file(s) encrypted! Copy all keys before proceeding.'
            );

            // show results block
            encryptSection.style.display = 'none';
            encryptResults.style.display = '';
            encryptResultsTitle.textContent = encryptedFiles.length + ' File(s) Encrypted!';

            if (generatedKeys.length > 0) {
                keysContainer.style.display = '';
                renderKeys();
            } else {
                keysContainer.style.display = 'none';
            }
        } catch (err) {
            console.error(err);
            setStatus('error', 'Encryption failed.');
        } finally {
            isProcessing = false;
            updateEncryptButtonLabel();
        }
    });

    function renderKeys() {
        keysList.innerHTML = '';
        generatedKeys.forEach((item) => {
            const wrapper = document.createElement('div');
            wrapper.className = 'key-item';

            const name = document.createElement('div');
            name.className = 'key-filename';
            name.textContent = item.fileName;
            wrapper.appendChild(name);

            const row = document.createElement('div');
            row.className = 'key-row';

            const code = document.createElement('div');
            code.className = 'key-code';
            code.textContent = item.key;
            row.appendChild(code);

            const btn = document.createElement('button');
            btn.className = 'key-copy-btn';
            btn.textContent = 'Copy';
            btn.onclick = () => {
                navigator.clipboard.writeText(item.key)
                    .then(() => {
                        setStatus('success', 'Key copied to clipboard!');
                        setTimeout(() => setStatus('', ''), 1800);
                    })
                    .catch(() => {
                        setStatus('error', 'Failed to copy key.');
                    });
            };
            row.appendChild(btn);

            wrapper.appendChild(row);
            keysList.appendChild(wrapper);
        });
    }

    // Download .encrypted files (JSON metadata)
    function downloadEncryptedFile(encFile) {
        const dataStr = JSON.stringify(encFile);
        const blob = new Blob([dataStr], { type: 'application/json' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = encFile.fileName + '.encrypted';
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        URL.revokeObjectURL(url);
    }

    downloadEncryptedBtn.addEventListener('click', () => {
        if (!encryptedFiles || encryptedFiles.length === 0) {
            setStatus('error', 'No encrypted files to download.');
            return;
        }
        encryptedFiles.forEach(downloadEncryptedFile);
        setStatus('success', 'All encrypted files downloaded!');
        setTimeout(() => setStatus('', ''), 1800);
    });

    encryptNewBtn.addEventListener('click', () => {
        encryptedFiles = [];
        generatedKeys = [];
        fileInput.value = '';
        files = [];
        fileDropText.textContent = 'Click to choose files';
        fileListEl.innerHTML = '';
        customPasswordCheckbox.checked = false;
        customPassInputWrapper.style.display = 'none';
        autoKeyHint.style.display = 'block';
        customPasswordInput.value = '';
        customPassword = '';
        encryptSection.style.display = '';
        encryptResults.style.display = 'none';
        setStatus('', '');
        updateEncryptButtonLabel();
    });

    // ------ Decryption ------
    decryptKeyInput.addEventListener('input', (e) => {
        decryptKey = e.target.value;
    });

    pasteKeyBtn.addEventListener('click', async () => {
        try {
            const text = await navigator.clipboard.readText();
            decryptKey = text;
            decryptKeyInput.value = text;
            setStatus('success', 'Key pasted from clipboard!');
            setTimeout(() => setStatus('', ''), 1800);
        } catch (err) {
            console.error(err);
            setStatus('error', 'Failed to paste from clipboard.');
        }
    });

    decryptBtn.addEventListener('click', async () => {
        if (!decryptKey) {
            setStatus('error', 'Please enter the decryption key.');
            return;
        }
        if (!allEncryptedData || allEncryptedData.length === 0) {
            setStatus('error', 'No encrypted files available in memory. Encrypt files first or parse .encrypted files in code (advanced).');
            return;
        }

        isProcessing = true;
        decryptResults.style.display = 'none';
        decryptedFiles = [];
        setStatus('', '');

        try {
            const newDecryptedFiles = [];
            for (const encFile of allEncryptedData) {
                if (encFile.key === decryptKey) {
                    const encryptedArray = new Uint8Array(encFile.encryptedData);
                    const decryptedArr = decryptData(encryptedArray, decryptKey);
                    const blob = new Blob([decryptedArr], { type: encFile.fileType });
                    newDecryptedFiles.push({
                        blob,
                        fileName: encFile.fileName,
                        fileType: encFile.fileType
                    });
                }
            }

            if (newDecryptedFiles.length > 0) {
                decryptedFiles = newDecryptedFiles;
                renderDecryptedFiles();
                decryptResults.style.display = '';
                decryptResultsTitle.textContent = decryptedFiles.length + ' File(s) Decrypted!';
                setStatus('success', decryptedFiles.length + ' file(s) decrypted successfully!');
                decryptKey = '';
                decryptKeyInput.value = '';
            } else {
                setStatus('error', 'No files found with this key. Please check the key and try again.');
                decryptedFiles = [];
                decryptResults.style.display = 'none';
            }
        } catch (err) {
            console.error(err);
            setStatus('error', 'Decryption failed. Please check your key.');
            decryptedFiles = [];
            decryptResults.style.display = 'none';
        } finally {
            isProcessing = false;
        }
    });

    function renderDecryptedFiles() {
        decryptList.innerHTML = '';
        decryptedFiles.forEach((file, idx) => {
            const row = document.createElement('div');
            row.className = 'decrypt-item';

            const span = document.createElement('span');
            span.textContent = file.fileName;
            row.appendChild(span);

            const btn = document.createElement('button');
            btn.className = 'download-btn-sm';
            btn.textContent = 'Download';
            btn.onclick = () => downloadDecryptedFile(file);
            row.appendChild(btn);

            decryptList.appendChild(row);
        });
    }

    function downloadDecryptedFile(file) {
        const url = URL.createObjectURL(file.blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = file.fileName;
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        URL.revokeObjectURL(url);
    }

    downloadDecryptedAllBtn.addEventListener('click', () => {
        if (!decryptedFiles || decryptedFiles.length === 0) {
            setStatus('error', 'No decrypted files to download.');
            return;
        }
        decryptedFiles.forEach(downloadDecryptedFile);
        setStatus('success', 'All decrypted files downloaded!');
        setTimeout(() => setStatus('', ''), 1800);
    });

    decryptMoreBtn.addEventListener('click', () => {
        decryptedFiles = [];
        decryptResults.style.display = 'none';
        setStatus('', '');
    });

    // Initial
    updateEncryptButtonLabel();
    setMode('encrypt');
</script>
</body>
</html>
"""

@app.route("/")
def index():
    return Response(HTML_PAGE, mimetype="text/html")


if __name__ == "__main__":
    # You can change host/port if needed
    app.run(debug=True)