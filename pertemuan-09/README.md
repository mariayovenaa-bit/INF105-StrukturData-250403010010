<<<<<<< HEAD
=======
nama : Maria Yovena Amun
NIM  : 250403010010
>>>>>>> e3d9215 (Melengkapi dokumentasi dan pengujian Tugas 4)

### Hasil Running Program
![Hasil Program](screenshots/hasil_program.png)
### 2. Hasil Unit Test

![Hasil Unit Test](screenshots/hasil_unittest.png)

### jawaban Analisis 1

**Termasuk kategori apakah pohon tersebut?**

Pohon tersebut termasuk **Complete Binary Tree**, tetapi bukan Full Binary Tree dan bukan Perfect Binary Tree.

**Alasannya:**

1. **Complete Binary Tree:** Semua tingkat pohon terisi penuh, kecuali tingkat terakhir. Pada tingkat terakhir, simpul D, E, dan F tersusun dari kiri ke kanan tanpa ada posisi kosong di antaranya.
2. **Bukan Full Binary Tree:** Simpul C hanya memiliki satu anak, yaitu F. Padahal, pada Full Binary Tree setiap simpul harus memiliki 0 atau 2 anak.
3. **Bukan Perfect Binary Tree:** Tingkat terakhir tidak terisi penuh karena posisi anak kiri dari C kosong.
4. **Bukan Skewed Binary Tree:** Pohon memiliki beberapa cabang, bukan hanya satu jalur ke kiri atau ke kanan.

Jadi, berdasarkan struktur dan susunan simpulnya, pohon A–F termasuk **Complete Binary Tree**.



### Dokumentasi Tugas 2

![Hasil Tugas 2](screenshots/hasil_tugas_2.png)

<<<<<<< HEAD
## jawaban Analisis 2
=======
## Pertanyaan Analisis 2
## jawaban Analisis 2
>>>>>>> d6d9287 (Melengkapi dokumentasi dan pengujian Tugas 4)
>>>>>>> e3d9215 (Melengkapi dokumentasi dan pengujian Tugas 4)

Algoritma penghitungan ukuran total folder atau penghapusan direktori menggunakan Post-Order Traversal (LRN) karena prosesnya dimulai dari bagian paling bawah, yaitu file dan subfolder, kemudian dilanjutkan ke folder induknya.

Dalam penghitungan ukuran folder, semua ukuran file dan subfolder harus dihitung terlebih dahulu sebelum mendapatkan ukuran total folder induk. Begitu juga saat menghapus direktori, isi folder seperti file dan subfolder harus dihapus terlebih dahulu sebelum folder induknya dihapus.

Jika menggunakan Pre-Order Traversal (NLR), folder induk akan diproses terlebih dahulu sebelum anak-anaknya. Hal ini kurang sesuai karena bagian di dalam folder belum selesai diproses.


### Dokumentasi Hasil Tugas 3

![Hasil Running Tugas 3](screenshots/hasil_tugas_3.png)

### Jawaban Analisis 3
Tidak selalu. Binary Tree tidak dapat direkonstruksi secara unik hanya menggunakan Pre-Order dan Post-Order. Hal ini karena jika sebuah simpul hanya memiliki satu anak, kita tidak dapat mengetahui apakah anak tersebut berada di sebelah kiri atau kanan.

Contoh dua pohon yang berbeda:

**Pohon pertama:**
```text
    A
   /
  B
```

**Pohon kedua:**
```text
  A
   \
    B
```

Kedua pohon tersebut memiliki hasil traversal yang sama:

- Pre-Order: `[A, B]`
- Post-Order: `[B, A]`


### Dokumentasi Unit Test Tugas 4

![Hasil Unit Test Tugas 4](screenshots/hasil_unittest.tugas_4.png)