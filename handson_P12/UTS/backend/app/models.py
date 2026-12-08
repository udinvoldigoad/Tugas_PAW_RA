from sqlalchemy import CheckConstraint, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .database import Base

STATUS_BUKU = ("Dimiliki", "Sedang dibaca", "Ingin dibeli")


class Kategori(Base):
    __tablename__ = "kategori"

    id: Mapped[int] = mapped_column(primary_key=True)
    nama: Mapped[str] = mapped_column(String(50), unique=True)

    buku: Mapped[list["Buku"]] = relationship(back_populates="kategori")


class Buku(Base):
    __tablename__ = "buku"
    __table_args__ = (
        CheckConstraint("char_length(trim(judul)) >= 3", name="buku_judul_min_3"),
        CheckConstraint("tahun_terbit BETWEEN 1000 AND 2100", name="buku_tahun_terbit_wajar"),
        CheckConstraint(
            "status IN ('Dimiliki', 'Sedang dibaca', 'Ingin dibeli')", name="buku_status_valid"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    judul: Mapped[str] = mapped_column(String(200))
    penulis: Mapped[str | None] = mapped_column(String(100))
    tahun_terbit: Mapped[int | None]
    status: Mapped[str] = mapped_column(String(20), server_default="Dimiliki")
    kategori_id: Mapped[int] = mapped_column(
        ForeignKey("kategori.id", ondelete="RESTRICT"), index=True
    )

    kategori: Mapped[Kategori] = relationship(back_populates="buku")