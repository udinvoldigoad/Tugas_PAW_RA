import { useNavigate } from 'react-router-dom'
import useKoleksi from '../hooks/useKoleksi.js'
import FormBuku from '../components/FormBuku.jsx'

const AWAL = { judul: '', kategoriId: '', penulis: '', tahunTerbit: '', status: 'Dimiliki' }

export default function Tambah() {
  const { tambah } = useKoleksi()
  const navigate = useNavigate()

  const simpan = async (data) => {
    await tambah(data)
    navigate('/koleksi')
  }

  return <FormBuku judulHalaman="Tambah Buku" awal={AWAL} labelTombol="Simpan" onSimpan={simpan} />
}