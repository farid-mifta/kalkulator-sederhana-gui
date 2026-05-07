import tkinter as tk 

def hitung ():
    try : 
        angka1 = float(entry1.get())  
        angka2 = float(entry2.get()) 
        operasi = operasi_var.get() 

        if operasi == "+":
            hasil = angka1 + angka2
        elif operasi ==  "-":
            hasil = angka1 - angka2
        elif operasi == "x":
            hasil = angka1 * angka2
        elif operasi == "/":
            if angka2 != 0: 
                hasil = angka1 / angka2
            else : 
                hasil = "Error: Bagi Tidak Boleh Nol"
        else:
            hasil = "operasi tidak dikenal" 

        label_hasil.config(text=f"Hasil: {hasil}")  
    except ValueError: 
        label_hasil.config(text="Farid Note : Inputan Harus Angka Bro") 

# membuat window utama
window = tk.Tk()
window.title("Kalkulator Sederhana")
window.geometry("450x500")
window.configure(bg="cyan") 

judul = tk.Label(window,
                 text="Kalkulator Sederhana Farid",
                 font=("Arial", 20, "bold"),
                 bg="cyan")
judul.pack(pady=20)

# label dan entry untuk input angka pertama
label1 = tk.Label(window,
                  text="Angka Pertama:",
                  font=("Arial", 18, "bold"))
label1.pack(pady=5) 
entry1 = tk.Entry(window,
                  text="Angka Pertama:",
                  font=("Arial", 18, "bold"))
entry1.pack(pady=5)

# label dan entry untuk angka kedua
label2 = tk.Label(window,
                  text="Angka Kedua:",
                  font=("Arial", 18, "bold"))
label2.pack(pady=5)
entry2 = tk.Entry(window,
                  text="Angka Kedua:",
                  font=("Arial", 18, "bold"))
entry2.pack(pady=5)

# pilihan Operasi
operasi_var = tk.StringVar(value="+") 
label3 = tk.Label(window,  text="Pilih Opersi:")  
label3.pack(pady=5)

operasi_menu = tk.OptionMenu(window, operasi_var, "+", "-", "x", "/")
operasi_menu.pack(pady=5)
operasi_menu.configure(bg="orange", font =("Arial", 16, "bold"))
menu = operasi_menu["menu"]
menu.configure(font=("Arial", "16"))


# Tombol hitung
tombol = tk.Button(window, 
                   text="Hitung",
                   command=hitung,
                   font=("Arial", "16"))
tombol.pack(pady=10)
tombol.configure(bg="orange")

# label hasil
label_hasil = tk.Label(window, text="Hasil", font=("Arial", 18, "bold"))
label_hasil.pack(pady=10)
label_hasil.configure(bg="yellow")

#jalankan apliksi
window.mainloop()