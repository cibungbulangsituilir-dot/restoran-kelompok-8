# ==============================================================================
# APLIKASI PESANAN ANTAR RESTORAN KELOMPOK 8 (VERSI TERMINAL / CLI)
# Program Studi Sistem Informasi - ITB Visi Nusantara
# Mata Kuliah: Dasar Pemrograman Python
# ==============================================================================

# 1. STRUKTUR DATA LIST & DICTIONARY
daftar_menu = [
    {"id": 1, "nama": "Nasi Goreng Spesial Kelompok 8", "harga": 22000, "kategori": "Makanan"},
    {"id": 2, "nama": "Ayam Bakar Madu + Lalapan", "harga": 25000, "kategori": "Makanan"},
    {"id": 3, "nama": "Mie Tek-Tek Kuah Pedas", "harga": 18000, "kategori": "Makanan"},
    {"id": 4, "nama": "Es Teh Manis Jumbo", "harga": 6000, "kategori": "Minuman"},
    {"id": 5, "nama": "Es Jeruk Peras Segar", "harga": 8000, "kategori": "Minuman"}
]

tarif_ongkir = {
    1: ("Area Kampus / Sekitar Restoran", 5000),
    2: ("Dalam Kota (Jarak 3 - 7 km)", 10000),
    3: ("Luar Kecamatan (Jarak > 7 km)", 15000)
}

daftar_pesanan = []


# 2. FUNGSI-FUNGSI BUATAN SENDIRI (def)
def tampilkan_menu():
    """Menampilkan daftar menu makanan dan minuman menggunakan perulangan for."""
    print("\n" + "=" * 58)
    print("         DAFTAR MENU RESTORAN KELOMPOK 8")
    print("=" * 58)
    print(f"{'No':<4} | {'Nama Menu':<32} | {'Kategori':<8} | {'Harga'}")
    print("-" * 58)
    for item in daftar_menu:
        print(f"{item['id']:<4} | {item['nama']:<32} | {item['kategori']:<8} | Rp {item['harga']:,}")
    print("=" * 58)


def hitung_total_bayar(subtotal, biaya_ongkir):
    """Menghitung total keseluruhan menggunakan operator aritmatika."""
    return subtotal + biaya_ongkir


