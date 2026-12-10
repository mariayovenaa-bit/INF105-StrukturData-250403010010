## Identitas Mahasiswa
- Nama: Maria Yovena Amun
- NIM: 250403010010
- Kelas: B



### Dokumentasi Hasil Program

![Hasil Program](screenshot/hasil_program.png)



## Diagram Rotasi AVL

### 1. Rotasi LL (Right Rotation)

```mermaid
flowchart TD
    subgraph A["Sebelum Rotasi LL"]
        N30[30] --> N20[20]
        N20 --> N10[10]
    end

    subgraph B["Sesudah Rotasi LL"]
        N20B[20] --> N10B[10]
        N20B --> N30B[30]
    end

    A --> B
```

### 2. Rotasi RR (Left Rotation)

```mermaid
flowchart TD
    subgraph C["Sebelum Rotasi RR"]
        N10C[10] --> N20C[20]
        N20C --> N30C[30]
    end

    subgraph D["Sesudah Rotasi RR"]
        N20D[20] --> N10D[10]
        N20D --> N30D[30]
    end

    C --> D
```




## Jawaban Analisis 1

In-Order Traversal selalu menghasilkan urutan angka dari kecil ke besar karena Binary Search Tree memiliki aturan bahwa angka yang lebih kecil disimpan di sebelah kiri, sedangkan angka yang lebih besar disimpan di sebelah kanan.

Proses In-Order Traversal mengunjungi simpul kiri terlebih dahulu, kemudian simpul utama, dan terakhir simpul kanan. Oleh karena itu, hasilnya selalu terurut dari kecil ke besar.