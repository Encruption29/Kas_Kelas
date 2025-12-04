# modul_kas.py

def input_data():
    nama = input("Masukkan nama siswa: ")
    try:
        setoran = int(input("Masukkan jumlah setoran: "))
    except ValueError:
        print("Setoran harus berupa angka!")
        return None, None
    return nama, setoran


def proses_data(data_kas, nama, setoran):
    data_kas.append({
        "nama": nama,
        "setoran": setoran
    })
    return data_kas


def output_data(data_kas):
    print("\n=== Daftar Uang Kas Kelas ===")
    total = 0
    for d in data_kas:
        print(f"{d['nama']} -> Rp{d['setoran']}")
        total += d['setoran']
    
    print("---------------------------------")
    print(f"Total Uang Kas: Rp{total}")
