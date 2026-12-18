#!/usr/bin/env python3
"""
Python Dasar: Tipe Data String, Int, Float, dan Boolean
File demonstrasi lengkap dengan contoh dan latihan
"""

print("=" * 60)
print("TENTANG TIPE DATA DASAR PYTHON")
print("=" * 60)
print()


# ============================================================
# 1. STRING (str)
# ============================================================
print("=" * 60)
print("1. TIPE DATA STRING (str)")
print("=" * 60)
print()

# Contoh string
nama = "Dodi"
alamat = "Jl. Contoh No. 10"
pesan_selamat = "Selamat datang di Python!"

# Menampilkan string
print("Contoh string:")
print(f"  nama: {nama}")
print(f"  alamat: {alamat}")
print(f"  pesan: {pesan_selamat}")
print()

# Operasi string
print("Operasi umum pada string:")
teks = "Python"
print(f"  .upper(): {teks.upper()}")
print(f"  .lower(): {teks.lower()}")
print(f"  .replace('P', 'B'): {teks.replace('P', 'B')}")
print(f"  .upper()[0]: {teks.upper()[0]}")
print(f"  len(): {len(teks)}")
print()

# Contoh gabungan string (concatenation)
print("Penggabungan string:")
buah = "Apel"
warna = "Merah"
hasil = buah + " " + warna
print(f"  {buah} {warna} = {hasil}")
print()

# ============================================================
# 2. INTEGER (int)
# ============================================================
print("=" * 60)
print("2. TIPE DATA INTEGER (int)")
print("=" * 60)
print()

# Contoh integer
jumlah_barang = 10
harga_satuan = 5000
uang_punya = 100000

# Operasi aritmatika
total_harga = jumlah_barang * harga_satuan
sisa_uang = uang_punya - total_harga

print("Contoh hitungan:")
print(f"  {jumlah_barang} buah × Rp{harga_satuan:,} = Rp{total_harga:,}")
print(f"  Diberi uang Rp{uang_punya:,}, sisa: Rp{sisa_uang:,}")
print()

# Operasi matematika
print("Operasi matematika:")
a = 7
b = 3
print(f"  {a} + {b} = {a + b}")
print(f"  {a} - {b} = {a - b}")
print(f"  {a} × {b} = {a * b}")
print(f"  {a} ÷ {b} = {a / b}")  # pembagian selalu float di Python 3
print(f"  {a} // {b} = {a // b}")  # pembagian bulat (floor division)
print(f"  {a} % {b} = {a % b}")  # modulus (sisa pembagian)
print(f"  {a} pangkat 2 = {a ** 2}")
print()

# ============================================================
# 3. FLOAT (float)
# ============================================================
print("=" * 60)
print("3. TIPE DATA FLOAT (float)")
print("=" * 60)
print()

# Contoh float
harga_total = 15000.50
berat_badan = 65.5
suhu = 36.8

print("Contoh data desimal:")
print(f"  Harga total: Rp{harga_total:.2f}")
print(f"  Berat badan: {berat_badan} kg")
print(f"  Suhu tubuh: {suhu}°C")
print()

# Perhatian: 10.0 tetap float
print("Catatan penting:")
print(f"  type(10) = {type(10)}")
print(f"  type(10.0) = {type(10.0)}")
print(f"  10 / 2 = {10 / 2}, type = {type(10 / 2)}")
print()

# Operasi float
print("Operasi dengan float:")
panjang = 10.5
lebar = 5.2
luas = panjang * lebar
print(f"  {panjang} × {lebar} = {luas}")
print()

# ============================================================
# 4. BOOLEAN (bool)
# ============================================================
print("=" * 60)
print("4. TIPE DATA BOOLEAN (bool)")
print("=" * 60)
print()

# Contoh boolean
sudah_makan = True
stok_tersedia = False
login_berhasil = True

print("Contoh kondisi:")
print(f"  Sudah makan: {sudah_makan}")
print(f"  Stok tersedia: {stok_tersedia}")
print(f"  Login berhasil: {login_berhasil}")
print()

# Operasi perbandingan (semb returns boolean)
print("Hasil perbandingan (mengembalikan boolean):")
print(f"  10 > 5 = {10 > 5}")
print(f"  10 < 5 = {10 < 5}")
print(f"  'abc' == 'abc' = {'abc' == 'abc'}")
print(f"  5 != 5 = {5 != 5}")
print()

# Menggunakan boolean dalam kondisi
print("Menggunakan boolean dalam if:")
umur = 18
if umur >= 18:
    print("  Anda sudah dewasa.")
else:
    print("  Anda masih kanak-kanak.")
print()

# ============================================================
# 5. TIPE DATA LENGKAP (Bonus)
# ============================================================
print("=" * 60)
print("5. TIPE DATA LENGKAP (Bonus)")
print("=" * 60)
print()

# Mengetahui tipe data
print("Mengetahui tipe data variabel:")
variabel = "Hello"
print(f"  type('Hello') = {type(variabel)}")

variabel = 42
print(f"  type(42) = {type(variabel)}")

variabel = 3.14
print(f"  type(3.14) = {type(variabel)}")

variabel = True
print(f"  type(True) = {type(variabel)}")
print()

# Mengubah tipe data (type casting)
print("Mengubah tipe data (type casting):")
teks_angka = "10"
angka = int(teks_angka)
print(f"  int('{teks_angka}') = {angka}, type = {type(angka)}")

teks_desimal = "3.14"
desimal = float(teks_desimal)
print(f"  float('{teks_desimal}') = {desimal}, type = {type(desimal)}")

teks_dari_int = str(100)
print(f"  str(100) = '{teks_dari_int}', type = {type(teks_dari_int)}")
print()

# ============================================================
# LATIHAN PRAKTIS
# ============================================================
print("=" * 60)
print("LATIHAN PRAKTIS")
print("=" * 60)
print()

# Latihan 1: Menghitung luas persegi panjang
print("LATIHAN 1: Luas Persegi Panjang")
print("-" * 40)
try:
    panjang_latihan = float(input("Masukkan panjang: "))
    lebar_latihan = float(input("Masukkan lebar: "))
except EOFError:
    panjang_latihan = 10.5
    lebar_latihan = 5.2
    print(f"  (Menggunakan default: panjang={panjang_latihan}, lebar={lebar_latihan})")
luas_latihan = panjang_latihan * lebar_latihan
print(f"  Luas Persegi Panjang: {luas_latihan} satuan persegi\n")

# Latihan 2: Mengecek umur
print("LATIHAN 2: Cek Kelulusan")
print("-" * 40)
try:
    nilai_akhir = float(input("Masukkan nilai akhir (0-100): "))
except EOFError:
    nilai_akhir = 75.0
    print(f"  (Menggunakan default: nilai={nilai_akhir})")
lulus = nilai_akhir >= 60
print(f"  Status: {'LULUS' if lulus else 'TIDAK LULUS'}\n")

# Latihan 3: Kombinasi tipe data
print("LATIHAN 3: Format Nama")
print("-" * 40)
try:
    nama_latihan = input("Masukkan nama depan: ")
    umur_latihan = input("Masukkan umur: ")
except EOFError:
    nama_latihan = "Dodi"
    umur_latihan = "20"
    print(f"  (Menggunakan default: nama={nama_latihan}, umur={umur_latihan})")
print(f"  Nama: {nama_latihan}, Umur: {umur_latihan} tahun")

print()
print("=" * 60)
print("SELESAI!")
print("=" * 60)