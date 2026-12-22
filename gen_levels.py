import os, re, json

BASE = r'D:\laragon\www\belajar-python'
LEVELS_DIR = os.path.join(BASE, 'levels')

def update_file_paths(content):
    content = content.replace('href="belajar.html"', 'href="../belajar.html"')
    content = content.replace('href="ujian.html"', 'href="../ujian.html"')
    content = content.replace('href="game.html"', 'href="../game.html"')
    content = content.replace('src="img/logo.png"', 'src="../img/logo.png"')
    content = content.replace("url('img/bg-pattern-python.png')", "url('../img/bg-pattern-python.png')")
    return content

# Fix paths in level-1 and level-2
for f_name in ['level-1.html', 'level-2.html']:
    path = os.path.join(LEVELS_DIR, f_name)
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    with open(path, 'w', encoding='utf-8') as f:
        f.write(update_file_paths(content))

with open(os.path.join(LEVELS_DIR, 'level-2.html'), 'r', encoding='utf-8') as f:
    template = f.read()

# Question data: correct answer always at index 0 in data, rotated later
LEVELS = {
    3: {"topic": "Operator", "q": [
        {"q":"Hasil dari 10 // 3 adalah?","opts":["3","3.33","1","3.0"],"answer":0,"expl":"Pembagian bulat (//) membuang sisa, hasilnya 3."},
        {"q":"Operator untuk sisa bagi adalah?","opts":["%","//","/","**"],"answer":0,"expl":"Tanda % adalah modulus (sisa bagi)."},
        {"q":"Hasil dari 2 ** 4 adalah?","opts":["16","8","6","32"],"answer":0,"expl":"2 pangkat 4 = 16."},
        {"q":"Hasil dari 5 % 2 adalah?","opts":["1","2","0","2.5"],"answer":0,"expl":"5 dibagi 2 sisanya 1."},
        {"q":"Hasil dari 3 * 2 + 1 adalah?","opts":["7","9","6","12"],"answer":0,"expl":"Perkalian dulu: 3*2=6, lalu +1 = 7."}
    ]},
    4: {"topic": "Seleksi Kondisi", "q": [
        {"q":"Keyword untuk kondisi alternatif di Python adalah?","opts":["elif","else if","elseif","else"],"answer":0,"expl":"elif adalah singkatan dari else if."},
        {"q":"Jika x = 5, output dari if x > 3: print('A') else: print('B') adalah?","opts":["A","B","error","tidak ada"],"answer":0,"expl":"5 > 3 bernilai True, jadi mencetak A."},
        {"q":"Operator untuk 'tidak sama dengan' adalah?","opts":["!=","==","=",">="],"answer":0,"expl":"!= mengecek ketidaksamaan dua nilai."},
        {"q":"Blok else dijalankan ketika?","opts":["Semua kondisi if/elif salah","Kondisi if benar","Selalu dijalankan","Hanya saat elif"],"answer":0,"expl":"else adalah cabang terakhir jika semua kondisi di atas salah."},
        {"q":"Jika umur = 15, output dari if umur >= 17: print('Boleh') else: print('Belum') adalah?","opts":["Belum","Boleh","error","-"],"answer":0,"expl":"15 < 17 sehingga masuk ke blok else."}
    ]},
    5: {"topic": "Perulangan", "q": [
        {"q":"Berapa kali 'Hi' dicetak oleh for i in range(4)?","opts":["4","3","5","0"],"answer":0,"expl":"range(4) menghasilkan 4 iterasi (0,1,2,3)."},
        {"q":"Keyword untuk menghentikan perulangan lebih awal?","opts":["break","stop","exit","return"],"answer":0,"expl":"break menghentikan perulangan seketika."},
        {"q":"Hasil dari sum = 0; for i in range(1,4): sum += i adalah?","opts":["6","10","3","4"],"answer":0,"expl":"1+2+3 = 6."},
        {"q":"Perulangan yang cocok saat jumlah pengulangan belum pasti?","opts":["while","for","if","def"],"answer":0,"expl":"while berjalan selama kondisinya True."},
        {"q":"Output dari for i in range(3): print(i) adalah?","opts":["0 1 2","1 2 3","0 1 2 3","3"],"answer":0,"expl":"range(3) dimulai dari 0 sampai sebelum 3."}
    ]},
    6: {"topic": "Fungsi", "q": [
        {"q":"Keyword untuk membuat fungsi di Python adalah?","opts":["def","func","fun","function"],"answer":0,"expl":"def mendefinisikan fungsi baru."},
        {"q":"Keyword untuk mengembalikan nilai dari fungsi adalah?","opts":["return","yield","result","get"],"answer":0,"expl":"return mengirim hasil keluar dari fungsi."},
        {"q":"Hasil dari len('Python') adalah?","opts":["6","5","7","error"],"answer":0,"expl":"Kata Python terdiri dari 6 karakter."},
        {"q":"Variabel penerima nilai pada definisi fungsi disebut?","opts":["Parameter","Argumen","Nama fungsi","Kembalian"],"answer":0,"expl":"Parameter adalah variabel penerima di fungsi."},
        {"q":"Fungsi bawaan untuk mengambil input pengguna adalah?","opts":["input()","read()","scan()","get()"],"answer":0,"expl":"input() mengambil masukan dari keyboard."}
    ]},
    7: {"topic": "List & Dictionary", "q": [
        {"q":"Tanda kurung yang digunakan untuk List adalah?","opts":["[ ]","( )","{ }","< >"],"answer":0,"expl":"List ditulis dengan kurung siku."},
        {"q":"Method untuk menambah item di akhir List adalah?","opts":["append()","add()","insert()","push()"],"answer":0,"expl":"append() menambah item di akhir list."},
        {"q":"Indeks pertama pada List Python dimulai dari?","opts":["0","1","-1","Semua benar"],"answer":0,"expl":"Indexing Python selalu dimulai dari 0."},
        {"q":"Dictionary menyimpan data berpasangan?","opts":["key-value","index-value","nama-nilai","berurutan"],"answer":0,"expl":"Dictionary memakai pasangan kunci (key) dan nilai (value)."},
        {"q":"Hasil dari len([1, 2, 3, 4]) adalah?","opts":["4","3","5","error"],"answer":0,"expl":"List tersebut berisi 4 item."}
    ]},
    8: {"topic": "OOP Dasar", "q": [
        {"q":"Keyword untuk membuat class adalah?","opts":["class","struct","object","new"],"answer":0,"expl":"class adalah cetak biru (blueprint) objek."},
        {"q":"Fungsi inisialisasi yang otomatis dijalankan saat objek dibuat adalah?","opts":["__init__","__start__","init()","constructor"],"answer":0,"expl":"__init__ dipanggil otomatis saat objek dibuat."},
        {"q":"Parameter yang merujuk ke objek itu sendiri adalah?","opts":["self","this","obj","me"],"answer":0,"expl":"self merujuk ke instance saat ini."},
        {"q":"Hasil nyata dari sebuah class disebut?","opts":["Object","Fungsi","Variabel","Komentar"],"answer":0,"expl":"Object adalah instansiasi dari class."},
        {"q":"Method di dalam class didefinisikan dengan keyword?","opts":["def","fun","method","run"],"answer":0,"expl":"def mendefinisikan method di dalam class."}
    ]},
    9: {"topic": "String & Method", "q": [
        {"q":"Hasil dari 'hello'.upper() adalah?","opts":["HELLO","hello","Hello","error"],"answer":0,"expl":"upper() mengubah semua huruf menjadi kapital."},
        {"q":"Method untuk memisahkan string menjadi list adalah?","opts":["split()","cut()","divide()","separate()"],"answer":0,"expl":"split() memecah string berdasarkan pemisah."},
        {"q":"Hasil dari 'Py' + 'thon' adalah?","opts":["Python","Py thon","error","P ython"],"answer":0,"expl":"Operator + menyambung dua string."},
        {"q":"Hasil dari 'abc'.replace('a', 'x') adalah?","opts":["xbc","abc","axc","error"],"answer":0,"expl":"replace() mengganti semua huruf a menjadi x."},
        {"q":"Method untuk menghapus spasi di awal dan akhir string adalah?","opts":["strip()","trim()","cut()","clean()"],"answer":0,"expl":"strip() menghapus spasi di kedua ujung string."}
    ]},
    10: {"topic": "Error & Debugging", "q": [
        {"q":"Error yang muncul saat sintaks kode salah adalah?","opts":["SyntaxError","NameError","TypeError","ValueError"],"answer":0,"expl":"SyntaxError terjadi saat kode tidak sesuai aturan bahasa."},
        {"q":"Error yang muncul saat memakai variabel yang belum didefinisikan adalah?","opts":["NameError","SyntaxError","IndexError","KeyError"],"answer":0,"expl":"NameError terjadi saat nama variabel tidak dikenal."},
        {"q":"Blok yang digunakan untuk menangkap error adalah?","opts":["try-except","if-else","for-while","catch-error"],"answer":0,"expl":"try-except menangkap exception agar program tidak berhenti."},
        {"q":"Cara paling sederhana untuk melacak nilai saat program berjalan adalah?","opts":["print()","input()","len()","range()"],"answer":0,"expl":"print() menampilkan nilai untuk diperiksa."},
        {"q":"Pesan 'list index out of range' muncul saat?","opts":["Mengakses indeks di luar jumlah elemen","Membuat list kosong","Menghapus list","Menyalin list"],"answer":0,"expl":"Terjadi saat indeks melebihi panjang list dikurangi satu."}
    ]}
}

