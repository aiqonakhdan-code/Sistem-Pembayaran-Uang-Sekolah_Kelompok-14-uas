BULAN = (
    "Juli", "Agustus", "September", "Oktober",
    "November", "Desember", "Januari", "Februari",
    "Maret", "April", "Mei", "Juni"
)

TARIF_SPP = {
    "SMP 7": 150000,
    "SMP 8": 175000,
    "SMP 9": 200000
}

ADMIN = {
    "admin": "admin123"
}

DAFTAR_SISWA = [
    ("10001", "Andi Pratama", "SMP 7"),
    ("10002", "Siti Rahma", "SMP 7"),
    ("10003", "Budi Santoso", "SMP 8"),
    ("10004", "Dewi Lestari", "SMP 8"),
    ("10005", "Rizky Ramadhan", "SMP 9"),
    ("10006", "Sinta Choirun Nisa", "SMP 9")
]

SISWA = {}

for nisn, nama, kelas in DAFTAR_SISWA:
    SISWA[nisn] = {
        "nama": nama,
        "kelas": kelas,
        "lunas": set(),
        "belum_lunas": set(BULAN)
    }

RIWAYAT = []


def rupiah(angka):
    return "Rp" + f"{angka:,}".replace(",", ".")


def login():
    print("\nLOGIN")
    print("1. Admin Tata Usaha")
    print("2. Siswa")

    pilihan = input("Pilih: ")

    if pilihan == "1":
        for percobaan in range(3):
            username = input("Username: ")
            password = input("Password: ")

            if username in ADMIN and ADMIN[username] == password:
                print("Login admin berhasil!")
                return "admin", username

            print("Username atau password salah periksa kembali !")

        print("Kesempatan login habis.")
        return "", ""

    elif pilihan == "2":
        nisn = input("Masukkan NISN harus 5 angka: ")

        if nisn in SISWA:
            siswa = SISWA[nisn]

            print("\nKONFIRMASI DATA SISWA")
            print("NISN:", nisn)
            print("Nama:", siswa["nama"])
            print("Kelas:", siswa["kelas"])

            konfirmasi = input("Apakah data benar? (y/n): ")

            if konfirmasi.lower() == "y":
                print("Login siswa berhasil!")
                return "siswa", nisn

        print("Login siswa gagal, nisn harus 5 angka.")
        return "", ""

    else:
        print("Pilihan tidak valid.")
        return "", ""


def bulan_belum_lunas(nisn):
    belum = []

    for bulan in BULAN:
        if bulan in SISWA[nisn]["belum_lunas"]:
            belum.append(bulan)

    return belum


def hitung_total(tarif, jumlah):
    return tarif * jumlah


def lihat_tagihan(nisn):
    siswa = SISWA[nisn]
    tarif = TARIF_SPP[siswa["kelas"]]
    belum = bulan_belum_lunas(nisn)

    print("\nTAGIHAN SPP")
    print("Nama:", siswa["nama"])
    print("NISN:", nisn)
    print("Kelas:", siswa["kelas"])
    print("Tarif SPP:", rupiah(tarif))

    print("\nDAFTAR BULAN")

    for bulan in BULAN:
        if bulan in siswa["lunas"]:
            print(bulan, "- LUNAS")
        else:
            print(bulan, "- BELUM LUNAS")

    print("\nJumlah tunggakan:", len(belum), "bulan")
    print("Total tagihan:", rupiah(tarif * len(belum)))


