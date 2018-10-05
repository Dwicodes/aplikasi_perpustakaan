buku = []
id_counter = 1

def tampilkan_menu():
    print("\n=== Aplikasi Perpustakaan ===")
    print("1. Tambah Buku")
    print("2. Lihat Daftar Buku")
    print("3. Edit Buku")
    print("4. Hapus Buku")
    print("5. Keluar")

def tambah_buku():
    global id_counter
    judul = input("Judul buku: ")
    pengarang = input("Nama pengarang: ")
    tahun = input("Tahun terbit: ")
    buku.append({
        "id": id_counter,
        "judul": judul,
        "pengarang": pengarang,
        "tahun": tahun
    })
    print(f"Buku '{judul}' berhasil ditambahkan.")
    id_counter += 1

def lihat_buku():
    if not buku:
        print("Belum ada data buku.")
    else:
        print("\n=== Daftar Buku ===")
        for b in buku:
            print(f"ID: {b['id']} | Judul: {b['judul']} | Pengarang: {b['pengarang']} | Tahun: {b['tahun']}")

def edit_buku():
    id_buku = int(input("Masukkan ID buku yang ingin diedit: "))
    for b in buku:
        if b['id'] == id_buku:
            b['judul'] = input(f"Judul baru ({b['judul']}): ") or b['judul']
            b['pengarang'] = input(f"Pengarang baru ({b['pengarang']}): ") or b['pengarang']
            b['tahun'] = input(f"Tahun baru ({b['tahun']}): ") or b['tahun']
            print("Buku berhasil diperbarui.")
            return
    print("Buku tidak ditemukan.")

def hapus_buku():
    id_buku = int(input("Masukkan ID buku yang ingin dihapus: "))
    for b in buku:
        if b['id'] == id_buku:
            buku.remove(b)
            print("Buku berhasil dihapus.")
            return
    print("Buku tidak ditemukan.")

# Main Loop
while True:
    tampilkan_menu()
    pilihan = input("Pilih menu (1-5): ")

    if pilihan == "1":
        tambah_buku()
    elif pilihan == "2":
        lihat_buku()
    elif pilihan == "3":
        edit_buku()
    elif pilihan == "4":
        hapus_buku()
    elif pilihan == "5":
        print("Terima kasih telah menggunakan aplikasi.")
        break
    else:
        print("Pilihan tidak valid. Coba lagi.")
