# Takallam AI - Chatbot Pembelajaran Maharah Kalam Tingkat Menengah

Proyek ini dibuat sebagai pemenuhan Ujian Akhir Semester (UAS) mata kuliah Pengembangan Chatbot Pembelajaran Bahasa Arab Berbasis AI pada Program Studi Pendidikan Bahasa Arab (PBA).

## 👤 Identitas Mahasiswa
* **Nama:** [M Abdan Masykur]
* **NIM:** [1232030154]
* **Program Studi:** Pendidikan Bahasa Arab (PBA)

---

## 🤖 Deskripsi Proyek & Spesifikasi
**Takallam AI** adalah sebuah chatbot pintar berbasis terminal yang dirancang khusus untuk bertindak sebagai tutor/teman percakapan (*Muhadatsah*) interaktif bagi pembelajar bahasa Arab tingkat Menengah (*Intermediate*). 

* **Maharah yang Dipilih:** Maharah Kalam (Berbicara).
* **Alasan Pemilihan Maharah & Level:** Siswa tingkat menengah sering kali mengalami kendala berupa minimnya partner untuk mempraktikkan percakapan sehari-hari (*bi'ah lughawiyyah*). Takallam AI hadir untuk memberikan ruang aman bagi siswa berlatih tanpa takut salah, lengkap dengan harakat untuk mempermudah membaca dan fitur koreksi otomatis di setiap akhir sesi obrolan.
* **Layanan API:** Google Gemini API (`gemini-2.5-flash`).

---

## 🌟 Fitur Utama Aplikasi
1. **Persona Khusus ("Takallam AI"):** Berperan sebagai guru yang interaktif, komunikatif, menggunakan teks Arab berharakat, serta memberikan *feedback* koreksi berbahasa Indonesia.
2. **Conversation History:** AI mengingat seluruh alur percakapan dari awal hingga akhir sesi.
3. **6 Mode/Topik Pembelajaran:**
🍽️ Di Restoran	Pesan makanan, tanya menu
🛒 Di Pasar	Jual-beli, tawar-menawar
🏫 Di Sekolah	Pelajaran, teman, kegiatan sekolah
🏥 Di Rumah Sakit	Keluhan medis, kosakata kesehatan
✈️ Wisata & Liburan	Destinasi, transportasi
🌿 Menjaga Lingkungan	Isu lingkungan, kepedulian alam
4. **Interactive CLI & Rich UI:** Menggunakan panel, warna dinamis, dan animasi loading state saat AI berpikir.

---

## 🚀 Cara Instalasi dan Menjalankan Proyek

### 1. Kloning Repositori
```bash
git clone [https://github.com/Abdanmsykr/takallam-ai.git](https://github.com/Abdanmsykr/takallam-ai.git)
cd takallam-ai
### 2. Mencoba membuka webnya
di file appweb.py : ketikan di terminalnya perintah "python -m streamlit run appweb.py"
### 3. Membuka Python
di file TakallamAI.py : Ketikan di terminalnya perintah "python TakallamAI.py"
