import { useEffect, useRef, useState } from 'react'
import { saranKategori } from '../api.js'

const BATAS_YAKIN = 0.6

export default function SaranKategori({ judul, penulis, onPakai }) {
  const [memuat, setMemuat] = useState(false)
  const [saran, setSaran] = useState(null)
  const [galat, setGalat] = useState('')
  const [status, setStatus] = useState('')
  const pengendali = useRef(null)

  // batalkan permintaan bila halaman ditinggalkan saat masih memuat
  useEffect(() => () => pengendali.current?.abort(), [])

  const minta = async () => {
    setMemuat(true)
    setGalat('')
    setSaran(null)
    setStatus('AI sedang menebak kategori, biasanya 5 sampai 15 detik...')
    pengendali.current = new AbortController()
    try {
      const hasil = await saranKategori(
        { judul: judul.trim(), penulis: penulis.trim() || null },
        pengendali.current.signal,
      )
      setSaran(hasil)
      setStatus('')
      // hanya diisi otomatis bila AI cukup yakin, selebihnya pengguna yang memilih
      if (hasil.keyakinan >= BATAS_YAKIN) onPakai(hasil.kategoriId)
    } catch (err) {
      if (err.name === 'AbortError') {
        setStatus('Dibatalkan.')
      } else {
        setStatus('')
        setGalat(err instanceof TypeError ? 'Tidak bisa terhubung ke server, coba lagi.' : err.message)
      }
    } finally {
      setMemuat(false)
      pengendali.current = null
    }
  }

  const persen = saran ? Math.round(saran.keyakinan * 100) : 0
  const yakin = saran && saran.keyakinan >= BATAS_YAKIN

  return (
    <div className="saran-ai">
      <button type="button" onClick={minta} disabled={memuat || judul.trim().length < 3}>
        {memuat ? 'Menebak...' : 'Sarankan kategori (AI)'}
      </button>{' '}
      {memuat && (
        <button type="button" onClick={() => pengendali.current?.abort()}>
          Batal
        </button>
      )}

      <p aria-live="polite">{status}</p>
      {galat && <p role="alert">{galat}</p>}

      {saran && (
        <div>
          <p>
            <strong>Dibuat AI, periksa sebelum dipakai</strong>
          </p>
          {yakin ? (
            <p>
              Kategori diisi <strong>{saran.kategori}</strong> (yakin {persen}%). Masih bisa kamu ganti di pilihan
              kategori di atas.
            </p>
          ) : (
            <p>
              Mungkin <strong>{saran.kategori}</strong> (yakin {persen}%), silakan periksa.{' '}
              <button type="button" onClick={() => onPakai(saran.kategoriId)}>
                Pakai saran
              </button>
            </p>
          )}
          <p>Alasan AI: {saran.alasan}</p>
        </div>
      )}
    </div>
  )
}
