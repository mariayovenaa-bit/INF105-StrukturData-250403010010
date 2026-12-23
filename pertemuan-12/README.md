Nama: Maria Yovena Amun

NIM: 250403010010


### Tugas 1 – MinHeap
![Hasil Program Tugas 1](screenshot/hasil_program_tugas_1.png)

## Jawaban Anakisis 1
Binary Heap lebih cocok disimpan menggunakan Array karena Binary Heap merupakan pohon biner lengkap. Setiap posisi elemen dapat ditentukan menggunakan indeks array sehingga tidak membutuhkan pointer untuk menghubungkan setiap node.

Rumus indeks yang digunakan:
- Parent: (i - 1) // 2
- Left Child: (2 * i) + 1
- Right Child: (2 * i) + 2
Penyimpanan menggunakan Array lebih sederhana, hemat memori, dan memudahkan proses pencarian hubungan antara parent dan child.




### Tugas 2 – MaxHeap dan Heap Sort
![Hasil Program Tugas 2](screenshot/hasil_program_tugas_2.png)


## Trace Array MaxHeap

**Array awal:**
```text
[90, 80, 70, 30, 10, 60, 50]
```

**Setelah insert(95):**

Angka 95 dimasukkan ke akhir array.

```text
[90, 80, 70, 30, 10, 60, 50, 95]
```

Proses heapify-up:

```text
Pertukaran 1:
[90, 80, 70, 95, 10, 60, 50, 30]

Pertukaran 2:
[90, 95, 70, 80, 10, 60, 50, 30]

Pertukaran 3:
[95, 90, 70, 80, 10, 60, 50, 30]
```

**Setelah extract_max():**

```text
[30, 90, 70, 80, 10, 60, 50]

Pertukaran 1:
[90, 30, 70, 80, 10, 60, 50]

Pertukaran 2:
[90, 80, 70, 30, 10, 60, 50]
```

## Jawaban Analisis 2
Ketika nilai 95 dimasukkan, nilai tersebut ditempatkan di akhir array. Kemudian proses heapify-up dilakukan dengan membandingkan nilai 95 dengan parent-nya sampai nilai terbesar berada di root.

Saat extract_max() dipanggil, nilai terbesar yaitu 95 dihapus. Elemen terakhir dipindahkan ke root, kemudian proses heapify-down dilakukan agar aturan MaxHeap kembali terpenuhi.


### Tugas 3 – CPU Task Scheduling Priority Queue

![Hasil Program Tugas 3](screenshot/hasil_program_tugas_3.png)

## Jawaban Analisis 3
Variabel self._counter digunakan untuk menjaga urutan masuk tugas apabila terdapat dua tugas dengan nilai prioritas yang sama.

Counter memberikan nomor urut yang berbeda untuk setiap tugas. Dengan demikian, tugas yang masuk lebih dahulu akan dikerjakan lebih dahulu.

Jika counter tidak digunakan, Python dapat membandingkan nama tugas berdasarkan urutan alfabetis ketika nilai prioritas sama. Akibatnya, urutan pengerjaan tidak selalu sesuai dengan urutan masuk tugas.


### Tugas 4 – Unit Testing
![Hasil Unit Testing](screenshot/hasil_unittest.png)