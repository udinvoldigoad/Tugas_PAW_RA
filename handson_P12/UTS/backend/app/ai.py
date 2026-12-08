import os
from collections import defaultdict
from time import monotonic

import httpx
from dotenv import load_dotenv
from fastapi import HTTPException, Request

load_dotenv()
LLM_MODE = os.environ.get("LLM_MODE", "tiruan")
LLM_BASE_URL = os.environ.get("LLM_BASE_URL", "").rstrip("/")
LLM_MODEL = os.environ.get("LLM_MODEL", "")
LLM_API_KEY = os.environ.get("LLM_API_KEY", "")


async def tanya_llm(sistem: str, isi: str) -> str:
    """Kirim prompt ke penyedia LLM berformat OpenAI. Galat penyedia diubah jadi 502/503."""
    try:
        async with httpx.AsyncClient(timeout=60) as klien:
            r = await klien.post(
                f"{LLM_BASE_URL}/chat/completions",
                headers={"Authorization": f"Bearer {LLM_API_KEY}"},
                json={
                    "model": LLM_MODEL,
                    "messages": [
                        {"role": "system", "content": sistem},
                        {"role": "user", "content": isi},
                    ],
                    "temperature": 0.2,
                },
            )
            r.raise_for_status()
            return r.json()["choices"][0]["message"]["content"]
    except httpx.HTTPStatusError as e:
        if e.response.status_code in (429, 503):
            raise HTTPException(503, "Layanan AI sedang sibuk, coba lagi sebentar lagi.")
        raise HTTPException(502, "Layanan AI gagal merespons.")
    except (httpx.HTTPError, KeyError, IndexError, TypeError, ValueError):
        raise HTTPException(502, "Layanan AI gagal merespons.")


def buang_pagar_kode(teks: str) -> str:
    # beberapa model membungkus JSON dengan ```json ... ```, buang pembungkusnya saja
    teks = teks.strip()
    if teks.startswith("```"):
        teks = teks.split("\n", 1)[-1].rsplit("```", 1)[0]
    return teks.strip()


# Pembatas sederhana: 5 permintaan per menit per IP
BATAS, JENDELA = 5, 60
_riwayat: dict[str, list[float]] = defaultdict(list)


def batasi_permintaan(request: Request) -> None:
    ip = request.client.host if request.client else "?"
    sekarang = monotonic()
    _riwayat[ip] = [t for t in _riwayat[ip] if sekarang - t < JENDELA]
    if len(_riwayat[ip]) >= BATAS:
        raise HTTPException(429, "Terlalu banyak permintaan, tunggu sebentar lalu coba lagi.")
    _riwayat[ip].append(sekarang)
