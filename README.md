# Tugas Pengembangan Aplikasi dan Web

Repository ini berisi kumpulan tugas mata kuliah Pengembangan Aplikasi dan Web dari kelas RA. Setiap folder tugas berisi source code, aset, dan dokumentasi yang berkaitan dengan praktikum.

## Informasi Mahasiswa

- **Nama:** Ridho Maulana Saputra
- **NIM:** 124140090
- **Mata Kuliah:** Pengembangan Aplikasi dan Web
- **Kelas:** RA

## Daftar Tugas

### Tugas 2 — Website ITERA

Folder [`task_2`](./task_2) berisi website HTML sederhana tentang Institut Teknologi Sumatera (ITERA).

Isi folder:
- `index.html` — Halaman utama website.
- `berita.html` — Halaman berita.
- `img/` — Aset gambar dan logo ITERA.
- `docs/` — Dokumentasi PDF.
- `W3C Validator/` — Hasil validasi HTML.

Dokumentasi lengkap tersedia pada [`task_2/README.md`](./task_2/README.md).

### Tugas 3 — Pendaftaran Membership Gym Belwis

Folder [`task_3`](./task_3) berisi website pendaftaran membership Gym Belwis.

Isi folder:
- `index.html` — Formulir pendaftaran membership.
- `detail.html` — Halaman detail pendaftar.
- `style.css` — Stylesheet dan tampilan responsif.
- `docs/` — Screenshot halaman dan laporan PDF.

Dokumentasi lengkap tersedia pada [`task_3/README.md`](./task_3/README.md).

### Hands-on P11 — FastAPI

Folder [`handson_P11`](./handson_P11) berisi implementasi REST API menggunakan FastAPI untuk mengelola data mata kuliah.

Materi yang dikerjakan:

- **TODO 1 — GET:** Mengambil daftar mata kuliah dengan filter SKS dan batas jumlah data.
- **TODO 2 — GET Detail:** Mengambil detail mata kuliah berdasarkan kode dan menangani HTTP 404.
- **TODO 3 — POST:** Menambahkan mata kuliah menggunakan validasi Pydantic, HTTP 201, dan HTTP 409 untuk kode duplikat.
- **TODO 4 — PUT dan DELETE:** Memperbarui dan menghapus data mata kuliah.
- **Tingkat 3 — CORS:** Mengonfigurasi CORSMiddleware untuk mengizinkan akses dari `http://localhost:3000`.

Teknologi yang digunakan:
- Python
- FastAPI
- Pydantic
- Uvicorn
- Swagger UI

Pengujian API dilakukan menggunakan Swagger UI melalui `/docs`, termasuk pengujian validasi data dan status HTTP.

Dokumentasi lengkap, source code, dan bukti pengujian tersedia pada [`handson_P11/README.md`](./handson_P11/README.md).

## Struktur Repository

```text
Tugas_PAW_RA/
│
├── task_2/
│   ├── docs/
│   ├── img/
│   ├── W3C Validator/
│   ├── berita.html
│   ├── index.html
│   └── README.md
│
├── task_3/
│   ├── docs/
│   ├── detail.html
│   ├── index.html
│   ├── style.css
│   └── README.md
│
├── handson_P11/
│   ├── starter/
│   │   ├── main.py
│   │   └── requirements.txt
│   ├── dokumentasi/
│   ├── Lembar Hands-on P11.pdf
│   └── README.md
│
├── .gitignore
└── README.md
```

## Repository GitHub

[https://github.com/udinvoldigoad/Tugas_PAW_RA](https://github.com/udinvoldigoad/Tugas_PAW_RA)