from modul_kas import input_data, proses_data, output_data

data_kas = []

while True:
    print("\n===== PROGRAM UANG KAS KELAS =====")
    print("1. Input Setoran")
    print("2. Tampilkan Data")
    print("3. Keluar")
    
    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        nama, setoran = input_data()
        if nama is not None:
            data_kas = proses_data(data_kas, nama, setoran)

    elif pilihan == "2":
        output_data(data_kas)

    elif pilihan == "3":
        print("Program selesai. Terima kasih!")
        break
    else:
        print("Pilihan tidak valid!")