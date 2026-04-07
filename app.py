from flask import Flask, request, redirect, url_for, session, send_file
import os
from cryptography.fernet import Fernet

app = Flask(__name__)
app.secret_key = "supersecretkey"

UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# Key management
KEY_FILE = 'secret.key'

def load_key():
    if os.path.exists(KEY_FILE):
        return open(KEY_FILE, 'rb').read()
    else:
        key = Fernet.generate_key()
        with open(KEY_FILE, 'wb') as f:
            f.write(key)
        return key

key = load_key()
cipher = Fernet(key)

# Dummy user (for demo)
USER = {"username": "admin", "password": "1234"}


# 🔐 LOGIN
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        if request.form['username'] == USER['username'] and request.form['password'] == USER['password']:
            session['user'] = request.form['username']
            return redirect('/')
        else:
            return "❌ Invalid credentials"

    return '''
    <h2>Login</h2>
    <form method="POST">
        Username: <input type="text" name="username"><br><br>
        Password: <input type="password" name="password"><br><br>
        <button type="submit">Login</button>
    </form>
    '''


# 🔓 LOGOUT
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/login')


# 🏠 HOME
@app.route('/')
def home():
    if 'user' not in session:
        return redirect('/login')

    return '''
    <h2>Secure File System 🔐</h2>
    <a href="/upload">Upload File</a><br><br>
    <a href="/files">View Files</a><br><br>
    <a href="/logout">Logout</a>
    '''


# 📤 UPLOAD
@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if 'user' not in session:
        return redirect('/login')

    if request.method == 'POST':
        file = request.files['file']

        if file.filename == '':
            return "❌ No file selected"

        filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)

        data = file.read()
        encrypted_data = cipher.encrypt(data)

        with open(filepath, 'wb') as f:
            f.write(encrypted_data)

        return f"🔐 File '{file.filename}' encrypted & stored!"

    return '''
    <h2>Upload File</h2>
    <form method="POST" enctype="multipart/form-data">
        <input type="file" name="file">
        <button type="submit">Upload</button>
    </form>
    '''


# 📂 FILE LIST
@app.route('/files')
def files():
    if 'user' not in session:
        return redirect('/login')

    file_list = os.listdir(UPLOAD_FOLDER)

    links = ""
    for file in file_list:
        links += f"<li>{file} - <a href='/download/{file}'>Download</a></li>"

    return f"<h2>Stored Files</h2><ul>{links}</ul>"


# ⬇️ DOWNLOAD + DECRYPT
@app.route('/download/<filename>')
def download(filename):
    if 'user' not in session:
        return redirect('/login')

    filepath = os.path.join(UPLOAD_FOLDER, filename)

    with open(filepath, 'rb') as f:
        encrypted_data = f.read()

    decrypted_data = cipher.decrypt(encrypted_data)

    temp_path = os.path.join(UPLOAD_FOLDER, "temp_" + filename)

    with open(temp_path, 'wb') as f:
        f.write(decrypted_data)

    return send_file(temp_path, as_attachment=True)


if __name__ == '__main__':
    app.run(debug=True, port=5050)