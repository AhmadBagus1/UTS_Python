def jadwal_hari(hari):
    """
    Menampilkan jadwal kuliah berdasarkan hari yang dimasukkan.
    """
    jadwal = {
        "Senin": ["Algoritma", "Kalkulus"],
        "Selasa": ["Python", "Java"],
        "Rabu": ["Jaringan Komputer", "Sistem Operasi"],
        "Kamis": ["Kecerdasan Buatan", "Statistika"],
        "Jumat": ["Java", "Jaringan Komputer"]
    }


    if hari in jadwal:
        print(f"Jadwal hari {hari}:")
        for matkul in jadwal[hari]:
            print("-", matkul)
    else:
        print("Hari tidak ditemukan dalam jadwal.")


jadwal_hari("Selasa")
jadwal_hari("Kamis")
jadwal_hari("Sabtu")