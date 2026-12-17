Nama: Maria Yovena Amun

NIM: (250403010010)


### Dokumntasi Tugas 1 – GraphMatrix

![Hasil Program Tugas 1](screenshot/hasil_program_tugas_1.png)

### Analisis Memori GraphMatrix

GraphMatrix menggunakan Adjacency Matrix berupa array dua dimensi untuk menyimpan hubungan antar simpul.

Jika terdapat 5 simpul, maka matriks memiliki ukuran 5 × 5 sehingga menyimpan 25 elemen.

Kompleksitas ruang GraphMatrix adalah O(V²), karena jumlah ruang penyimpanan bertambah mengikuti kuadrat jumlah simpul.


## Jawaban analisis tugas 1

Pada graf tak berarah (undirected), matriks memiliki pola simetris terhadap diagonal utama. Artinya, nilai pada posisi baris dan kolom yang saling berlawanan memiliki nilai yang sama.

Contohnya, jika terdapat hubungan antara simpul 0 dan 1, maka matriks[0][1] dan matriks[1][0] sama-sama bernilai 1.

Pola tersebut terjadi karena hubungan pada graf tak berarah berlaku dua arah.

Jika directed=True diaktifkan, pola simetri tidak harus terbentuk karena hubungan antar simpul memiliki arah. Hubungan dari simpul 0 ke 1 belum tentu berarti terdapat hubungan dari simpul 1 ke 0.

## Dokumentasi tugas 2 CYCLE DETECTION
![Hasil Tugas 2](screenshot/hasil_program_tugas_2.png)

## Analisis Memori GraphList, BFS, dan DFS

GraphList menggunakan struktur Adjacency List untuk menyimpan hubungan antar simpul. Struktur ini lebih hemat memori dibandingkan GraphMatrix jika jumlah sisi dalam graf tidak terlalu banyak.
Kompleksitas ruang GraphList adalah O(V + E), dengan V sebagai jumlah simpul dan E sebagai jumlah sisi.
Pada BFS, memori tambahan digunakan untuk menyimpan queue, visited, dan hasil penelusuran. Kompleksitas ruang tambahannya adalah O(V).
Pada DFS, memori tambahan digunakan untuk menyimpan visited, hasil penelusuran, dan tumpukan pemanggilan fungsi rekursif. Kompleksitas ruang tambahannya adalah O(V).


## Jawaban Analisis tugas 2
Perintah visited.add(neighbor) wajib dijalankan tepat saat simpul dimasukkan ke dalam queue (enqueue), bukan saat dikeluarkan (dequeue).

Alasannya adalah agar setiap simpul langsung ditandai sebagai sudah dikunjungi ketika masuk ke dalam antrean. Dengan begitu, simpul yang sama tidak dimasukkan berkali-kali oleh simpul tetangganya.

Jika penandaan dilakukan saat dequeue, satu simpul bisa masuk ke dalam queue berulang kali sebelum diproses. Hal ini menyebabkan penggunaan memori menjadi lebih besar dan proses BFS menjadi tidak efisien.