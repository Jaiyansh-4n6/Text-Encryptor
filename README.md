# 🔐 Text Encryption Tool

A secure multi-algorithm text encryption and decryption application built using **Python** and **Streamlit**.
This project demonstrates the implementation of modern and classical cryptographic algorithms including:

* AES-256 Encryption
* DES Encryption
* RSA-2048 Encryption

The application provides a clean and interactive UI for secure text encryption and decryption while also demonstrating real-world cryptographic communication concepts.

---

# 📌 Features

## AES Encryption

* AES-256 Encryption
* CBC Mode
* SHA256 Key Derivation
* Secure Random IV Generation
* Base64 Encoded Ciphertext
* Invalid Key Detection
* Corrupted Data Detection

---

## DES Encryption

* DES Encryption
* CBC Mode
* SHA256 Based DES Key Derivation
* Secure Random IV Generation
* Base64 Encoded Ciphertext
* Invalid Key Detection
* Corrupted Data Detection

---

## RSA Encryption

* RSA-2048 Key Pair Generation
* Public Key Encryption
* Private Key Decryption
* OAEP Secure Padding
* Cross-device Encryption Compatibility
* Realistic Public/Private Key Communication Workflow

---

# 🛠️ Technologies Used

* Python
* Streamlit
* PyCryptodome

---

# 📂 Project Structure

```bash
Text-Encryption-Tool/
│
├── Encryption/
│   ├── __init__.py
│   ├── aes_handler.py
│   ├── des_handler.py
│   └── rsa_handler.py
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

# ⚙️ Installation

## 1. Clone the Repository

```bash
git clone https://github.com/Jaiyansh12/Text-Encryptor.git
```

---

## 2. Move Into Project Directory

```bash
cd Text-Encryptor
```

---

## 3. Create Virtual Environment (Recommended)

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Running the Application

```bash
streamlit run app.py
```

---

# 🔑 AES / DES Workflow

1. Select AES or DES from sidebar
2. Enter plain text
3. Enter secret key
4. Click Encrypt Text
5. Copy encrypted output
6. Paste encrypted text into decryption section
7. Enter same secret key
8. Click Decrypt Text

---

# 🔐 RSA Workflow

## Step 1 — Generate RSA Keys

* Select RSA from sidebar
* Click Generate RSA Keys
* Public and Private keys will be generated

---

## Step 2 — Share Public Key

* Share ONLY the Public Key
* Keep Private Key secret and secure

---

## Step 3 — Encrypt Message

* Paste recipient’s Public Key
* Enter plain text
* Click Encrypt Text

---

## Step 4 — Decrypt Message

* Paste encrypted text
* Paste matching Private Key
* Click Decrypt Text

---

# 🔄 Real RSA Communication Example

## User A

* Generates Public Key A and Private Key A
* Shares Public Key A

## User B

* Uses Public Key A to encrypt message
* Sends encrypted message to User A

## User A

* Uses Private Key A to decrypt message

This demonstrates real asymmetric encryption communication.

---

# 🔒 Security Features

* AES-256 Encryption
* RSA-2048 Encryption
* CBC Mode Encryption
* OAEP Secure RSA Padding
* SHA256 Key Derivation
* Secure Random IV Generation
* Base64 Safe Cipher Encoding
* Invalid Key Detection
* Corrupted Data Detection
* Session-based RSA Key Handling

---

# ⚠️ Important Notes

## DES

DES is included for educational purposes only because it is outdated and less secure compared to modern encryption algorithms.

---

## RSA

RSA is intended for secure communication and short encrypted messages.

---

# 🚀 Future Improvements

* Hybrid RSA + AES encryption
* File encryption support
* Download generated RSA keys

---

# 👨‍💻 Author

**Jaiyansh Dhaulakhandi**

---

# 📜 License

This project is developed under MIT License for educational purposes.
