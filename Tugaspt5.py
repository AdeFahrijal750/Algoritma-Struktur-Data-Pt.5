while True:
    print("\npilih")
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("0. Exit")

    pilihan = int(input("Masukkan pilihan: "))

    if pilihan == 0:
        print("Program selesai.")
        break
    baris = int(input("Input jumlah baris: "))
    kolom = int(input("Input jumlah kolom: "))

    print("\nMatriks A")
    A = []
    for i in range(baris):
        row = []
        for j in range(kolom):
            nilai = int(input(f"A[{i}][{j}] = "))
            row.append(nilai)
        A.append(row)

    print("\nMatriks B")
    B = []
    for i in range(baris):
        row = []
        for j in range(kolom):
            nilai = int(input(f"B[{i}][{j}] = "))
            row.append(nilai)
        B.append(row)

    hasil = []

    if pilihan == 1:  # penjumlahan
        for i in range(baris):
            row = []
            for j in range(kolom):
                row.append(A[i][j] + B[i][j])
            hasil.append(row)

    elif pilihan == 2:  # pengurangan
        for i in range(baris):
            row = []
            for j in range(kolom):
                row.append(A[i][j] - B[i][j])
            hasil.append(row)

    elif pilihan == 3:  # perkalian
        hasil = []
        for i in range(baris):
            row = []
            for j in range(kolom):
                total = 0
                for k in range(kolom):
                    total += A[i][k] * B[k][j]
                row.append(total)
            hasil.append(row)

    else:
        print("Pilihan tidak tersedia!")
        continue

    print("\nHasil:")
    for i in range(len(hasil)):
        for j in range(len(hasil[i])):
            print(hasil[i][j], end=" ")
        print()