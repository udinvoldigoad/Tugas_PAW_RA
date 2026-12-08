import { useEffect, useState } from 'react'
import { KoleksiContext } from './koleksiContext.js'
import * as api from '../api.js'

export function KoleksiProvider({ children }) {
  const [items, setItems] = useState([])
  const [kategori, setKategori] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  // Ambil buku dan kategori dari API sekali saat website dibuka
  useEffect(() => {
    async function muat() {
      try {
        const [daftarBuku, daftarKategori] = await Promise.all([api.ambilBuku(), api.ambilKategori()])
        setItems(daftarBuku)
        setKategori(daftarKategori)
      } catch (err) {
        setError(err.message)
      } finally {
        setLoading(false)
      }
    }
    muat()
  }, [])

  // State baru diubah setelah API berhasil menyimpan ke PostgreSQL
  const tambah = async (data) => {
    const baru = await api.tambahBuku(data)
    setItems((lama) => [...lama, baru])
    return baru
  }

  const ubah = async (id, data) => {
    const hasil = await api.ubahBuku(id, data)
    setItems((lama) => lama.map((item) => (item.id === id ? hasil : item)))
    return hasil
  }

  const hapus = async (id) => {
    await api.hapusBuku(id)
    setItems((lama) => lama.filter((item) => item.id !== id))
  }

  return (
    <KoleksiContext.Provider value={{ items, kategori, loading, error, tambah, ubah, hapus }}>
      {children}
    </KoleksiContext.Provider>
  )
}