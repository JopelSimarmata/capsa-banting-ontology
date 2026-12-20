# Ontologi dan Knowledge Graph untuk Rekomendasi Kombinasi Pair pada Permainan Capsa Banting

Repositori ini berisi materi pendukung artikel *"Ontologi dan Knowledge Graph untuk Rekomendasi Kombinasi Pair pada Permainan Capsa Banting"* (Jurnal Nasional Teknik Elektro dan Teknologi Informasi, JNTETI). Isinya memungkinkan hasil pada artikel diulang: ontologi OWL, data skenario uji dalam format RDF, query SPARQL, dan skrip untuk menjalankannya.

Penelitian ini adalah studi awal (*proof of concept*). Ontologi memodelkan konsep dasar Capsa Banting (pemain, kartu, nilai kartu, jenis kartu, kombinasi, dan giliran), dan query SPARQL memilih **Pair terendah milik pemain aktif yang masih mengalahkan Pair lawan**.

## Isi repositori

```
.
├── ontology/
│   ├── capsa-banting.owl     # ontologi lengkap beserta individu Giliran001 (8 kelas, 7 object property, 3 datatype property, 21 individu, 129 triple)
│   └── capsa-skema.owl       # salinan tanpa individu (hanya skema), dipakai untuk pengujian skenario
├── scenarios/
│   ├── S1.ttl ... S9.ttl     # data sembilan skenario uji (satu giliran per berkas)
├── queries/
│   ├── cq1.rq                # CQ1: kombinasi milik seorang pemain
│   └── cq2.rq                # CQ2: Pair terendah yang masih mengalahkan Pair lawan (Listing 2 pada artikel)
├── run.py                    # menjalankan cq2.rq pada seluruh skenario dan mencetak hasilnya
├── LICENSE
└── README.md
```

> Sesuaikan nama berkas dan folder di atas dengan isi repositori yang sebenarnya.

## Namespace

Ontologi memakai namespace `http://example.org/capsa-banting#` (prefiks `ex:`). Namespace ini hanya pengenal sementara dan belum dapat diakses melalui HTTP. Semua query dan berkas skenario memakai namespace yang sama.

## Kebutuhan

- Python 3.9 atau lebih baru dan pustaka `rdflib` (untuk `run.py`)
- Apache Jena Fuseki 6.x (untuk pengujian seperti pada artikel)
- Protégé (opsional, untuk membuka dan mengubah ontologi)

## Cara menjalankan

### A. Cek cepat dengan Python

```
pip install rdflib
python run.py
```

Skrip membangun data tiap skenario, menjalankan `queries/cq2.rq`, dan mencetak satu baris hasil untuk setiap skenario (S1 sampai S9). Jika perintah `pip` dan `python` memakai versi Python yang berbeda (misalnya di Windows), gunakan `py -m pip install rdflib` lalu `py run.py`.

### B. Di Apache Jena Fuseki

1. Jalankan Fuseki, lalu buka `http://localhost:3030`.
2. Pilih **Manage datasets**, **Add new dataset**, beri nama (misalnya `s1`), dan pilih **In-memory**.
3. Pada tab **add data**, unggah satu berkas skenario (misalnya `scenarios/S1.ttl`). Untuk menguji bersama skema ontologi, unggah juga `ontology/capsa-skema.owl`. Jangan unggah `capsa-banting.owl`, karena berkas itu sudah berisi individu Giliran001 dan akan tercampur dengan data skenario.
4. Pada tab **query**, tempel isi `queries/cq2.rq`, lalu jalankan.
5. Gunakan satu dataset untuk setiap skenario.

Untuk memastikan data bersih, jalankan query berikut. Hasilnya harus tepat satu baris (`KombLawan`):

```sparql
PREFIX ex: <http://example.org/capsa-banting#>
SELECT ?lawan WHERE { ex:Giliran001 ex:kombinasiLawan ?lawan . }
```

## Skenario uji dan hasil yang diharapkan

Pemain aktif selalu Budi, dan semua skenario memakai `Giliran001`.

| ID | Kondisi | Hasil yang diharapkan | Catatan |
|---|---|---|---|
| S1 | Budi: Pair5, Pair10, PairAs; lawan: Pair8 | Pair10 | Skenario awal pada artikel |
| S2 | Budi: Pair5, Pair8; lawan: Pair10 | kosong | Tidak ada Pair yang menang |
| S3 | Budi: Pair10, PairAs; lawan: Pair5 | Pair10 | Dipilih yang terendah, bukan yang terkuat |
| S4 | Budi: Pair5, PairAs; lawan: Pair10 | PairAs | Satu kandidat |
| S5 | Budi: Pair5, Pair10, PairAs; lawan: PairAs | kosong | Lawan memegang Pair tertinggi |
| S6 | Budi: Pair8, PairK, Pair2; lawan: PairAs | Pair2 | Nilai K dan 2 ditambahkan tanpa mengubah query |
| S7 | Budi: Pair8, Pair10; lawan: Pair8 | Pair10 | Di luar model: jawaban benar bergantung pada jenis kartu |
| S8 | Budi: Pair5, Pair10; lawan: Single8 | kosong | Di luar model: query hanya membandingkan Pair dengan Pair |
| S9 | Budi: dua Pair8; lawan: Pair5 | salah satu Pair8 | Dua kandidat bernilai sama |

S7 dan S8 sengaja dimasukkan untuk memperlihatkan batas model saat ini (lihat bagian Keterbatasan).

## Keterbatasan

- Hanya kombinasi Single dan Pair yang dimodelkan, dan query hanya membandingkan Pair dengan Pair.
- Aturan seri berdasarkan jenis kartu (wajik < keriting < hati < sekop) belum diterapkan.
- Kombinasi milik pemain diisi manual dan tidak diturunkan dari kartu yang dipegang.
- Skenario dan jawaban yang diharapkan disusun oleh penulis.
- Data skenario `S1.ttl` disusun ulang dari Giliran001 agar dapat dijalankan sendiri, sehingga isinya setara secara logika tetapi lebih sederhana daripada ontologi lengkap.

## Cara mengutip

Jika Anda memakai materi ini, kutip artikelnya:

```
E. M. Purba, J. Simarmata, dan S. M. Siagian, "Ontologi dan Knowledge Graph untuk Rekomendasi
Kombinasi Pair pada Permainan Capsa Banting," Jurnal Nasional Teknik Elektro dan Teknologi
Informasi, 2026. (lengkapi volume, nomor, halaman, dan DOI setelah artikel terbit)
```

## Lisensi

- Ontologi dan data skenario: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- Skrip (`run.py`): MIT

## Penulis

Eunike Martupa Purba, Jopel Simarmata, dan Seprian Martinus Siagian, Program Studi Sarjana Sistem Informasi, Institut Teknologi Del, Sitoluama, Toba, Sumatera Utara, Indonesia.
Kontak: iss23021@students.del.ac.id
