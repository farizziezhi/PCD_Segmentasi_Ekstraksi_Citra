# Analisis Kode Proyek Website Laundry

Dokumen ini memberikan penjelasan mendetail tentang struktur, alur kerja, dan fungsionalitas dari setiap file dalam proyek Website Laundry.

## 1. Ringkasan Proyek

Proyek ini adalah aplikasi web untuk manajemen laundry yang memungkinkan pelanggan memesan layanan secara online dan administrator untuk mengelola pesanan tersebut.

- **Teknologi**: PHP native, MySQL, dan Bootstrap 5 untuk antarmuka pengguna.
- **Alur Pengguna**: Pelanggan mengunjungi situs, memilih layanan, mengisi formulir, dan mendapatkan nomor pesanan.
- **Alur Admin**: Admin login, melihat dashboard pesanan baru, memperbarui status pesanan (yang secara otomatis memindahkannya ke riwayat saat selesai), dan melihat riwayat transaksi.

---

## 2. Struktur Database (`database.sql`)

File ini mendefinisikan seluruh skema database `laundry_app_db`.

- **`admin`**: Menyimpan kredensial login untuk administrator.
- **`layanan`**: Daftar layanan yang ditawarkan beserta harga dan durasi pengerjaan.
- **`transaksi`**: Tabel induk yang menjadi pusat penghubung untuk semua pesanan, berisi `layanan_id` dan `no_pesanan` yang unik.
- **`orders_*`**: Tiga tabel terpisah (`orders_cuci_kering`, `orders_cuci_setrika`, `orders_express`) untuk menyimpan detail pesanan aktif berdasarkan jenis layanan.
- **`riwayat_*`**: Tiga tabel terpisah yang berfungsi sebagai arsip untuk pesanan yang telah selesai dan dibayar.

---

## 3. File Konfigurasi

### `config/config.php`

- **Fungsi**: File pusat untuk koneksi ke database.
- **Detail**: Menginisialisasi koneksi `mysqli` dengan host, user, password, dan nama database. File ini di-_include_ di hampir semua file yang memerlukan interaksi dengan database.

---

## 4. Alur Kerja Administrator (`admin/`)

### `admin/index.php` (Halaman Login)

- **Fungsi**: Menyediakan antarmuka login untuk admin.
- **Proses**: Memverifikasi `username` dan `password` yang di-POST dari form dengan data di tabel `admin`.
- **⚠️ Catatan Keamanan**: Proses login ini rentan terhadap **SQL Injection** karena _query_ dibangun dengan menggabungkan string secara langsung. Sebaiknya gunakan _Prepared Statements_ untuk keamanan.

### `admin/dashboard.php`

- **Fungsi**: Halaman utama setelah admin berhasil login.
- **Fitur**:
  - Menampilkan statistik jumlah total pesanan.
  - Menampilkan 5 pesanan terbaru dari setiap jenis layanan dalam tabel.
  - Menyediakan tombol aksi untuk **Edit** dan **Hapus** pada setiap pesanan.

### `admin/edit_order.php`

- **Fungsi**: Mengubah status pesanan (Proses, Selesai, Diantar).
- **Logika Kunci**: Jika status diubah menjadi **"Diantar"**, file ini akan:
  1.  Memulai transaksi database.
  2.  Menyalin data pesanan dari tabel `orders_*` ke tabel `riwayat_*`.
  3.  Menghapus data pesanan dari tabel `orders_*`.
  4.  Menyimpan semua perubahan jika berhasil (`commit`) atau membatalkannya jika gagal (`rollback`).

### `admin/riwayat_transaksi.php`

- **Fungsi**: Menampilkan ringkasan riwayat dari semua transaksi yang telah selesai.
- **Fitur**:
  - Mengambil 5 data terbaru dari setiap tabel `riwayat_*`.
  - Menggunakan fungsi PHP `generateHistoryTable()` untuk menghindari duplikasi kode HTML.
  - Menyediakan link "Lihat Semua" yang mengarah ke halaman riwayat detail per layanan.

