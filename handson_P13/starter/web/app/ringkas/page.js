"use client";
import { useRef, useState } from "react";

const API = process.env.NEXT_PUBLIC_API_URL ?? "http://127.0.0.1:8000";

// ubah objek Ringkasan jadi teks yang bisa diedit
function jadiTeks(r) {
  return r.poin.map((p) => `- ${p}`).join("\n") + `\n\nKategori: ${r.kategori}`;
}

// ambil pesan galat dari server (detail 422 berupa array, 502/503 berupa string)
async function pesanGalat(res) {
  try {
    const data = await res.json();
    if (typeof data.detail === "string") return data.detail;
    if (Array.isArray(data.detail)) return "Teks harus 50 sampai 4500 karakter.";
  } catch {}
  return `Terjadi galat (kode ${res.status}).`;
}

export default function Ringkas() {
  const [teks, setTeks] = useState("");
  const [hasil, setHasil] = useState("");
  const [memuat, setMemuat] = useState(false);
  const [galat, setGalat] = useState("");
  const [status, setStatus] = useState("");
  const pengendali = useRef(null);

  async function ringkas() {
    setMemuat(true);
    setGalat("");
    setHasil("");
    setStatus("Sedang meringkas, biasanya 5 sampai 15 detik...");
    pengendali.current = new AbortController();
    try {
      const res = await fetch(`${API}/ringkas`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ teks }),
        signal: pengendali.current.signal,
      });
      if (!res.ok) {
        setGalat(await pesanGalat(res));
        setStatus("");
        return;
      }
      setHasil(jadiTeks(await res.json()));
      setStatus("");
    } catch (e) {
      if (e.name === "AbortError") {
        setStatus("Dibatalkan.");
      } else {
        setGalat("Tidak bisa terhubung ke server. Pastikan API berjalan, lalu coba lagi.");
        setStatus("");
      }
    } finally {
      setMemuat(false);
      pengendali.current = null;
    }
  }

  function batal() {
    pengendali.current?.abort();
  }

  return (
    <main>
      <h1>Ringkas pengumuman</h1>

      <label htmlFor="teks">Teks pengumuman (50 sampai 4500 karakter)</label>
      <textarea
        id="teks"
        rows={8}
        style={{ width: "100%" }}
        value={teks}
        onChange={(e) => setTeks(e.target.value)}
      />
      <p>{teks.length} karakter</p>

      <button onClick={ringkas} disabled={memuat || teks.trim().length < 50}>
        {memuat ? "Meringkas..." : "Ringkas"}
      </button>{" "}
      {memuat && <button onClick={batal}>Batal</button>}

      <p aria-live="polite">{status}</p>

      {galat && (
        <p role="alert" style={{ color: "crimson" }}>
          {galat}
        </p>
      )}

      {hasil && (
        <section>
          <p>
            <strong>Dibuat AI, periksa sebelum dipakai</strong>
          </p>
          <textarea
            aria-label="Hasil ringkasan (bisa diedit)"
            rows={6}
            style={{ width: "100%" }}
            value={hasil}
            onChange={(e) => setHasil(e.target.value)}
          />
        </section>
      )}
    </main>
  );
}
