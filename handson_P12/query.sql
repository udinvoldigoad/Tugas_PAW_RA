-- =====================================================
-- Hands-on P12 - Ridho Maulana Saputra (124140090)
-- Basis data: krs_124140090
-- =====================================================

-- Bagian 1 No.1: setup basis data (dijalankan di terminal)
-- createdb -U postgres -O ridho krs_124140090
-- psql -U ridho -h localhost -d krs_124140090
-- \i schema.sql
-- \i seed.sql
-- \dt

-- Bagian 1 No.2: tambah data diri dan ambil 3 mata kuliah (semester 3)
INSERT INTO mahasiswa (nim, nama)
VALUES ('124140090', 'Ridho Maulana Saputra');

INSERT INTO krs (mahasiswa_id, matkul_id, semester)
SELECT m.id, k.id, 3
FROM mahasiswa m
CROSS JOIN matkul k
WHERE m.nim = '124140090'
  AND k.kode IN ('IF25-22014', 'IF25-21012', 'IF25-21020');

-- Cek hasil
SELECT * FROM mahasiswa WHERE nim = '124140090';

SELECT k.kode, k.nama, k.sks, krs.semester
FROM krs
JOIN matkul k ON k.id = krs.matkul_id
JOIN mahasiswa m ON m.id = krs.mahasiswa_id
WHERE m.nim = '124140090';

-- Bagian 1 No.3: KRS lengkap semester 3 (JOIN tiga tabel)
SELECT m.nama AS mahasiswa,
       k.nama AS mata_kuliah,
       k.sks
FROM krs
JOIN mahasiswa m ON m.id = krs.mahasiswa_id
JOIN matkul k    ON k.id = krs.matkul_id
WHERE krs.semester = 3
ORDER BY m.nama, k.nama;

-- Bagian 1 No.4: total SKS per mahasiswa yang di atas 6
-- (a) Semua total, sebagai pembanding
SELECT m.nim, m.nama AS mahasiswa, SUM(k.sks) AS total_sks
FROM krs
JOIN mahasiswa m ON m.id = krs.mahasiswa_id
JOIN matkul k    ON k.id = krs.matkul_id
GROUP BY m.id, m.nim, m.nama
ORDER BY total_sks DESC, m.nama;

-- (b) Hanya yang totalnya di atas 6
SELECT m.nim, m.nama AS mahasiswa, SUM(k.sks) AS total_sks
FROM krs
JOIN mahasiswa m ON m.id = krs.mahasiswa_id
JOIN matkul k    ON k.id = krs.matkul_id
GROUP BY m.id, m.nim, m.nama
HAVING SUM(k.sks) > 6
ORDER BY total_sks DESC, m.nama;