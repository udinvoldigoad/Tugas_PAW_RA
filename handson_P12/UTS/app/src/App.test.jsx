import { render, screen, fireEvent  } from '@testing-library/react'
import { MemoryRouter } from 'react-router-dom'
import { expect, test, vi } from 'vitest'
import App from './App.jsx'
import data from '../public/data/koleksi.json'

/* Contoh test. Tambahkan minimal 5 test buatan sendiri (butir rubrik F1).
test('rute tidak dikenal menampilkan 404', () => {
  render(
    <MemoryRouter initialEntries={['/tidak-ada']}>
      <App />
    </MemoryRouter>,
  )
  expect(screen.getByRole('heading', { name: '404' })).toBeInTheDocument()
}) */

// Tiruan API: /kategori mengembalikan daftar kategori, selain itu daftar buku
const kategori = [...new Set(data.map((b) => b.kategori))].map((nama, i) => ({ id: i + 1, nama }))
vi.stubGlobal('fetch', async (url) => ({
  ok: true,
  status: 200,
  json: async () => (String(url).endsWith('/kategori') ? kategori : data),
}))

function buka(rute) {
  render(
    <MemoryRouter initialEntries={[rute]}>
      <App />
    </MemoryRouter>,
  )
}

test('rute tidak dikenal menampilkan 404', () => {
  buka('/tidak-ada')
  expect(screen.getByText('404')).toBeInTheDocument()
})

test('halaman tentang menampilkan NIM', () => {
  buka('/tentang')
  expect(screen.getByText('124140090')).toBeInTheDocument()
})

test('halaman koleksi menampilkan buku', async () => {
  buka('/koleksi')
  expect(await screen.findByText('Laskar Pelangi')).toBeInTheDocument()
})

test('detail dengan id salah menampilkan tidak ditemukan', async () => {
  buka('/koleksi/999')
  expect(await screen.findByText(/tidak ditemukan/i)).toBeInTheDocument()
})

test('form tambah menolak judul kosong', () => {
  buka('/tambah')
  fireEvent.click(screen.getByText('Simpan'))
  expect(screen.getByRole('alert')).toBeInTheDocument()
})