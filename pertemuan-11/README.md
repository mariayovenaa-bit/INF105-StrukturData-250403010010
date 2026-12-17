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

## Dokumentasi tugas 2 GRAPH LIST 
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


## Dokumentasi tugas 3 CYCLE DETECTION 
![Hasil Program Tugas 3](screenshot/hasil_program_tugas_3.png)



## Analisis Memori Tugas 3 Cycle Detection dan Shortest Path

1. Cycle Detection

Metode has_cycle_undirected() menggunakan DFS dan visited set untuk mencatat simpul yang sudah dikunjungi serta variabel parent untuk melacak simpul induk.

Kompleksitas ruang tambahannya adalah O(V) karena menyimpan simpul yang sudah dikunjungi dan menggunakan pemanggilan rekursif.

2. Shortest Path BFS

Metode shortest_path_bfs() menggunakan LinkedQueue untuk menyimpan jalur yang sedang diperiksa dan visited set untuk mencatat simpul yang sudah dikunjungi.

Kompleksitas ruang tambahannya dapat mencapai O(V²) karena setiap antrean menyimpan daftar jalur (path list) yang dapat berisi beberapa simpul

## Jawaban Analisis 3 – BFS dan DFS

BFS selalu menjamin ditemukannya jalur terpendek berdasarkan jumlah sisi (unweighted shortest path) karena BFS menelusuri simpul secara bertahap berdasarkan tingkat jaraknya dari simpul awal.

Dengan demikian, jalur yang ditemukan pertama kali menuju tujuan memiliki jumlah sisi paling sedikit.

Sedangkan DFS menelusuri satu jalur sedalam mungkin sebelum mencoba jalur lainnya. Oleh karena itu, DFS bisa menemukan jalur yang lebih panjang terlebih dahulu dan tidak menjamin jalur terpendek.

## Dokumentasi tugas 4 unittest
![Hasil Unittest](screenshot/hasil_unittest.png)

## Analisis Memori Tugas 4 – Unittest
Pengujian menggunakan unittest membutuhkan memori tambahan untuk menyimpan objek pengujian, data sementara, dan hasil pemeriksaan setiap metode.

Pengujian dilakukan dengan membuat objek dari kelas yang diuji, menjalankan metode, kemudian membandingkan hasil aktual dengan hasil yang diharapkan menggunakan assert.

Kompleksitas ruang tambahan bergantung pada jumlah data dan objek yang digunakan dalam pengujian. Jika setiap pengujian menggunakan data berukuran terbatas, kebutuhan memori tambahannya relatif kecil.