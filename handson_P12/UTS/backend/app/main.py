from typing import Annotated, Literal

from fastapi import Depends, FastAPI, HTTPException, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import AliasPath, BaseModel, ConfigDict, Field
from pydantic.alias_generators import to_camel
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from .database import get_db
from .models import Buku, Kategori

app = FastAPI(title="API Rak Buku Pribadi")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # alamat dev server Vite (website UTS)
    allow_methods=["*"],
    allow_headers=["*"],
)

DB = Annotated[Session, Depends(get_db)]

Status = Literal["Dimiliki", "Sedang dibaca", "Ingin dibeli"]


# Schema
class SkemaDasar(BaseModel):
    # JSON memakai camelCase (tahunTerbit, kategoriId) seperti di website UTS,
    # sedangkan kode Python tetap snake_case (tahun_terbit, kategori_id)
    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True,
        from_attributes=True,
        str_strip_whitespace=True,
    )


class KategoriOut(SkemaDasar):
    id: int
    nama: str


class BukuIn(SkemaDasar):
    judul: str = Field(min_length=3, max_length=200)
    penulis: str | None = Field(default=None, max_length=100)
    tahun_terbit: int | None = Field(default=None, ge=1000, le=2100)
    status: Status = "Dimiliki"
    kategori_id: int


class BukuOut(SkemaDasar):
    id: int
    judul: str
    penulis: str | None
    tahun_terbit: int | None
    status: str
    kategori_id: int
    # Nama kategori diambil dari relasi buku.kategori.nama
    kategori: str = Field(validation_alias=AliasPath("kategori", "nama"))


# Fungsi bantu
def cari_buku(db: Session, buku_id: int) -> Buku:
    buku = db.get(Buku, buku_id)
    if buku is None:
        raise HTTPException(status_code=404, detail="Buku tidak ditemukan")
    return buku


def pastikan_kategori_ada(db: Session, kategori_id: int) -> None:
    if db.get(Kategori, kategori_id) is None:
        raise HTTPException(status_code=422, detail="Kategori tidak ditemukan")


# Endpoint
@app.get("/")
def beranda():
    return {"pesan": "API Rak Buku Pribadi berjalan"}


@app.get("/kategori", response_model=list[KategoriOut])
def daftar_kategori(db: DB):
    return db.scalars(select(Kategori).order_by(Kategori.nama)).all()


@app.get("/buku", response_model=list[BukuOut])
def daftar_buku(db: DB):
    q = select(Buku).options(selectinload(Buku.kategori)).order_by(Buku.id)
    return db.scalars(q).all()


@app.get("/buku/{buku_id}", response_model=BukuOut)
def detail_buku(buku_id: int, db: DB):
    return cari_buku(db, buku_id)


@app.post("/buku", response_model=BukuOut, status_code=201)
def tambah_buku(data: BukuIn, db: DB):
    pastikan_kategori_ada(db, data.kategori_id)
    buku = Buku(**data.model_dump())
    db.add(buku)
    db.commit()
    db.refresh(buku)
    return buku


@app.put("/buku/{buku_id}", response_model=BukuOut)
def ubah_buku(buku_id: int, data: BukuIn, db: DB):
    buku = cari_buku(db, buku_id)
    pastikan_kategori_ada(db, data.kategori_id)
    for kolom, nilai in data.model_dump().items():
        setattr(buku, kolom, nilai)
    db.commit()
    db.refresh(buku)
    return buku


@app.delete("/buku/{buku_id}", status_code=204)
def hapus_buku(buku_id: int, db: DB):
    buku = cari_buku(db, buku_id)
    db.delete(buku)
    db.commit()
    return Response(status_code=204)