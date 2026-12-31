# Integrasi ColorOS 13: apa yang diketahui

## Ada bukti (dari pihak lain, bukan uji kita)
- Listing Play Store [Glassify](https://play.google.com/store/apps/details?id=com.mahmoudzadah.app.glassifypro) menyatakan paket APK mereka diterapkan langsung dari pengaturan ColorOS.
- Komunitas OPPO menyebut ColorOS 12/13 mendukung paket ikon pihak ketiga.

## Belum diketahui
- Intent filter mana yang dibaca ColorOS 13. Manifest mendeklarasikan format umum (ADW, Nova, GO, Apex, dll.) plus nama `oppo`/`oplus` yang dipakai proyek pihak ketiga dan tidak terdokumentasi resmi.
- Apakah ColorOS membaca `iconback`, `iconmask`, `scale` untuk aplikasi tanpa ikon khusus.
- Ukuran render bitmap dibanding adaptive pada slider maksimum. Karena itu ada dua varian.
- OPPO tidak menerbitkan spesifikasi publik untuk hal di atas yang kami temukan.

## Format .theme
Format Theme Store OPPO bersifat proprietary dan tidak dipakai di sini.
