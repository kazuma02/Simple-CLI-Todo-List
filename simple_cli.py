tasks = []

while True:
    print("\n=== TODO LIST ===")
    print("1. Lihat Task")
    print("2. Tambah Task")
    print("3. Hapus Task")
    print("4. Keluar")

    pilihan = input("Pilih Menu: ")

    if pilihan == "1":
        if len(tasks) == 0:
            print("Belum ada task.")
        else:
            for i, task in enumerate(tasks):
                print(f"{i+1}. {tasks}")

    elif pilihan == "2":
        task = input("Masukkan task: ")
        tasks.append(task)
        print("Task ditambahkan.")

    elif pilihan == "3":
        if len(tasks) == 0:
            print("Tidak ada task untuk dihapus.")
        else:
            for i, task in enumerate(tasks):
                print(f"{i+1}. {task}")
        try:    
            index = int(input("Pilih nomor task: ")) - 1
            if 0 <= index < len(tasks):
                tasks.pop(index)
                print("Task dihapus.")
            else:
                print("Nomor tidak valid.")
        except:
            print("Input harus angka")

    elif pilihan == "4":
        print("Keluar dari program.")
        break

    else:
        print("Pilihan tidak valid")
