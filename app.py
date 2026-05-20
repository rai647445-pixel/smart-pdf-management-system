from flask import Flask, render_template, request, redirect, session, send_file
from flask_mysqldb import MySQL
from werkzeug.utils import secure_filename
import os

from utils.pdf_converter import image_to_pdf
from utils.reverse_converter import pdf_to_text
from utils.pdf_merger import merge_pdfs
from utils.pdf_splitter import split_pdf

app = Flask(__name__)
app.secret_key = 'secretkey'

UPLOAD_FOLDER = 'uploads'
CONVERTED_FOLDER = 'converted'

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['CONVERTED_FOLDER'] = CONVERTED_FOLDER

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'pdf_system'

mysql = MySQL(app)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        cur = mysql.connection.cursor()
        cur.execute("INSERT INTO users(name,email,password) VALUES(%s,%s,%s)",
                    (name, email, password))
        mysql.connection.commit()
        cur.close()

        return redirect('/login')

    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        cur = mysql.connection.cursor()
        cur.execute("SELECT * FROM users WHERE email=%s AND password=%s",
                    (email, password))

        user = cur.fetchone()

        if user:
            session['user'] = user[1]
            return redirect('/dashboard')

    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/image_to_pdf', methods=['POST'])
def convert_image_to_pdf():
    file = request.files['file']
    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)

    output = image_to_pdf(filepath)
    return send_file(output, as_attachment=True)

@app.route('/pdf_to_text', methods=['POST'])
def convert_pdf_to_text():
    file = request.files['file']
    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)

    output = pdf_to_text(filepath)
    return send_file(output, as_attachment=True)

@app.route('/merge_pdf', methods=['POST'])
def merge_pdf_route():
    files = request.files.getlist('files')
    paths = []

    for file in files:
        filename = secure_filename(file.filename)
        path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(path)
        paths.append(path)

    output = merge_pdfs(paths)
    return send_file(output, as_attachment=True)

@app.route('/split_pdf', methods=['POST'])
def split_pdf_route():
    file = request.files['file']
    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)

    output = split_pdf(filepath)
    return send_file(output, as_attachment=True)

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
