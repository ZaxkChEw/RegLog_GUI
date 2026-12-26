import customtkinter as ctk #custom
import mysql.connector
from tkinter import messagebox
import hashlib

# konek ke db
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="login_app"
    )

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest() #buat hash password

class App(ctk.CTk):
    def __init__(self): #inisialisasi objek
        super().__init__()
        #untuk icon itu default dari sananya, sesuai sama os yang di pakai. 
        # dari pythonnya sendiri
        self.title("Data Siswa") #judul yang di atas
        self.geometry("750x600") # ukuran panel
        ctk.set_appearance_mode("dark") #mode hitam
        ctk.set_default_color_theme("blue") #temanya warna biru

        self.current_frame = None
        self.show_login() #tampilan halaman login
        self.id_list = []

    def clear_frame(self): #pindah ke halaman berikutnya
        if self.current_frame:
            self.current_frame.destroy()

    def show_login(self): #tampilan login
        self.clear_frame()
        self.current_frame = ctk.CTkFrame(self)
        self.current_frame.pack(pady=40, padx=40, fill="both", expand=True)

        ctk.CTkLabel(self.current_frame, text="Login", font=ctk.CTkFont(size=20, weight="bold")).pack(pady=20)

        self.username_entry = ctk.CTkEntry(self.current_frame, placeholder_text="Username")
        self.username_entry.pack(pady=10)

        self.password_entry = ctk.CTkEntry(self.current_frame, placeholder_text="Password", show="*")
        self.password_entry.pack(pady=10)

        ctk.CTkButton(self.current_frame, text="Login", command=self.login).pack(pady=10)
        ctk.CTkButton(self.current_frame, text="Register", command=self.show_register).pack(pady=5)

    def show_register(self): #tampilan daftar
        self.clear_frame()
        self.current_frame = ctk.CTkFrame(self)
        self.current_frame.pack(pady=40, padx=40, fill="both", expand=True)

        ctk.CTkLabel(self.current_frame, text="Register", font=ctk.CTkFont(size=20, weight="bold")).pack(pady=20)

        self.new_username = ctk.CTkEntry(self.current_frame, placeholder_text="Username")
        self.new_username.pack(pady=10)

        self.new_password = ctk.CTkEntry(self.current_frame, placeholder_text="Password", show="*")
        self.new_password.pack(pady=10)

        ctk.CTkButton(self.current_frame, text="Register", command=self.register).pack(pady=10)
        ctk.CTkButton(self.current_frame, text="Back to Login", command=self.show_login).pack(pady=5)

    def show_dashboard(self, username): #bagian yang kolom
        self.clear_frame()
        self.current_frame = ctk.CTkFrame(self)
        self.current_frame.pack(pady=20, padx=20, fill="both", expand=True)

        ctk.CTkLabel(self.current_frame, text=f"Welcome, {username}!", font=ctk.CTkFont(size=18, weight="bold")).pack(pady=10)

        self.nama_entry = ctk.CTkEntry(self.current_frame, placeholder_text="Nama")
        self.nama_entry.pack(pady=5)

        self.kelas_entry = ctk.CTkEntry(self.current_frame, placeholder_text="Kelas")
        self.kelas_entry.pack(pady=5)

        self.jurusan_entry = ctk.CTkEntry(self.current_frame, placeholder_text="Jurusan")
        self.jurusan_entry.pack(pady=5)

        self.nis_entry = ctk.CTkEntry(self.current_frame, placeholder_text="NIS")
        self.nis_entry.pack(pady=5)

        self.catatan_entry = ctk.CTkEntry(self.current_frame, placeholder_text="Catatan")
        self.catatan_entry.pack(pady=5)

        btn_frame = ctk.CTkFrame(self.current_frame)
        btn_frame.pack(pady=10)

        #tombolnya
        ctk.CTkButton(btn_frame, text="Simpan", command=self.simpan_data).grid(row=0, column=0, padx=5)
        ctk.CTkButton(btn_frame, text="Update", command=self.update_data).grid(row=0, column=1, padx=5)
        ctk.CTkButton(btn_frame, text="Hapus", command=self.hapus_data).grid(row=0, column=2, padx=5)
        ctk.CTkButton(btn_frame, text="Logout", command=self.show_login).grid(row=0, column=3, padx=5)

        self.listbox = ctk.CTkTextbox(self.current_frame, height=200)
        self.listbox.pack(pady=10, fill="both", expand=True)
        self.listbox.bind("<ButtonRelease-1>", self.klik_listbox)

        self.selected_id = None
        self.tampil_data()

    def tampil_data(self): #namoilih data dari db
        self.listbox.delete("0.0", "end")
        self.id_list = [] #buat reset id di list
        db = connect_db()
        cursor = db.cursor()
        cursor.execute("SELECT * FROM siswa") #ambil dari tabel
        data = cursor.fetchall()
        for idx, row in enumerate(data, start=1): #biar no urut dari no1 lagi
            line = f"{idx}. {row[1]} | {row[2]} | {row[3]} | {row[4]} | {row[5]}\n"
            self.listbox.insert("end", line)
            self.id_list.append(row[0])
        cursor.close()
        db.close()

    def klik_listbox(self, event): #list box
        try:
            pilih = self.listbox.get("insert linestart", "insert lineend").strip()
            if not pilih:
                return
            
            index_str = pilih.split(".", 1)[0].strip() #nomor urut
            index = int(index_str) - 1 #list index dari 0
            
            if index < 0 or index >= len(self.id_list):
                raise IndexError("Index di luar batas")
                
            self.selected_id = self.id_list[index]
            
            
            #ambil data setelah angka dan titik
            data_text = pilih.split(".", 1)[1].strip()
            data = data_text.split(" | ")
            
            self.nama_entry.delete(0, "end")
            self.nama_entry.insert(0, data[0])

            self.kelas_entry.delete(0, "end")
            self.kelas_entry.insert(0, data[1])

            self.jurusan_entry.delete(0, "end")
            self.jurusan_entry.insert(0, data[2])

            self.nis_entry.delete(0, "end")
            self.nis_entry.insert(0, data[3])

            self.catatan_entry.delete(0, "end")
            self.catatan_entry.insert(0, data[4])
            
        except Exception as e:
            print("Gagal memilih data:", e)

    def simpan_data(self): #buat simpen data
        nama = self.nama_entry.get()
        kelas = self.kelas_entry.get()
        jurusan = self.jurusan_entry.get()
        nis = self.nis_entry.get()
        catatan = self.catatan_entry.get()

        if not (nama and kelas and jurusan and nis and catatan):
            messagebox.showerror("Error", "Semua field harus diisi!")
            return

        db = connect_db()
        cursor = db.cursor()
        cursor.execute("INSERT INTO siswa (nama, kelas, jurusan, nis, catatan) VALUES (%s, %s, %s, %s, %s)",
                    (nama, kelas, jurusan, nis, catatan))
        db.commit()
        db.close()
        self.tampil_data()
        messagebox.showinfo("Sukses", "Data berhasil disimpan!")

    def update_data(self): #update data
        selected_index = self.listbox.curselection()
        if not self.selected_id:
            messagebox.showerror("Error", "Pilih data yang ingin diupdate!")
            return
        
        index =selection_index[0]
        try:
            selected_id = self.id_list[index]
        except IndexError:
            messagebox.showerror("Error," "data yang dipilih tidak valid")

        nama = self.nama_entry.get()
        kelas = self.kelas_entry.get()
        jurusan = self.jurusan_entry.get()
        nis = self.nis_entry.get()
        catatan = self.catatan_entry.get()

        db = connect_db()
        cursor = db.cursor()
        cursor.execute("UPDATE siswa SET nama=%s, kelas=%s, jurusan=%s, nis=%s, catatan=%s WHERE id=%s",
                    (nama, kelas, jurusan, nis, catatan, selected_id))
        db.commit()
        db.close()
        self.tampil_data()
        messagebox.showinfo("Sukses", "Data berhasil diupdate!")

    def hapus_data(self): #hapuss data
        if not self.selected_id:
            messagebox.showerror("Error", "Pilih data yang ingin dihapus!")
            return

        db = connect_db()
        cursor = db.cursor()
        cursor.execute("DELETE FROM siswa WHERE id=%s", (self.selected_id,))
        db.commit()
        db.close()
        self.tampil_data()
        messagebox.showinfo("Sukses", "Data berhasil dihapus!")

    def register(self): #aksi daftar
        username = self.new_username.get()
        password = self.new_password.get()

        if not username or not password:
            messagebox.showerror("Error", "Isi semua field!")
            return

        hashed = hash_password(password)
        db = connect_db()
        cursor = db.cursor()

        try:
            cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, hashed))
            db.commit()
            messagebox.showinfo("Sukses", "Registrasi berhasil!")
            self.show_login()
        except mysql.connector.IntegrityError:
            messagebox.showerror("Error", "Username sudah digunakan.")
        finally:
            cursor.close()
            db.close()

    def login(self): #aksi login
        username = self.username_entry.get()
        password = self.password_entry.get()

        if not username or not password:
            messagebox.showerror("Error", "Isi semua field!")
            return

        hashed = hash_password(password)
        db = connect_db()
        cursor = db.cursor()

        cursor.execute("SELECT * FROM users WHERE username=%s AND password=%s", (username, hashed))
        result = cursor.fetchone()

        if result:
            self.show_dashboard(username)
        else:
            messagebox.showerror("Error", "Login gagal! Username/password salah.")
        cursor.close()
        db.close()

if __name__ == "__main__":
    app = App()
    app.mainloop()
