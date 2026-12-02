✈️ Airport Gap API Automation Testing

Proyek automation testing untuk menguji fungsionalitas dan keandalan REST API dari Airport Gap. Pengujian ini dibangun menggunakan Python, Pytest sebagai testing framework, Requests untuk pengiriman HTTP request, serta Allure Report untuk menghasilkan laporan pengujian yang interaktif dan mudah dibaca.

🛠️ Tech Stack & Tools

Bahasa Pemrograman: Python 3.x

Testing Framework: Pytest (pytest, pytest-playwright)

HTTP Client / Automation: Requests (requests), Playwright (playwright)

Reporting: Allure Report (allure-pytest)

📋 Prasyarat (Prerequisites)

Sebelum menjalankan proyek ini di lokal, pastikan perangkat Anda sudah terinstal:

Python (versi 3.8 atau lebih baru)

Allure Commandline (diperlukan untuk men-generate dan melihat laporan Allure)

Git

🚀 Instalasi & Konfigurasi

Ikuti langkah-langkah berikut untuk menyiapkan environment pengujian di komputer lokal Anda:

1. Clone Repositori

git clone https://github.com/fadilsastromidjojo/Automation-Testing-API-AirportGap.git
cd Automation-Testing-API-AirportGap

2. Membuat & Mengaktifkan Virtual Environment

Disarankan menggunakan virtual environment agar dependensi proyek terisolasi dengan baik.

Membuat virtual environment:

python -m venv env

Mengaktifkan virtual environment:

Windows:

env\Scripts\activate

macOS / Linux:

source env/bin/activate

3. Menginstal Dependensi

Instal seluruh library yang dibutuhkan dari file requirements.txt:

pip install -r requirements.txt

(Opsional) Jika pengujian Anda juga memanfaatkan browser engine dari Playwright, jalankan perintah berikut setelah instalasi dependensi selesai:

playwright install

🧪 Menjalankan Pengujian (Running Tests)

Pastikan virtual environment sudah dalam keadaan aktif sebelum menjalankan perintah di bawah ini.

Menjalankan Seluruh Test Case

Untuk mengeksekusi semua skenario pengujian sekaligus:

pytest

Menjalankan File Test Spesifik

Jika hanya ingin menjalankan satu file pengujian tertentu, arahkan ke path file tersebut (contoh):

pytest tests/test_airports.py

(Catatan: Sesuaikan nama file dengan struktur folder tests/ di repositori Anda).

Menjalankan Test & Menyimpan Hasil untuk Allure Report

Untuk menjalankan seluruh pengujian sekaligus merekam hasilnya ke dalam folder allure-results:

pytest --alluredir=allure-results

📊 Melihat Laporan Pengujian (Allure Report)

Setelah pengujian selesai dijalankan dengan parameter --alluredir, buka laporan visual di browser menggunakan perintah:

allure serve allure-results

🧹 Menonaktifkan Virtual Environment

Setelah selesai bekerja atau menjalankan pengujian, Anda dapat keluar dari virtual environment dengan perintah:

deactivate

📁 Struktur Proyek

Sesuaikan bagian ini dengan struktur folder asli di repositori Anda:

├── tests/ # Berisi file-file skenario pengujian (test cases)
├── utils/ # Helper functions, config, atau base API client
├── allure-results/ # Hasil mentah eksekusi test (auto-generated)
├── requirements.txt # Daftar library Python yang digunakan
└── README.md # Dokumentasi proyek
