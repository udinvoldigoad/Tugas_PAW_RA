import { useState } from 'react'
import useKoleksi from '../hooks/useKoleksi.js'
import SaranKategori from './SaranKategori.jsx'
import '../pages/Tambah.css'

const STATUS = ['Dimiliki', 'Sedang dibaca', 'Ingin dibeli']

export default function FormBuku({ judulHalaman, awal, labelTombol, onSimpan }) {
  const { items, kategori } = useKoleksi()
  const [form, setForm] = useState(awal)
  const [galat, setGalat] = useState('')
  const [menyimpan, setMenyimpan] = useState(false)

  const ubah = (e) => setForm({ ...form, [e.target.name]: e.target.value })

  const simpan = async (e) => {
    e.preventDefault()
    if (form.judul.trim().length < 3) {
      setGalat('Judul wajib diisi, minimal 3 karakter.')
      return
    }
    if (!form.kategoriId) {
      setGalat('Pilih kategori terlebih dahulu.')
      return
    }

    // Ubah isi form (semuanya teks) menjadi bentuk yang diminta API
    const data = {
      judul: form.judul.trim(),
      penulis: form.penulis.trim() || null,
      tahunTerbit: form.tahunTerbit === '' ? null : Number(form.tahunTerbit),
      status: form.status,
      kategoriId: Number(form.kategoriId),
    }

    setGalat('')
    setMenyimpan(true)
    try {
      await onSimpan(data)
    } catch (err) {
      setGalat(err.message)
      setMenyimpan(false)
    }
  }

  return (
    <form id="form-tambah" className="formulir" onSubmit={simpan} noValidate>
      <h1>{judulHalaman}</h1>

      <label htmlFor="judul">Judul</label>
      <input id="judul" name="judul" value={form.judul} onChange={ubah} />
      {galat && <p role="alert">{galat}</p>}

      <label htmlFor="kategoriId">Kategori</label>
      <select id="kategoriId" name="kategoriId" value={form.kategoriId} onChange={ubah}>
        <option value="">-- Pilih kategori --</option>
        {kategori.map((k) => (
          <option key={k.id} value={k.id}>
            {k.nama}
          </option>
        ))}
      </select>
      <SaranKategori
        judul={form.judul}
        penulis={form.penulis ?? ''}
        onPakai={(id) => setForm((f) => ({ ...f, kategoriId: String(id) }))}
      />

      <label htmlFor="penulis">Penulis</label>
      <input id="penulis" name="penulis" value={form.penulis} onChange={ubah} />

      <label htmlFor="tahunTerbit">Tahun Terbit</label>
      <input id="tahunTerbit" name="tahunTerbit" type="number" value={form.tahunTerbit} onChange={ubah} />

      <label htmlFor="status">Status</label>
      <select id="status" name="status" value={form.status} onChange={ubah}>
        {STATUS.map((s) => (
          <option key={s}>{s}</option>
        ))}
      </select>

      <button type="submit" disabled={menyimpan}>
        {menyimpan ? 'Menyimpan...' : labelTombol}
      </button>

      <p>
        <strong>Isi state form saat ini</strong>
        {'\n'}
        {JSON.stringify(form, null, 2)}
        {'\n\n'}
        <strong>Buku di database ({items.length})</strong>
      </p>
    </form>
  )
}