def bayar_spp(nisn):
    siswa = SISWA[nisn]
    tarif = TARIF_SPP[siswa["kelas"]]
    belum = bulan_belum_lunas(nisn)

    if len(belum) == 0:
        print("SPP sudah lunas semua.")
        return

    print("\nPEMBAYARAN SPP")
    print("Nama:", siswa["nama"])
    print("NISN:", nisn)
    print("Kelas:", siswa["kelas"])
    print("Tarif per bulan:", rupiah(tarif))

    print("\nDAFTAR BULAN BELUM LUNAS:")

    for nomor in range(len(BULAN)):
        bulan = BULAN[nomor]

        if bulan in siswa["belum_lunas"]:
            print(nomor + 1, ".", bulan)

    try:
        mulai = int(input("\nBayar mulai bulan nomor: "))
        sampai = int(input("Bayar sampai bulan nomor: "))
    except ValueError:
        print("Input harus berupa angka!")
        return

    if mulai < 1 or mulai > 12 or sampai < 1 or sampai > 12:
        print("Nomor bulan tidak valid!")
        return

    if mulai > sampai:
        print("Bulan mulai tidak boleh melebihi bulan akhir!")
        return

    bulan_dibayar = []

    for nomor in range(mulai - 1, sampai):
        bulan = BULAN[nomor]

        if bulan not in siswa["belum_lunas"]:
            print("Bulan", bulan, "sudah lunas!")
            print("Silakan ulangi pembayaran.")
            return

        bulan_dibayar.append(bulan)

    jumlah = len(bulan_dibayar)
    total = hitung_total(tarif, jumlah)

    print("\nRINCIAN PEMBAYARAN")
    print("Bulan:", ", ".join(bulan_dibayar))
    print("Jumlah bulan:", jumlah)
    print("Tarif per bulan:", rupiah(tarif))
    print("Total wajib bayar:", rupiah(total))

    while True:
        try:
            bayar = int(input("\nMasukkan uang pembayaran: Rp"))
        except ValueError:
            print("Input harus angka! Silakan ulangi.")
            continue

        if bayar < total:
            print("Uang pembayaran kurang!")
            print("Kekurangan:", rupiah(total - bayar))
            print("Silakan masukkan uang kembali.")

        elif bayar > total:
            print("Uang pembayaran terlalu banyak!")
            print("Kelebihan:", rupiah(bayar - total))
            print("Masukkan uang yang tepat.")

        else:
            print("Pembayaran sesuai!")
            break

    for bulan in bulan_dibayar:
        siswa["lunas"].add(bulan)
        siswa["belum_lunas"].remove(bulan)

    transaksi = {
        "nisn": nisn,
        "nama": siswa["nama"],
        "kelas": siswa["kelas"],
        "bulan": bulan_dibayar,
        "total": total,
        "bayar": bayar
    }

    RIWAYAT.append(transaksi)

    print("\nSTRUK PEMBAYARAN")
    print("Nama:", siswa["nama"])
    print("NISN:", nisn)
    print("Kelas:", siswa["kelas"])
    print("Bulan:", ", ".join(bulan_dibayar))
    print("Tarif:", rupiah(tarif))
    print("Total:", rupiah(total))
    print("Bayar:", rupiah(bayar))
    print("Kembalian: Rp0")
    print("Pembayaran berhasil!")


def lihat_siswa():
    print("\nDATA SISWA")

    for nisn in SISWA:
        siswa = SISWA[nisn]
        tarif = TARIF_SPP[siswa["kelas"]]
        belum = bulan_belum_lunas(nisn)

        print("\nNISN:", nisn)
        print("Nama:", siswa["nama"])
        print("Kelas:", siswa["kelas"])
        print("Tarif:", rupiah(tarif))
        print("Jumlah tunggakan:", len(belum), "bulan")
        print("Total tunggakan:", rupiah(tarif * len(belum)))


def riwayat_transaksi(nisn):
    print("\nRIWAYAT TRANSAKSI")

    ditemukan = False

    for transaksi in RIWAYAT:
        if nisn == "" or transaksi["nisn"] == nisn:
            ditemukan = True

            print("\nNama:", transaksi["nama"])
            print("NISN:", transaksi["nisn"])
            print("Kelas:", transaksi["kelas"])
            print("Bulan:", ", ".join(transaksi["bulan"]))
            print("Total:", rupiah(transaksi["total"]))
            print("Bayar:", rupiah(transaksi["bayar"]))

    if ditemukan == False:
        print("Belum ada transaksi.")


def laporan_keuangan():
    total = 0

    for transaksi in RIWAYAT:
        total = total + transaksi["total"]

    print("\nLAPORAN KEUANGAN")
    print("Jumlah transaksi:", len(RIWAYAT))
    print("Total pemasukan:", rupiah(total))


def menu_admin(username):
    while True:
        print("\nMENU ADMIN")
        print("1. Lihat data siswa")
        print("2. Cek tagihan siswa")
        print("3. Riwayat transaksi")
        print("4. Laporan keuangan")
        print("0. Logout")

        pilih = input("Pilih: ")

        if pilih == "1":
            lihat_siswa()

        elif pilih == "2":
            nisn = input("Masukkan NISN: ")

            if nisn in SISWA:
                lihat_tagihan(nisn)
            else:
                print("NISN tidak ditemukan.")

        elif pilih == "3":
            riwayat_transaksi("")

        elif pilih == "4":
            laporan_keuangan()

        elif pilih == "0":
            print("Logout admin berhasil.")
            break

        else:
            print("Pilihan tidak valid.")


def menu_siswa(nisn):
    while True:
        print("\nMENU SISWA")
        print("Nama:", SISWA[nisn]["nama"])
        print("Kelas:", SISWA[nisn]["kelas"])
        print("1. Lihat tagihan")
        print("2. Bayar SPP")
        print("3. Riwayat pembayaran")
        print("0. Logout")

        pilih = input("Pilih: ")

        if pilih == "1":
            lihat_tagihan(nisn)

        elif pilih == "2":
            bayar_spp(nisn)

        elif pilih == "3":
            riwayat_transaksi(nisn)

        elif pilih == "0":
            print("Logout siswa berhasil.")
            break

        else:
            print("Pilihan tidak valid.")


def main():
    print("SISTEM PEMBAYARAN SPP")
    print("SEKOLAH MENENGAH PERTAMA")

    while True:
        role, user = login()

        if role == "admin":
            menu_admin(user)

        elif role == "siswa":
            menu_siswa(user)

        else:
            print("Login Batal.")


main()