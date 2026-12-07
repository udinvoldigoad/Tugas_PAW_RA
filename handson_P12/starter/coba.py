from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine
from app.models import Matkul

with Session(engine) as db:
    q = select(Matkul).where(Matkul.sks == 3).order_by(Matkul.nama)

    print("SQL yang dibuat SQLAlchemy:")
    print(q)
    print()

    print("Mata kuliah ber-SKS 3 (urut nama):")
    for m in db.scalars(q):
        print(f"- {m.kode}  {m.nama}")