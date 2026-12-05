# Manhwaverse 📖
Aplikasi yang kami rancang ini berbasis web (Streamlit) untuk mengelola koleksi, progres baca, dan rekomendasi manhwa bagi para penggemarnya. Selain itu, proyek ini kami rancang untuk memenuhi project akhir mata kuliah kami yaitu Praktikum Algoritma dan Struktur Data.

## Fitur-fitur
1. ### Autentikasi Pengguna
    Memverifikasi pengguna lewat username dan password, serta keluar dari akun dan kembali ke halaman Login 
2. ### Pengelolaan Bookmark 
    Menambahkan manhwa ke daftar bookmark dan menyimpannya ke database Supabase, serta menghapus manhwa dari koleksi lewat tombol Hapus di Beranda 
3. ### Pembaruan Status Baca 
    Mengedit status manhwa yang sudah di-bookmark (selesai dibaca, belum dibaca, sedang dibaca) dan mencatat chapter terakhir dibaca untuk status sedang dibaca
4. ### Penyaringan dan Pengurutan Koleksi 
    Memfilter bookmark berdasarkan status, dan mengurutkannya berdasarkan pilihan A-Z, Z-A, terbaru ditambahkan, atau terlama ditambahkan
5. ### Pencarian Manhwa 
   Mencari manhwa berdasarkan nama atau kategori dari data eksternal untuk ditambahkan ke bookmark, dengan hasil per halaman 
6. ### Pencadangan Data (Export & Import) 
    Mengekspor koleksi bookmark ke format Excel atau JSON, dan mengembalikan koleksi dari file backup JSON
7. ### Statistik Bacaan
    Menampilkan total bookmark, total selesai dibaca, dan kategori favorit, serta grafik jumlah per status dan proporsi genre 
8. ### Manajemen Akun (Buat Akun & Ganti Password) 
   Membuat akun baru dengan konfirmasi password, dan mengganti password dengan memasukkan password lama dan konfirmasi password baru agar tidak salah ketik 
9. ### Rekomendasi AI 
   Memberikan 5 rekomendasi manhwa lain dari AI berdasarkan daftar bookmark 
10. ### Riwayat Edit 
    Mencatat hingga lima perubahan status atau chapter terakhir pada manhwa di Beranda, ditampilkan dari yang terbaru 

## Teknologi yang digunakan 💻
```bash
- Python >= 3.13
- Framework UI: streamlit
- Database: supabase
- API Eksternal: AniList GraphQL API (requests) & Gemini API (google-genai)
- Pengolahan & Visualisasi Data: pandas, matplotlib, xslxwriter
- Package Manager: uv
```

## Struktur Proyek
```text
Project-Akhir/
├── pages/
│   ├── Beranda.py        # Halaman koleksi, filter, sorting, & rekomendasi AI
│   ├── cariManhwa.py     # Halaman pencarian manhwa via AniList API
│   ├── Statistik.py      # Halaman grafik statistik koleksi
│   └── Pengaturan.py     # Halaman ganti password, export/import data, & logout
├── app.py                # Entry point & navigasi utama Streamlit
├── db.py                 # Koneksi Supabase & fungsi autentikasi
├── manhwa.py             # Integrasi AniList GraphQL API
├── rekomendasi.py        # Integrasi Google Gemini untuk rekomendasi manhwa
├── login.py              # Halaman login
├── register.py           # Halaman registrasi akun
├── editStatus.py         # Halaman ubah status & progres chapter manhwa
├── pyproject.toml        # Konfigurasi proyek & daftar dependensi
└── README.md             # Dokumentasi proyek
```

## Cara Menjalankan Proyek
### 1. Clone Repository
```bash
git clone <url-repository-anda>
cd Project-Akhir
```
### 2. Install Dependensi dengan uv
```bash
uv sync
```
### 3. Konfigurasi Secrets
```bash
[supabase]
SUPABASE_URL = "https://your-project.supabase.co"
SUPABASE_KEY = "your-supabase-anon-key"
GEMINI_API_KEY = "your-gemini-api-key"
```
### Jalankan Aplikasi
```bash
[supabase]
SUPABASE_URL = "https://your-project.supabase.co"
SUPABASE_KEY = "your-supabase-anon-key"
GEMINI_API_KEY = "your-gemini-api-key"
```


## Pengembang Website 👥
- Nama / GitHub: Chinor Jodie (cinglungenak030)
- Nama / Github: 71251179-MikaelMarlisvemba
- Nama / Github: angjoshua (angjoshua-sudo)