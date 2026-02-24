from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def materi():
    return render_template('materi.html')

# ================= HARDWARE =================
@app.route('/hardware')
def hardware():
    return render_template('hardware.html')

@app.route('/cpu')
def cpu():
    return render_template('cpu.html')

# ================= SOFTWARE =================
@app.route('/software')
def software():
    return render_template('software.html')

@app.route('/os')
def os():
    return render_template('os.html')

# ================= DATABASE =================
@app.route('/database')
def database():
    return render_template('database.html')

@app.route('/db_pengertian')
def db_pengertian():
    return render_template('db_pengertian.html')

# ================= JARINGAN =================
@app.route('/jaringan')
def jaringan():
    return render_template('jaringan.html')

@app.route('/jenis_jaringan')
def jenis_jaringan():
    return render_template('jenis_jaringan.html')

if __name__ == '__main__':
    app.run(debug=True)