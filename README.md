# NOXORA TOOLS : WSH.LITE V1.12.0

**WireShark Lite (Non-Root)** untuk Termux dengan tema terminal Ubuntu (Oranye, Putih, Merah), dukungan **4 Bahasa** (Indonesia, English, 日本語, 中文), serta integrasi **OpenCode AI** untuk analisis keamanan jalur Wi-Fi.

---

## 📱 Dukungan Perangkat & OS

| Platform | Versi Didukung | Status | Catatan |
| :--- | :--- | :---: | :--- |
| **Android (Termux)** | **Android 7.0 (Nougat) – Android 15+** | ✅ Penuh | Memerlukan **Termux** (disarankan dari F-Droid) + **Termux:API**. Android 10+ wajib mengaktifkan **Lokasi/GPS** untuk scan SSID. |
| **iOS (iPhone/iPad)** | **iOS 14+ (via iSH / a-Shell)** | ⚠️ Terbatas | Termux tidak tersedia di iOS. Tanpa Jailbreak, iOS membatasi akses scan Wi-Fi (`termux-wifi-scaninfo` tidak tersedia), namun fitur **OpenCode AI** & **Ping Gateway** tetap dapat dijalankan. |

---

## 🚀 Cara Instalasi di Termux (Android)

1. **Install Aplikasi Termux & Termux:API**
   - Unduh **Termux** dan **Termux:API** dari **F-Droid** (hindari versi Play Store yang sudah usang).
   - Berikan izin **Lokasi (Location)** pada aplikasi Termux:API di Pengaturan HP.

2. **Install Paket yang Dibutuhkan**
   Buka Termux dan jalankan perintah berikut:
   ```bash
   pkg update && pkg upgrade -y
   pkg install python termux-api -y
   ```

3. **Konfigurasi OpenCode API (Opsional)**
   Jika ingin menggunakan fitur Analisis AI (Menu 3) tanpa memasukkan API Key berulang kali:
   ```bash
   export OPENCODE_API_KEY="masukkan_api_key_anda"
   ```

4. **Jalankan Script**
   ```bash
   python noxora_wsh_lite.py
   ```

---

## 🛠️ Fitur Utama
1. **Multi-Bahasa**: Pilihan bahasa Indonesia, English, 日本語 (Jepang), dan 中文 (China) saat pertama kali dijalankan atau melalui Menu `[5]`.
2. **Daftar Koneksi Wi-Fi (SSID)**: Menampilkan SSID, BSSID, kekuatan sinyal (RSSI), frekuensi, dan tipe keamanan.
3. **Audit Kerentanan Pasif (WPA2/PSK)**: Mengevaluasi tipe enkripsi (Open, WEP, WPA1, WPA2-TKIP/CCMP, WPA3) dan mendeteksi WPS.
4. **OpenCode AI**: Mengirimkan info jaringan ke OpenCode API untuk analisis keamanan jalur Wi-Fi.
5. **Monitor Koneksi & Gateway (Non-Root)**: Menampilkan detail koneksi aktif dan menguji latensi ke IP Gateway / Admin Router.
