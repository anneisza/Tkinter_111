#Buatlah GUI dengan Tkinter yang berisi:
    #1 label judul Aplikasi prediksi Prodi Pilihan
    #10 input nilai mata pelajaran
    #1 button bertuliskan Hasil Prediksi
    #1 label luaran hasil produksi
#Atur posisi GUI sebaik mungkin
#Fungsi Hasil Prediksi menuliskan prodi Teknologi Informasi apapun input yang diberikan ().

import tkinter
import tkinter.messagebox
top = tkinter.Tk() 

# Membuat window utama
top.title("Aplikasi Prediksi Prodi Pilihan")
top.geometry("420x520")
top.resizable(True, True)
top.configure(bg= "#F9F5F0")

for i in range(10):
    i = 1 + 1
    L1 = tkinter.Label(top, text= f"Nilai Mata Pelajaran {i}: ")
    L1.grid(row=i, column=0, sticky="w", pady=5,padx=10)
    E1 = tkinter.Entry(top, bd=5)
    E1.grid(row=1, column=0, pady=10)

def hasil_prediksi(): 
    tkinter.messagebox.showinfo("Hasil Prediksi","Prediksi Prodi: Teknologi Informasi")
B = tkinter.Button(top, text ="Hasil Prediksi", command = hasil_prediksi)
B.pack()
top.mainloop()
