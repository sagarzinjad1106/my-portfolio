from flask import Flask, render_template, send_from_directory
import os

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/certificate/<filename>')
def view_certificate(filename):
    cert_folder = os.path.join(app.root_path, 'static', 'certificates')
    return send_from_directory(cert_folder, filename)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