def buat_pesanan_antar():
    """Proses pemesanan antar oleh pelanggan dengan validasi input."""
    tampilkan_menu()
    keranjang = []
    subtotal = 0

    # Perulangan while untuk memilih beberapa menu
    while True:
        pilihan = input("\nMasukkan Nomor Menu yang dipilih (ketik '0' jika selesai): ").strip()
        if pilihan == "0":
            break

        # Validasi input angka
        if not pilihan.isdigit():
            print("[!] Input tidak valid. Harap masukkan angka nomor menu.")
            continue

        id_menu = int(pilihan)
        menu_ditemukan = None
        for m in daftar_menu:
            if m["id"] == id_menu:
                menu_ditemukan = m
                break

        if menu_ditemukan is None:
            print("[!] Nomor menu tidak tersedia. Silakan pilih nomor yang tertera.")
            continue

        jumlah_str = input(f"Jumlah porsi untuk '{menu_ditemukan['nama']}': ").strip()
        if not jumlah_str.isdigit() or int(jumlah_str) <= 0:
            print("[!] Jumlah porsi harus berupa angka lebih dari 0.")
            continue

        jumlah = int(jumlah_str)
        total_item = menu_ditemukan["harga"] * jumlah
        subtotal += total_item
        keranjang.append(f"{menu_ditemukan['nama']} (x{jumlah})")
        print(f"[+] Berhasil ditambahkan: {menu_ditemukan['nama']} x{jumlah} = Rp {total_item:,}")

    # Percabangan jika keranjang masih kosong
    if len(keranjang) == 0:
        print("\n[!] Pemesanan dibatalkan karena belum ada menu yang dipilih.")
        return

    # Input data pengantaran pelanggan
    print("\n--- DATA PENGANTARAN PELANGGAN ---")
    nama = input("Nama Penerima      : ").strip()
    no_hp = input("Nomor WhatsApp/HP  : ").strip()
    alamat = input("Alamat Pengantaran : ").strip()

    if nama == "" or no_hp == "" or alamat == "":
        print("[!] Data pelanggan tidak lengkap. Pemesanan dibatalkan.")
        return

    # Pemilihan zona ongkir dengan percabangan if-elif-else
    print("\nPilih Zona Pengantaran:")
    print("1. Area Kampus / Sekitar Restoran (Rp 5,000)")
    print("2. Dalam Kota / Jarak 3 - 7 km    (Rp 10,000)")
    print("3. Luar Kecamatan / Jarak > 7 km  (Rp 15,000)")

    zona_input = input("Pilih Zona (1/2/3): ").strip()
    if zona_input == "1":
        nama_zona, ongkir = tarif_ongkir[1]
    elif zona_input == "2":
        nama_zona, ongkir = tarif_ongkir[2]
    elif zona_input == "3":
        nama_zona, ongkir = tarif_ongkir[3]
    else:
        print("[!] Pilihan zona tidak valid, otomatis menggunakan Zona 2 (Dalam Kota).")
        nama_zona, ongkir = tarif_ongkir[2]

    total_akhir = hitung_total_bayar(subtotal, ongkir)
    kode_pesanan = f"K8-{len(daftar_pesanan) + 101}"

    data_transaksi = {
        "kode": kode_pesanan,
        "nama": nama,
        "no_hp": no_hp,
        "alamat": alamat,
        "zona": nama_zona,
        "items": ", ".join(keranjang),
        "subtotal": subtotal,
        "ongkir": ongkir,
        "total": total_akhir,
        "status": "Menunggu Konfirmasi"
    }
    daftar_pesanan.append(data_transaksi)

    # Cetak struk ringkasan pesanan
    print("\n" + "=" * 58)
    print("           STRUK PESANAN ANTAR BERHASIL DIBUAT")
    print("=" * 58)
    print(f"Kode Pesanan   : {kode_pesanan}")
    print(f"Nama Penerima  : {nama} ({no_hp})")
    print(f"Alamat Tujuan  : {alamat} [{nama_zona}]")
    print(f"Detail Menu    : {data_transaksi['items']}")
    print(f"Subtotal Menu  : Rp {subtotal:,}")
    print(f"Ongkos Kirim   : Rp {ongkir:,}")
    print("-" * 58)
    print(f"TOTAL BAYAR    : Rp {total_akhir:,}")
    print(f"Status         : {data_transaksi['status']}")
    print("=" * 58)


def lacak_pesanan():
    """Mencari status pesanan berdasarkan kode pesanan."""
    print("\n--- LACAK STATUS PESANAN ANTAR ---")
    if len(daftar_pesanan) == 0:
        print("Belum ada pesanan yang tercatat di sistem.")
        return

    kode_cari = input("Masukkan Kode Pesanan (contoh: K8-101): ").strip().upper()
    ditemukan = False

    for p in daftar_pesanan:
        if p["kode"] == kode_cari:
            ditemukan = True
            print("\n" + "-" * 50)
            print(f"Kode Pesanan : {p['kode']}")
            print(f"Pemesan      : {p['nama']} ({p['no_hp']})")
            print(f"Alamat       : {p['alamat']}")
            print(f"Pesanan      : {p['items']}")
            print(f"Total Bayar  : Rp {p['total']:,}")
            print(f"Status Saat Ini : >> {p['status']} <<")
            print("-" * 50)
            break

    if not ditemukan:
        print(f"[!] Kode pesanan '{kode_cari}' tidak ditemukan.")


