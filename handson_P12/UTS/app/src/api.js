// Semua komunikasi website dengan API FastAPI ada di berkas ini.
const API_URL = import.meta.env.VITE_API_URL ?? 'http://127.0.0.1:8000'

async function panggil(jalur, opsi = {}) {
  const res = await fetch(`${API_URL}${jalur}`, {
    headers: { 'Content-Type': 'application/json' },
    ...opsi,
  })

  if (!res.ok) {
    let pesan = `Permintaan gagal (status ${res.status})`
    try {
      const { detail } = await res.json()
      // detail bisa berupa teks (404/422 buatan sendiri) atau daftar galat validasi Pydantic
      if (typeof detail === 'string') pesan = detail
      else if (Array.isArray(detail)) pesan = detail.map((d) => `${d.loc.at(-1)}: ${d.msg}`).join(', ')
    } catch {
      // badan respons bukan JSON, pakai pesan bawaan
    }
    throw new Error(pesan)
  }

  return res.status === 204 ? null : res.json()
}

export const ambilBuku = () => panggil('/buku')
export const ambilKategori = () => panggil('/kategori')
export const tambahBuku = (data) => panggil('/buku', { method: 'POST', body: JSON.stringify(data) })
export const ubahBuku = (id, data) => panggil(`/buku/${id}`, { method: 'PUT', body: JSON.stringify(data) })
export const hapusBuku = (id) => panggil(`/buku/${id}`, { method: 'DELETE' })
// signal dari AbortController supaya permintaan AI bisa dibatalkan
export const saranKategori = (data, signal) =>
  panggil('/buku/saran-kategori', { method: 'POST', body: JSON.stringify(data), signal })