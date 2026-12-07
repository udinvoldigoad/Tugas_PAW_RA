from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine
from app.models import Matkul

# KODE_BARU = "IF25-21030"
# NAMA_BARU = "Inteligensi Buatan" # ini kalau tidak saya hapus kode tambahnya tidak jalan

KODE_BARU = "IF25-21031"
NAMA_BARU = "Komputasi Awan"

with Session(engine) as db:
    # Nomor 3: tambah satu mata kuliah (hanya kalau belum ada)
    lama = db.scalar(select(Matkul).where(Matkul.kode == KODE_BARU))
    if lama is None:
        baru = Matkul(kode=KODE_BARU, nama=NAMA_BARU, sks=3)
        db.add(baru)
        # db.commit() # nomor 4: hapus db.commit()
        db.refresh(baru)
        print(f"Ditambahkan ke database: {baru.kode} {baru.nama} (id {baru.id})")
    else:
        print(f"Sudah ada di database: {lama.kode} {lama.nama} (id {lama.id})")
    print()

    # Nomor 2: mata kuliah ber-SKS 3 urut nama
    q = select(Matkul).where(Matkul.sks == 3).order_by(Matkul.nama)

    print("SQL yang dibuat SQLAlchemy:")
    print(q)
    print()

    print("Mata kuliah ber-SKS 3 (urut nama):")
    for m in db.scalars(q):
        print(f"- {m.kode}  {m.nama}")