def kelola_admin():
    """Menu khusus Admin untuk memperbarui status pengantaran dan menambah menu."""
    print("\n--- LOGIN ADMIN RESTORAN KELOMPOK 8 ---")
    username = input("Username: ").strip()
    password = input("Password: ").strip()

    if username != "admin" or password != "kelompok8":
        print("[!] Akses ditolak! Username atau password salah.")
        return

    while True:
        print("\n=== DASHBOARD ADMIN KELOMPOK 8 ===")
        print("1. Lihat Semua Pesanan & Update Status Kurir")
        print("2. Tambah Menu Makanan/Minuman Baru")
        print("3. Kembali ke Menu Utama")
        pilih_admin = input("Pilih menu admin (1-3): ").strip()

        if pilih_admin == "1":
            if len(daftar_pesanan) == 0:
                print("\nBelum ada pesanan masuk.")
            else:
                print("\n--- DAFTAR PESANAN MASUK ---")
                for idx, p in enumerate(daftar_pesanan, start=1):
                    print(f"{idx}. [{p['kode']}] {p['nama']} | Total: Rp {p['total']:,} | Status: {p['status']}")

                kode_upd = input("\nMasukkan Kode Pesanan yang ingin diubah statusnya (atau Enter untuk batal): ").strip().upper()
                if kode_upd != "":
                    for p in daftar_pesanan:
                        if p["kode"] == kode_upd:
                            print("Pilih Status Baru:")
                            print("1. Sedang Dimasak")
                            print("2. Dalam Pengantaran Kurir")
                            print("3. Selesai Diterima")
                            st = input("Pilih (1/2/3): ").strip()
                            if st == "1":
                                p["status"] = "Sedang Dimasak"
                            elif st == "2":
                                p["status"] = "Dalam Pengantaran Kurir"
                            elif st == "3":
                                p["status"] = "Selesai Diterima"
                            else:
                                print("[!] Pilihan status tidak valid.")
                                break
                            print(f"[✓] Status pesanan {p['kode']} diperbarui menjadi: {p['status']}")
                            break
                    else:
                        print("[!] Kode pesanan tidak ditemukan.")

        elif pilih_admin == "2":
            print("\n--- TAMBAH MENU BARU ---")
            nama_baru = input("Nama Menu Baru : ").strip()
            kat_baru = input("Kategori (Makanan/Minuman) : ").strip().capitalize()
            harga_str = input("Harga Menu (Rp): ").strip()

            if nama_baru != "" and harga_str.isdigit() and int(harga_str) > 0:
                id_baru = len(daftar_menu) + 1
                daftar_menu.append({
                    "id": id_baru,
                    "nama": nama_baru,
                    "harga": int(harga_str),
                    "kategori": kat_baru if kat_baru in ["Makanan", "Minuman"] else "Makanan"
                })
                print(f"[✓] Menu '{nama_baru}' berhasil ditambahkan ke daftar!")
            else:
                print("[!] Input tidak valid. Pastikan nama terisi dan harga berupa angka.")

        elif pilih_admin == "3":
            break
        else:
            print("[!] Pilihan tidak valid.")


# 3. PROGRAM UTAMA (PERULANGAN MENU INTERAKTIF)
def main():
    while True:
        print("\n" + "*" * 58)
        print("   SELAMAT DATANG DI RESTORAN KELOMPOK 8 (PESAN ANTAR)")
        print("      Prodi Sistem Informasi - ITB Visi Nusantara")
        print("*" * 58)
        print("1. Lihat Daftar Menu")
        print("2. Buat Pesanan Antar")
        print("3. Lacak Status Pesanan")
        print("4. Login Admin Restoran")
        print("5. Keluar Aplikasi")
        print("*" * 58)

        pilihan_utama = input("Pilih menu (1-5): ").strip()

        if pilihan_utama == "1":
            tampilkan_menu()
        elif pilihan_utama == "2":
            buat_pesanan_antar()
        elif pilihan_utama == "3":
            lacak_pesanan()
        elif pilihan_utama == "4":
            kelola_admin()
        elif pilihan_utama == "5":
            print("\nTerima kasih telah menggunakan Aplikasi Restoran Kelompok 8!")
            break
        else:
            print("\n[!] Pilihan tidak tersedia. Silakan masukkan angka 1 sampai 5.")


if __name__ == "__main__":
    main()
