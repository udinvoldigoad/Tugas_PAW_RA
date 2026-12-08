import { Link, useNavigate, useParams } from 'react-router-dom'
import useKoleksi from '../hooks/useKoleksi.js'
import FormBuku from '../components/FormBuku.jsx'

export default function Ubah() {
  const { id } = useParams()
  const navigate = useNavigate()
  const { items, loading, ubah } = useKoleksi()
  const item = items.find((i) => String(i.id) === id)

  if (loading) return <p>Memuat data...</p>
  if (!item) {
    return (
      <section>
        <h1>Item tidak ditemukan</h1>
        <Link to="/koleksi">Kembali ke koleksi</Link>
      </section>
    )
  }

  // Isi awal form diambil dari data buku; nilai kosong (null) diubah jadi teks kosong
  const awal = {
    judul: item.judul,
    kategoriId: String(item.kategoriId),
    penulis: item.penulis ?? '',
    tahunTerbit: item.tahunTerbit ?? '',
    status: item.status,
  }

  const simpan = async (data) => {
    await ubah(item.id, data)
    navigate(`/koleksi/${item.id}`)
  }

  return <FormBuku judulHalaman="Ubah Buku" awal={awal} labelTombol="Simpan Perubahan" onSimpan={simpan} />
}