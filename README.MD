# Contoh Modularisasi Program Python: Sistem Pengelolaan Uang Kas Kelas
Proyek ini mendemonstrasikan konsep modularisasi dalam Python melalui contoh program “Sistem Pengelolaan Uang Kas”, yang terdiri dari beberapa modul yang saling terhubung.

## Apa itu Modularisasi?
Modularisasi adalah teknik pemrograman yang membagi program besar menjadi bagian-bagian kecil yang lebih terstruktur (modul). Setiap modul memiliki peran atau fungsi tertentu sehingga:
- **Lebih mudah dikelola dan dipahami**
- **Dapat digunakan kembali di bagian program lain**
- **Memudahkan kerja tim, karena modul bisa dikerjakan terpisah**
- **Memudahkan debugging, karena kesalahan dapat dicari per modul**
- **Pemeliharaan lebih sederhana, cukup edit modul tertentu saja**

## Struktur Proyek
kas_kelas/
├── modul_input.py        # Modul untuk input data
├── modul_proses.py       # Modul untuk memproses data kas
├── modul_output.py       # Modul untuk menampilkan laporan
├── main.py               # Program utama
└── README.md             # Dokumentasi ini

## Penjelasan Modul
### 1. `modul_input.py`
Modul ini menangani semua input yang diberikan pengguna:
- `input_nama()` — mengambil nama siswa
- `input_setoran()` — mengambil jumlah setoran
- `input_menu()` — meminta pilihan menu

2. modul_proses.py
Modul ini berisi proses utama dalam sistem uang kas:
- `tambah_setoran(data, nama, setoran)` — menambah data kas
- `hitung_total(data)` — menghitung total uang yang terkumpul

3. modul_output.py
Modul ini menampilkan laporan kas:
- `tampilkan_data(data)` — menampilkan daftar penyetor
- `tampilkan_total(data)` — menampilkan total kas

4. main.py
Program utama yang:
- Mengimpor modul lain
- Mengontrol menu
- Menjalankan input → proses → output

## Cara Menjalankan Program
### Menjalankan program utama:

```bash
python main.py
```

Program akan menampilkan fitur:
- Tambah setoran
- Lihat laporan kas
- Keluar program

## Cara Menggunakan Modul di Program Lain
Contoh:
```python
# import fungsi dari modul_proses
from modul_proses import hitung_total

# menggunakan fungsi
total = hitung_total(data_kas)
```

## Konsep Penting Modularisasi yang Digunakan

### 1. Import Statement
```python
from modul_input import input_nama
import modul_output as out
```

### 2. if __name__ == "__main__":
Digunakan agar modul bisa dijalankan individual untuk testing:
```python
if __name__ == "__main__":
    print("Testing modul input...")
```

### 3. Docstring pada fungsi
```python
def hitung_total(data):
    """
    Menghitung total setoran uang kas.
    """
```

## Manfaat Modularisasi dalam Proyek Ini
- Kode kas kelas lebih terstruktur
- Fungsi mudah digunakan kembali
- Perubahan lebih mudah dilakukan
- Testing tiap modul lebih sederhana
- Program lebih profesional dan rapi

Ekstensi Proyek yang Dapat Dikembangkan
Kamu bisa menambah fitur seperti:
1. Simpan data ke file (CSV / JSON)
2. Hapus data setoran
3. Edit setoran siswa
4. Sistem login bendahara kelas

## Kesimpulan
Modularisasi membuat program lebih rapi, efisien, dan mudah dirawat. Dalam contoh ini, sistem uang kas dipecah menjadi modul input, proses, output, dan dijalankan dari file utama.