from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="API KRS")

DATA: list[dict] = [
    {"kode": "IF25-22014", "nama": "Pengembangan Aplikasi Web", "sks": 3},
    {"kode": "IF25-22017", "nama": "Pengembangan Aplikasi Mobile", "sks": 3},
    {"kode": "IF25-21012", "nama": "Basis Data", "sks": 3},
    {"kode": "IF25-21099", "nama": "Kerja Praktik", "sks": 2},
]


class MatkulIn(BaseModel):
    kode: str = Field(pattern=r"^IF\d{2}-\d{5}$")
    nama: str = Field(min_length=3)
    sks: int = Field(ge=1, le=6)


@app.get("/")
def beranda():
    return {"pesan": "API KRS berjalan"}

# TODO 1: GET /matkul dengan query sks (opsional) dan batas (bawaan 5 + A)

A = 5

@app.get("/matkul")
def daftar_matkul(
    sks: int | None = None,
    batas: int = 5 + A
):
    hasil = DATA

    if sks is not None:
        hasil = [m for m in hasil if m["sks"] == sks]

    return hasil[:batas]


# TODO 2: GET /matkul/{kode}, 404 bila tidak ada

@app.get("/matkul/{kode}")
def detail_matkul(kode: str):
    for matkul in DATA:
        if matkul["kode"] == kode:
            return matkul

    raise HTTPException(
        status_code=404,
        detail="Mata kuliah tidak ditemukan"
    )


# TODO 3: model MatkulIn dan POST /matkul (201, 409 bila kode sudah ada)

@app.post("/matkul", status_code=201)
def tambah_matkul(data: MatkulIn):
    for matkul in DATA:
        if matkul["kode"] == data.kode:
            raise HTTPException(
                status_code=409,
                detail="Kode mata kuliah sudah digunakan"
            )

    DATA.append(data.model_dump())

    return data


# TODO 4: PUT /matkul/{kode} dan DELETE /matkul/{kode} (204)
# TODO tingkat 3: CORSMiddleware untuk http://localhost:3000
