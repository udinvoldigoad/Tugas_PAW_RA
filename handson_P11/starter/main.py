from fastapi import FastAPI, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="API KRS")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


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

class MatkulOut(BaseModel):
    kode: str = Field(pattern=r"^IF\d{2}-\d{5}$")
    nama: str = Field(min_length=3)
    sks: int = Field(ge=1, le=6)


@app.get("/")
def beranda():
    return {"pesan": "API KRS berjalan"}

@app.get("/halo/{nama}")
def halo(nama: str):
    return {"pesan": f"Halo, {nama}! apa kabar cuy."}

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

@app.put("/matkul/{kode}")
def ubah_matkul(kode: str, data: MatkulIn):
    for i, matkul in enumerate(DATA):
        if matkul["kode"] == kode:
            DATA[i] = {
                "kode": kode,
                "nama": data.nama,
                "sks": data.sks
            }
            return DATA[i]

    raise HTTPException(
        status_code=404,
        detail="Mata kuliah tidak ditemukan"
    )


@app.delete("/matkul/{kode}", status_code=204)
def hapus_matkul(kode: str):
    for i, matkul in enumerate(DATA):
        if matkul["kode"] == kode:
            DATA.pop(i)
            return Response(status_code=204)

    raise HTTPException(
        status_code=404,
        detail="Mata kuliah tidak ditemukan"
    )


# TODO tingkat 3: CORSMiddleware untuk http://localhost:3000
