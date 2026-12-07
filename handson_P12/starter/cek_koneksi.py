from sqlalchemy import func, select, text
from sqlalchemy.orm import Session

from app.database import engine
from app.models import Matkul

with Session(engine) as db:
    print("Terhubung sebagai :", db.scalar(text("SELECT current_user")))
    print("Basis data        :", engine.url.database)
    print("Jumlah matkul     :", db.scalar(select(func.count()).select_from(Matkul)))