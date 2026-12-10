## Identitas Mahasiswa
- Nama: Maria Yovena Amun
- NIM: 250403010010
- Kelas: B



### Dokumentasi Hasil Program

![Hasil Program](screenshot/hasil_program.png)



## Diagram Rotasi AVL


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

## Jawaban Analisis 1

In-Order Traversal selalu menghasilkan urutan angka dari kecil ke besar karena Binary Search Tree memiliki aturan bahwa angka yang lebih kecil disimpan di sebelah kiri, sedangkan angka yang lebih besar disimpan di sebelah kanan.

Proses In-Order Traversal mengunjungi simpul kiri terlebih dahulu, kemudian simpul utama, dan terakhir simpul kanan. Oleh karena itu, hasilnya selalu terurut dari kecil ke besar.