def rotate(opts, correct_idx, target_idx):
    correct = opts[correct_idx]
    others = [o for j, o in enumerate(opts) if j != correct_idx]
    new_opts = others[:target_idx] + [correct] + others[target_idx:]
    return new_opts, target_idx

for level_num in range(3, 11):
    data = LEVELS[level_num]
    topic = data["topic"]
    q_list = []
    for idx, q in enumerate(data["q"]):
        target = (level_num + idx) % 4
        opts, ans = rotate(q["opts"], q["answer"], target)
        q_list.append({"question": q["q"], "options": opts, "answer": ans, "explain": q["expl"]})
    q_json = json.dumps(q_list, ensure_ascii=False)

    c = template
    c = re.sub(r'const LEVEL_QUESTIONS = \[.*?\];', lambda m: 'const LEVEL_QUESTIONS = ' + q_json + ';', c, flags=re.DOTALL)
    c = c.replace('Level 2 - Game Akademi Python', f'Level {level_num} - Game Akademi Python')
    c = c.replace('Level 2 <span', f'Level {level_num} <span')
    c = c.replace('>2/10<', f'>{level_num}/10<')
    c = c.replace('⭐ Variabel & Tipe Data', f'⭐ {topic}')
    c = c.replace('py_level_2_progress', f'py_level_{level_num}_progress')
    c = c.replace('updateGlobalProgress(2)', f'updateGlobalProgress({level_num})')
    if level_num < 10:
        c = c.replace("window.location.href = 'level-3.html';", f"window.location.href = 'level-{level_num + 1}.html';")
        c = c.replace("'✅ Lanjut ke Level 3'", f"'✅ Lanjut ke Level {level_num + 1}'")
    else:
        c = c.replace("window.location.href = 'level-3.html';", "window.location.href = '../ujian.html';")
        c = c.replace("'✅ Lanjut ke Level 3'", "'🏆 Selesai! Ke Ujian'")

    with open(os.path.join(LEVELS_DIR, f'level-{level_num}.html'), 'w', encoding='utf-8') as f:
        f.write(c)

print('Selesai generate level 3-10')
