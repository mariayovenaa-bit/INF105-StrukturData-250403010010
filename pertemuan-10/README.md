## Identitas Mahasiswa
- Nama: Maria Yovena Amun
- NIM: 250403010010
- Kelas: B






### Diagram Binary Search Tree

```mermaid
graph TD
    A[50] --> B[30]
    A --> C[70]
    B --> D[20]
    B --> E[40]
    C --> F[60]
    C --> G[80]
```


### Dokumentasi Hasil Program

![Hasil Program](screenshot/hasil_program.png)


## Diagram Rotasi AVL


## Jawaban Analisis 1

In-Order Traversal selalu menghasilkan urutan angka dari kecil ke besar karena Binary Search Tree memiliki aturan bahwa angka yang lebih kecil disimpan di sebelah kiri, sedangkan angka yang lebih besar disimpan di sebelah kanan.

Proses In-Order Traversal mengunjungi simpul kiri terlebih dahulu, kemudian simpul utama, dan terakhir simpul kanan. Oleh karena itu, hasilnya selalu terurut dari kecil ke besar.


### Dokumentasi Hasil Program Tugas 2

![Hasil Program Tugas 2](screenshot/hasil_program_tugas_2.png)


## Jawaban Analisis 2

In-Order Predecessor adalah simpul yang memiliki nilai paling besar di dalam subtree kiri dari simpul yang akan dihapus.

Penggantian menggunakan In-Order Predecessor atau In-Order Successor tetap menjaga aturan Binary Search Tree (BST) karena keduanya memiliki nilai yang sesuai untuk menggantikan simpul yang dihapus.
- In-Order Predecessor: nilai terbesar pada subtree kiri.
- In-Order Successor: nilai terkecil pada subtree kanan.
Keduanya menjaga properti BST, yaitu nilai yang lebih kecil harus berada di sebelah kiri dan nilai yang lebih besar harus berada di sebelah kanan. Dengan begitu, susunan pohon tetap teratur dan valid sebagai Binary Search Tree.



## Diagram Rotasi AVL

### Rotasi LL (Right Rotation)

Sebelum rotasi:
```text
      30
     /
    20
   /
  10
```

Sesudah rotasi:
```text
      20
     /  \
    10   30
```

### Rotasi RR (Left Rotation)

Sebelum rotasi:
```text
  10
    \
     20
       \
        30
```

Sesudah rotasi:
```text
      20
     /  \
    10   30
```






### Dokumentasi Hasil Program Tugas 3

![Hasil Program Tugas 3](screenshot/hasil_program_tugas_3.png)


## Jawaban Analisi 3

Pustaka standar seperti std::map pada C++ dan TreeMap pada Java menggunakan Red-Black Tree karena struktur ini lebih cocok untuk operasi penyimpanan data secara umum.

AVL Tree memiliki pencarian yang sedikit lebih cepat karena bentuk pohonnya lebih seimbang. Namun, AVL Tree membutuhkan lebih banyak proses penyesuaian atau rotasi ketika data ditambahkan dan dihapus.

Red-Black Tree tidak terlalu ketat dalam menjaga keseimbangan pohon, sehingga proses penambahan dan penghapusan data biasanya membutuhkan lebih sedikit rotasi.

Oleh karena itu, Red-Black Tree dipilih karena memberikan keseimbangan yang baik antara pencarian, penambahan, dan penghapusan data. Struktur ini lebih efisien untuk penggunaan umum yang sering melakukan perubahan data.


### Dokumentasi Hasil Pengujian Tugas 4

![Hasil Unittest](screenshot/hasil_unittest_tugas_4.png)