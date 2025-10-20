s1 = int(input("Masukkan setoran minggu ke-1: "))
s2 = int(input("Masukkan setoran minggu ke-2: "))
s3 = int(input("Masukkan setoran minggu ke-3: "))

if s1 <= 0 or s2 <= 0 or s3 <= 0:
    print("Input tidak valid")
else:
    total = s1 + s2 + s3
    print("Total setoran:", total)

    if total < 300000:
        print("Kategori: rendah")
    elif total < 600000:
        print("Kategori: sedang")
    else:
        print("Kategori: tinggi")
