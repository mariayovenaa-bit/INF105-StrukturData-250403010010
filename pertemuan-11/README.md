Nama: Maria Yovena Amun

NIM: (250403010010)


### Dokumntasi Tugas 1 – GraphMatrix

![Hasil Program Tugas 1](screenshot/hasil_program_tugas_1.png)

### Analisis Memori GraphMatrix

GraphMatrix menggunakan Adjacency Matrix berupa array dua dimensi untuk menyimpan hubungan antar simpul.

Jika terdapat 5 simpul, maka matriks memiliki ukuran 5 × 5 sehingga menyimpan 25 elemen.

Kompleksitas ruang GraphMatrix adalah O(V²), karena jumlah ruang penyimpanan bertambah mengikuti kuadrat jumlah simpul.

Kesimpulannya, GraphMatrix membutuhkan memori lebih besar ketika jumlah simpul semakin banyak.

## Jawaban analisis tugas 1

Pada graf tak berarah (undirected), matriks memiliki pola simetris terhadap diagonal utama. Artinya, nilai pada posisi baris dan kolom yang saling berlawanan memiliki nilai yang sama.

Contohnya, jika terdapat hubungan antara simpul 0 dan 1, maka matriks[0][1] dan matriks[1][0] sama-sama bernilai 1.

Pola tersebut terjadi karena hubungan pada graf tak berarah berlaku dua arah.

Jika directed=True diaktifkan, pola simetri tidak harus terbentuk karena hubungan antar simpul memiliki arah. Hubungan dari simpul 0 ke 1 belum tentu berarti terdapat hubungan dari simpul 1 ke 0.