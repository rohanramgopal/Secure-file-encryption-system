# 🔐 Secure File Encryption System

A web-based secure file storage system that encrypts files before storing and decrypts them only for authorized users.

---

## 🚀 Features

- 🔐 AES-based file encryption (Fernet)
- 👤 User authentication (login system)
- 📂 Secure file upload & storage
- 🔓 Decryption during download
- 🛡️ Access control using sessions

---

## 🛠️ Tech Stack

- Python
- Flask
- Cryptography (Fernet - AES)
- HTML (basic templates)

---

## 🔐 How It Works

1. User logs into the system
2. Uploads a file
3. File is encrypted using a secret key
4. Encrypted file is stored securely
5. When downloading → file is decrypted and served

---

## ▶️ Run Locally

git clone https://github.com/rohanramgopal/Secure-file-encryption-system.git  
cd Secure-file-encryption-system  
pip install -r requirements.txt  
python app.py  

---

## 🔑 Login

Username: admin  
Password: 1234  

---

## 👨‍💻 Author

Rohan Ramgopal
