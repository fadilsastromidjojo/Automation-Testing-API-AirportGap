# ✈️ Airport Gap API Automation Testing

Proyek automation testing untuk menguji fungsionalitas dan keandalan REST API dari **Airport Gap**. Pengujian ini dibangun menggunakan **Python**, **Pytest** sebagai testing framework, **Requests** untuk pengiriman HTTP request, serta **Allure Report** untuk menghasilkan laporan pengujian yang interaktif dan mudah dibaca[cite: 1].

---

## 🛠️ Tech Stack & Tools

- **Bahasa Pemrograman:** Python 3.x
- **Testing Framework:** Pytest (`pytest`, `pytest-playwright`)
- **HTTP Client / Automation:** Requests (`requests`), Playwright (`playwright`)
- **Reporting:** Allure Report (`allure-pytest`)

---

## 📋 Prasyarat (Prerequisites)

Sebelum menjalankan proyek ini di lokal, pastikan perangkat Anda sudah terinstal:

- **Python** (versi 3.8 atau lebih baru)
- **Allure Commandline** (diperlukan untuk men-generate dan melihat laporan Allure)
- **Git**

---

## 🚀 Instalasi & Konfigurasi

Ikuti langkah-langkah berikut untuk menyiapkan environment pengujian di komputer lokal Anda:

### 1. Clone Repositori
```bash
git clone https://github.com/fadilsastromidjojo/Automation-Testing-API-AirportGap.git
cd Automation-Testing-API-AirportGap
```

### 2. Membuat & Mengaktifkan Virtual Environment
Disarankan menggunakan virtual environment agar dependensi proyek terisolasi dengan baik.

- **Membuat virtual environment:**
  ```bash
  python -m venv env
  ```

- **Mengaktifkan virtual environment:**
  - **Windows:**
    ```bash
    env\Scripts\activate
    ```
  - **macOS / Linux:**
    ```bash
    source env/bin/activate
    ```

### 3. Install Dependensi
Instal seluruh library yang dibutuhkan dari file `requirements.txt`:
```bash
pip install -r requirements.txt
```

---

## ▶️ Menjalankan Pengujian (Running Tests)

Pastikan virtual environment dalam keadaan aktif sebelum menjalankan perintah berikut:

- **Menjalankan seluruh test case sekaligus:**
  ```bash
  pytest
  ```

- **Menjalankan satu file test spesifik (contoh):**
  ```bash
  pytest tests/test_airports.py
  ```

- **Menjalankan seluruh test sekaligus dengan menyimpan hasil Allure:**
  ```bash
  pytest --alluredir=allure-results
  ```

---

## 📊 Melihat Laporan Pengujian (Allure Report)

Setelah menjalankan pengujian dengan flag `--alluredir=allure-results`, jalankan perintah berikut untuk membuka laporan visual di browser:

```bash
allure serve allure-results
```

---

## 🛑 Menonaktifkan Virtual Environment

Setelah selesai menjalankan pengujian, Anda dapat keluar dari virtual environment dengan perintah:

```bash
deactivate
```

---

## 📁 Struktur Proyek

```text
Automation-Testing-API-AirportGap/
├── config/                 # Konfigurasi environment, base URL, dan pengaturan API
├── data/                   # Data pengujian (payload, parameter, dan data skenario API)
├── fixtures/               # Fixture pengujian (autentikasi token, header, dan setup request)
├── tests/                  # Kumpulan file skenario pengujian endpoint REST API
├── .gitignore              # Daftar file dan folder yang diabaikan oleh Git
├── conftest.py             # Konfigurasi global Pytest dan shared fixtures
├── requirements.txt        # Daftar dependensi library Python
└── README.md               # Dokumentasi proyek
```
