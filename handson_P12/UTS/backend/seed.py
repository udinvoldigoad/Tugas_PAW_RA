"""Isi awal basis data dari koleksi.json milik website UTS (aman dijalankan berulang)."""
import json
from pathlib import Path

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine
from app.models import Buku, Kategori

BERKAS = Path(__file__).resolve().parent.parent / "app" / "public" / "data" / "koleksi.json"
data = json.loads(BERKAS.read_text(encoding="utf-8"))

with Session(engine) as db:
    # 1. Kategori: ambil nama unik dari data lama, simpan sekali saja
    kategori = {k.nama: k for k in db.scalars(select(Kategori))}
    for nama in sorted({item["kategori"] for item in data}):
        if nama not in kategori:
            kategori[nama] = Kategori(nama=nama)
            db.add(kategori[nama])

    # 2. Buku: lewati yang judulnya sudah ada
    judul_ada = set(db.scalars(select(Buku.judul)))
    jumlah_baru = 0
    for item in data:
        if item["judul"] in judul_ada:
            continue
        db.add(
            Buku(
                judul=item["judul"],
                penulis=item["penulis"],
                tahun_terbit=item["tahunTerbit"],
                status=item["status"],
                kategori=kategori[item["kategori"]],
            )
        )
        jumlah_baru += 1

    db.commit()
    print(f"Kategori: {len(kategori)} | Buku baru: {jumlah_baru}")