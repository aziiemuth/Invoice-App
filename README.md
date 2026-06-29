# Invoice Management System

Sistem Invoice profesional untuk pembayaran jasa pembuatan website, dibangun dengan Flask dan Bootstrap.

## 🚀 Fitur Utama

- ✅ Pembuatan invoice dengan form interaktif
- ✅ Preview invoice profesional (Dark Mode & Light Mode support)
- ✅ Animasi UI interaktif dan responsif
- ✅ Generate PDF otomatis berstandar formal
- ✅ Perhitungan otomatis (subtotal, pajak, diskon)
- ✅ Sistem Pengaturan (Settings) Dinamis untuk profil perusahaan
- ✅ Database SQLite untuk penyimpanan data
- ✅ Print-friendly layout

## 📋 Persyaratan Sistem

- Python 3.8 atau lebih tinggi
- pip (Python package manager)

## 🛠️ Instalasi

### 1. Clone atau Download Project

```bash
git clone <url-repository>
cd invoice-project
```

### 2. Buat Virtual Environment (Opsional tapi Disarankan)

```bash
python -m venv venv
```

**Aktivasi Virtual Environment:**

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

**Catatan:** WeasyPrint memerlukan GTK+ untuk Windows. Jika mengalami error saat instalasi:

1. Download GTK+ dari: https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer/releases
2. Install GTK+ Runtime
3. Restart terminal dan install ulang requirements

Alternatif untuk Windows, gunakan:

```bash
pip install --upgrade weasyprint
```

### 4. Jalankan Aplikasi

```bash
python app.py
```

Aplikasi akan berjalan di: **http://localhost:5000**

## 📁 Struktur Folder

```
invoice-website/
├── app.py                      # Entry point aplikasi
├── config.py                   # Konfigurasi aplikasi
├── requirements.txt            # Dependencies Python
├── README.md                   # Dokumentasi
│
├── instance/
│   └── invoice.db             # Database SQLite (auto-generated)
│
├── app/
│   ├── __init__.py            # Inisialisasi Flask app
│   │
│   ├── routes/                # Route definitions
│   │   ├── invoice_routes.py
│   │   └── pdf_routes.py
│   │
│   ├── controllers/           # Business logic
│   │   ├── invoice_controller.py
│   │   └── pdf_controller.py
│   │
│   ├── models/                # Database models
│   │   └── invoice_model.py
│   │
│   ├── services/              # Service layer
│   │   └── pdf_generator.py
│   │
│   ├── templates/             # HTML templates
│   │   ├── layouts/
│   │   │   └── base.html
│   │   ├── invoice/
│   │   │   ├── create.html
│   │   │   ├── preview.html
│   │   │   └── pdf_template.html
│   │   └── components/
│   │       ├── navbar.html
│   │       └── footer.html
│   │
│   ├── static/                # Static files
│   │   ├── css/
│   │   │   └── invoice.css
│   │   ├── js/
│   │   │   └── invoice.js
│   │   └── images/
│   │       └── logo.png
│   │
│   └── utils/                 # Helper functions
│       └── helpers.py
│
└── pdf_output/                # Generated PDFs (auto-created)
```

## 🎯 Cara Penggunaan

### 1. Membuat Invoice Baru

1. Buka browser dan akses `http://localhost:5000/invoice/create`
2. Isi informasi invoice:
   - Tanggal invoice dan jatuh tempo
   - Informasi klien (nama, email, telepon, alamat)
   - Detail layanan website (klik "Tambah Item Layanan")
   - Pajak dan diskon (opsional)
   - Status dan metode pembayaran
3. Klik **"Simpan & Preview Invoice"**

### 2. Preview Invoice

Setelah menyimpan, Anda akan diarahkan ke halaman preview yang menampilkan:

- Invoice profesional dengan logo perusahaan
- Detail lengkap klien dan layanan
- Ringkasan pembayaran
- Tombol untuk Print atau Download PDF

### 3. Generate PDF

Dari halaman preview, klik tombol **"Download PDF"** untuk:

- Generate PDF otomatis
- Download file PDF
- File juga tersimpan di folder `pdf_output/`

### 4. Print Invoice

Klik tombol **"Print"** untuk mencetak invoice langsung dari browser.

## ⚙️ Konfigurasi

Anda kini dapat mengubah pengaturan perusahaan secara **dinamis** langsung dari dalam aplikasi:
1. Jalankan aplikasi dan buka `http://localhost:5000/admin/settings`
2. Di sana Anda dapat mengubah Nama Perusahaan, Alamat, Kontak, dan pengaturan Rekening Bank / E-Wallet untuk keperluan Invoice.

Adapun konfigurasi teknis tingkat sistem (seperti kunci aplikasi dan folder) dapat diatur di file `config.py`.

## 🎨 Kustomisasi

### Mengubah Logo

Ganti file `app/static/images/logo.png` dengan logo perusahaan Anda.

### Mengubah Warna

Edit variabel CSS di `app/static/css/invoice.css`:

```css
:root {
  --primary-color: #1e3a8a;
  --secondary-color: #06b6d4;
  /* ... */
}
```

### Mengubah Template Invoice

Edit file `app/templates/invoice/pdf_template.html` untuk mengubah layout PDF.

## 🔧 API Endpoints

| Method | Endpoint                | Deskripsi                 |
| ------ | ----------------------- | ------------------------- |
| GET    | `/invoice/create`       | Form pembuatan invoice    |
| POST   | `/invoice/create`       | Submit invoice baru       |
| GET    | `/invoice/preview/<id>` | Preview invoice           |
| GET    | `/invoice/api/<id>`     | Get invoice data (JSON)   |
| GET    | `/invoice/api/list`     | List semua invoice (JSON) |
| GET    | `/pdf/generate/<id>`    | Download PDF invoice      |
| GET    | `/pdf/preview/<id>`     | Preview PDF di browser    |
| GET/POST| `/admin/settings`      | Halaman Pengaturan (UI)   |

## 🐛 Troubleshooting

### Error: WeasyPrint tidak bisa generate PDF

**Solusi:**

1. Install GTK+ Runtime untuk Windows
2. Atau gunakan alternatif library: `pip install xhtml2pdf`
3. Update `app/services/pdf_generator.py` untuk menggunakan xhtml2pdf

### Error: Database tidak terbuat

**Solusi:**

```bash
python
>>> from app import create_app, db
>>> app = create_app()
>>> with app.app_context():
...     db.create_all()
>>> exit()
```

### Error: Port 5000 sudah digunakan

**Solusi:**
Edit `app.py` dan ubah port:

```python
app.run(host='0.0.0.0', port=5001, debug=True)
```

## 📝 Lisensi

Project ini dibuat untuk keperluan pembelajaran dan dapat digunakan secara bebas.

## 👨‍💻 Pengembangan Lebih Lanjut

Fitur yang bisa ditambahkan:

- [ ] Authentication & user management
- [ ] Dashboard dengan statistik
- [ ] Export ke Excel
- [ ] Email invoice ke klien
- [ ] Multi-currency support
- [ ] Invoice templates
- [ ] Payment tracking
- [ ] Recurring invoices

## 📞 Support

Jika ada pertanyaan atau masalah, silakan buat issue di repository ini.

---

**Built with ❤️ using Flask & Bootstrap**
