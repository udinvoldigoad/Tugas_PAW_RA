# Praktikum 11 — FastAPI

## Identitas

- Nama: Ridho Maulana Saputra
- Kelas: RA
- NIM: 124140090

## Deskripsi

Praktikum ini membahas implementasi REST API menggunakan FastAPI untuk mengelola data mata kuliah. API menyediakan fitur pengambilan, penambahan, perubahan, dan penghapusan data mata kuliah.

## Teknologi

- Python
- FastAPI
- Pydantic
- Uvicorn
- Swagger UI

## Struktur Project

```text
handson_P11/
├── starter/
│   ├── main.py
│   └── requirements.txt
├── README.md
└── Lembar Hands-on P11.pdf
```

## Instalasi

Pastikan terminal berada di root repository `Tugas_PAW_RA`, kemudian masuk ke folder praktikum:

```powershell
cd handson_P11
```

1. Buat virtual environment:

```powershell
python -m venv .venv
```

2. Aktifkan virtual environment di Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

3. Install dependency:

```powershell
python -m pip install -r starter/requirements.txt
```

## Menjalankan Aplikasi

Jalankan perintah berikut dari folder `handson_P11`:

```powershell
fastapi dev starter/main.py
```

Akses aplikasi:

- API: http://127.0.0.1:8000
- Dokumentasi Swagger: http://127.0.0.1:8000/docs

## Implementasi

### TODO 1 — GET Daftar Mata Kuliah

Mengambil daftar mata kuliah dengan filter SKS dan batas jumlah data.

Endpoint:
- `GET /matkul`

### TODO 2 — GET Detail Mata Kuliah

Mengambil detail mata kuliah berdasarkan kode. Menghasilkan HTTP 404 apabila data tidak ditemukan.

Endpoint:
- `GET /matkul/{kode}`

### TODO 3 — POST Mata Kuliah

Menambahkan mata kuliah baru menggunakan validasi Pydantic. Menggunakan HTTP 201 untuk berhasil dan HTTP 409 untuk kode duplikat.

Endpoint:
- `POST /matkul`

### TODO 4 — PUT dan DELETE

Memperbarui dan menghapus data mata kuliah berdasarkan kode.

Endpoint:
- `PUT /matkul/{kode}`
- `DELETE /matkul/{kode}`

### Tingkat 3 — CORS

Mengonfigurasi CORSMiddleware untuk mengizinkan akses dari origin `http://localhost:3000`.

## Pengujian

Pengujian dilakukan menggunakan Swagger UI melalui `/docs` dan terminal PowerShell.

Skenario pengujian meliputi:

| Pengujian | Hasil yang diharapkan |
|---|---|
| GET daftar mata kuliah | 200 OK |
| GET detail mata kuliah | 200 OK |
| GET kode tidak ditemukan | 404 Not Found |
| POST mata kuliah | 201 Created |
| POST kode duplikat | 409 Conflict |
| POST data tidak valid | 422 Unprocessable Entity |
| PUT mata kuliah | 200 OK |
| DELETE mata kuliah | 204 No Content |
| GET data setelah dihapus | 404 Not Found |
| Pengujian CORS | Origin yang diizinkan mendapatkan header CORS |