### `admin/{layanan}/riwayat.php` (Contoh: `admin/cuci_kering/riwayat.php`)

- **Fungsi**: Menampilkan daftar lengkap semua transaksi yang telah selesai untuk satu jenis layanan spesifik.
- **Fitur**:
  - Menampilkan data dalam tabel yang rapi.
  - Menyediakan tombol untuk **mencetak struk** (`cetak.php`) untuk setiap entri riwayat.

### `admin/cetak.php`

- **Fungsi**: Membuat struk (invoice) untuk transaksi yang dipilih dari halaman riwayat.
- **Fitur**:
  - Dinamis, dapat mencetak struk untuk layanan apa pun.
  - Dirancang untuk format cetak printer termal (lebar 80mm).
  - Memicu dialog cetak browser secara otomatis saat halaman dimuat.

### `admin/{layanan}/delete_order.php`

- **Fungsi**: Halaman konfirmasi sebelum menghapus pesanan.
- **Fitur**: Menggunakan `SweetAlert2` untuk menampilkan dialog konfirmasi yang interaktif, mencegah penghapusan yang tidak disengaja. Jika dikonfirmasi, akan mengarah ke `delete_order_action.php`.

### `admin/logout.php`

- **Fungsi**: Menghancurkan sesi admin dan mengalihkan kembali ke halaman login.

---

## 5. Alur Kerja Pengguna (`pages/`)

### `index.php` (Root)

- **Fungsi**: Hanya berisi satu baris perintah untuk mengalihkan pengguna ke `pages/index.php`.

### `pages/index.php` (Halaman Utama)

- **Fungsi**: _Landing page_ utama untuk pengunjung.
- **Konten**: Menampilkan informasi tentang keunggulan layanan, cara kerja (3 langkah), daftar layanan, dan kontak. Tujuannya adalah untuk menarik pelanggan dan mengarahkan mereka untuk memesan.

### `pages/order.php`

- **Fungsi**: Halaman untuk memilih jenis layanan laundry.
- **Fitur**: Menampilkan layanan dalam bentuk kartu. Ketika sebuah kartu diklik, pengguna diarahkan ke `order_form.php` dengan nama layanan dikirim sebagai parameter URL.

### `pages/order_form.php`

- **Fungsi**: Menyediakan formulir untuk diisi oleh pelanggan.
- **Input**: Nama, No. HP, Alamat, dan Perkiraan Berat.
- **Proses**: Data dari formulir ini dikirim ke `simpan_order.php` untuk diproses.

### `pages/simpan_order.php`

- **Fungsi**: "Otak" dari proses penyimpanan pesanan. Tidak memiliki antarmuka visual selain notifikasi.
- **Logika Kunci**:
  1.  Memvalidasi data yang masuk.
  2.  Menggunakan **transaksi database** untuk keamanan data.
  3.  **Langkah 1**: Membuat entri di tabel `transaksi`.
  4.  **Langkah 2**: Membuat `no_pesanan` unik berdasarkan ID transaksi.
  5.  **Langkah 3**: Menyimpan detail lengkap pesanan ke tabel `orders_*` yang sesuai.
  6.  Menampilkan notifikasi **sukses** atau **gagal** menggunakan `SweetAlert2`.

### `pages/thanks.php`

- **Fungsi**: Halaman ucapan terima kasih yang ditampilkan setelah pesanan berhasil dibuat.
- **Fitur**: Menampilkan ringkasan detail pesanan yang baru saja dibuat (nomor pesanan, nama, alamat, total, dll.) untuk konfirmasi kepada pelanggan.

---

## 6. Aset dan Dokumen Lainnya

- **`assets/`**: Berisi file-file pendukung seperti CSS (`style_admin.css`, `style_user.css`) dan gambar (`hero.jpg`).
- **`CODE_ANALYSIS.md`**, **`COMPLETE_CODE_LOGIC.md`**, **`DOCUMENTATION.md`**: File-file Markdown yang berfungsi sebagai dokumentasi proyek.
- **`docs/`**: Direktori tambahan untuk dokumentasi fungsional.
