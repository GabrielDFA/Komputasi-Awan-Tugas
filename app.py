from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    hasil = None
    error = None
    
    # Jika pengguna menekan tombol "Hitung" (POST request)
    if request.method == 'POST':
        try:
            # Mengambil data dari form
            angka1 = float(request.form['angka1'])
            angka2 = float(request.form['angka2'])
            operasi = request.form['operasi']

            # Logika perhitungan
            if operasi == 'tambah':
                hasil = angka1 + angka2
            elif operasi == 'kurang':
                hasil = angka1 - angka2
            elif operasi == 'kali':
                hasil = angka1 * angka2
            elif operasi == 'bagi':
                if angka2 != 0:
                    hasil = angka1 / angka2
                else:
                    error = "Tidak bisa membagi dengan nol!"
        except ValueError:
            error = "Masukkan angka yang valid!"

    # Menampilkan halaman HTML dengan membawa variabel hasil/error
    return render_template('index.html', hasil=hasil, error=error)

if __name__ == '__main__':
    # Gunakan port yang disediakan oleh environment variable Azure, atau 5000 jika testing lokal
    import os
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)