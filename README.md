# ColorOS 17 Icon Pack (tidak resmi)

Paket ikon squircle untuk ColorOS 13 (Android 13). Bukan produk OPPO atau Samsung.

Gaya mengacu pada bocoran One UI 9.5 (kesan kaca, ikon gelap). Desain dibuat sendiri. Versi gelap mengikuti mode gelap sistem jika launcher memuat ulang ikon; ini belum diuji di ColorOS.

**Status: belum diuji di perangkat ColorOS.** APK berhasil di-build tidak berarti paket ikonnya diterima ColorOS.

## Pasang
1. Buka tab **Actions**, pilih build terbaru yang hijau, unduh artifact `coloros17-icon-pack-apk`, lalu ekstrak.
2. Pasang `app-bitmap-debug.apk` dan `app-adaptive-debug.apk` (bisa terpasang bersamaan).
3. Ikuti `docs/TESTING.md`.

APK ini bertanda tangan debug yang berbeda tiap build: copot versi lama sebelum memasang yang baru.

## Struktur
| Bagian | Lokasi |
|---|---|
| Aplikasi pendamping (Kotlin, Compose) | `app/src/main/java` |
| Aset ikon bitmap / adaptive | `app/src/bitmap`, `app/src/adaptive` |
| Pemetaan | `app/src/main/res/xml/appfilter.xml` |
| Generator | `tools/generate.py` |
| Paket tema & dokumentasi integrasi | `docs/COLOROS.md` (tidak ada paket `.theme`) |

Nama komponen aplikasi diambil dari appfilter [Lawnicons](https://github.com/LawnchairLauncher/lawnicons) (Apache-2.0). Gambar ikon dibuat sendiri; logo merek tidak disalin.
