
# PROGRAM BUKU SEDERHANA DENGAN PERULANGAN

daftar_buku = [
    "Belajar Python",
    "Pemrograman Artificial Intelligence",
    "Dasar-Dasar Komputer",
    "Belajar HTML dan CSS",
    "Algoritma Pemrograman",
    "Matematika Diskrit",
    "Machine Learning",
    "Pemrograman Java"
]

while True:
    print("================================")
    print("       PROGRAM BUKU SEDERHANA")
    print("================================")
    print("1. Lihat Daftar Buku")
    print("2. Tambah Buku")
    print("3. Cari Buku")
    print("4. Hapus Buku")
    print("5. Keluar")
    print("================================")

    pilihan = input("Pilih menu (1-5): ")

    # 1. Lihat daftar buku
    if pilihan == "1":
        print("========== DAFTAR BUKU ==========")

        for nomor, buku in enumerate(daftar_buku, start=1):
            print(f"{nomor}. {buku}")

    # 2. Tambah buku
    elif pilihan == "2":
        print("========== TAMBAH BUKU ==========")
        nama_buku = input("Masukkan judul buku: ")

        daftar_buku.append(nama_buku)
        print("Buku berhasil ditambahkan!")

    # 3. Cari buku menggunakan nomor
    elif pilihan == "3":
        print("========== CARI BUKU ==========")

        for nomor, buku in enumerate(daftar_buku, start=1):
            print(f"{nomor}. {buku}")

        nomor = int(input("Masukkan nomor buku yang dicari: "))

        if 1 <= nomor <= len(daftar_buku):
            print("Buku ditemukan:", daftar_buku[nomor - 1])
        else:
            print("Nomor buku tidak tersedia!")

    # 4. Hapus buku menggunakan nomor
    elif pilihan == "4":
        print("========== HAPUS BUKU ==========")

        for nomor, buku in enumerate(daftar_buku, start=1):
            print(f"{nomor}. {buku}")

        nomor = int(input("Masukkan nomor buku yang ingin dihapus: "))

        if 1 <= nomor <= len(daftar_buku):
            buku = daftar_buku.pop(nomor - 1)
            print(f"Buku '{buku}' berhasil dihapus!")
        else:
            print("Nomor buku tidak tersedia!")

    # 5. Keluar
    elif pilihan == "5":
        print("Terima kasih telah menggunakan program!")
        break

    else:
        print("Pilihan tidak valid!")