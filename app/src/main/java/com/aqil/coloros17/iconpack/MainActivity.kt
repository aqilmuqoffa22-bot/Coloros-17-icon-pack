package com.aqil.coloros17.iconpack

import android.content.Intent
import android.os.Build
import android.os.Bundle
import android.provider.Settings
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.compose.foundation.Image
import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.material3.Card
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Text
import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import org.json.JSONArray

private data class Supported(val iconRes: Int, val label: String, val packages: List<String>)

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            MaterialTheme(if (isSystemInDarkTheme()) darkColorScheme() else lightColorScheme()) {
                Home(loadSupported(), ::openSettings)
            }
        }
    }

    private fun loadSupported(): List<Supported> {
        val array = JSONArray(assets.open("supported.json").bufferedReader().use { it.readText() })
        return List(array.length()) { i ->
            val item = array.getJSONObject(i)
            val packages = item.getJSONArray("packages")
            Supported(
                resources.getIdentifier(item.getString("icon"), "drawable", this.packageName),
                item.getString("label"),
                List(packages.length()) { packages.getString(it) },
            )
        }
    }

    private fun openSettings() = startActivity(Intent(Settings.ACTION_SETTINGS))
}

@Composable
private fun Home(apps: List<Supported>, onOpenSettings: () -> Unit) {
    val appName = LocalContext.current.getString(R.string.app_name)
    Scaffold { insets ->
        LazyColumn(
            Modifier.padding(insets),
            contentPadding = PaddingValues(20.dp),
            verticalArrangement = Arrangement.spacedBy(12.dp),
        ) {
            item {
                Column(Modifier.fillMaxWidth(), horizontalAlignment = Alignment.CenterHorizontally) {
                    Image(painterResource(R.drawable.logo), null, Modifier.size(96.dp))
                    Spacer(Modifier.height(12.dp))
                    Text(appName, style = MaterialTheme.typography.headlineSmall, fontWeight = FontWeight.Bold)
                    Text("Paket ikon tidak resmi, bukan produk OPPO")
                }
            }
            item {
                val preview = remember(apps) { apps.take(10).chunked(5) }
                Column(verticalArrangement = Arrangement.spacedBy(12.dp)) {
                    preview.forEach { row ->
                        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
                            row.forEach { Image(painterResource(it.iconRes), it.label, Modifier.size(56.dp)) }
                        }
                    }
                }
            }
            item {
                InfoCard(
                    "Kompatibilitas",
                    "Target: ColorOS 13 (Android 13). Belum terverifikasi di perangkat asli.\n" +
                        "Perangkat ini: ${Build.MANUFACTURER} ${Build.MODEL}, Android ${Build.VERSION.RELEASE}.",
                )
            }
            item {
                InfoCard(
                    "Cara menerapkan",
                    "1. Buka Pengaturan, cari menu Ikon (Wallpaper & gaya).\n" +
                        "2. Pilih $appName, lalu Terapkan.\n" +
                        "3. Atur ukuran ikon dengan slider bawaan ColorOS.\n" +
                        "Jika tidak muncul di daftar, paket ini belum dikenali ColorOS Anda.",
                )
            }
            item { OutlinedButton(onOpenSettings, Modifier.fillMaxWidth()) { Text("Buka Pengaturan") } }
            item { Text("Aplikasi dengan ikon khusus", style = MaterialTheme.typography.titleMedium) }
            items(apps) { app ->
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Image(painterResource(app.iconRes), null, Modifier.size(44.dp))
                    Spacer(Modifier.width(14.dp))
                    Column {
                        Text(app.label)
                        Text(app.packages.joinToString(), style = MaterialTheme.typography.bodySmall)
                    }
                }
            }
        }
    }
}

@Composable
private fun InfoCard(title: String, body: String) {
    Card(Modifier.fillMaxWidth()) {
        Column(Modifier.padding(16.dp)) {
            Text(title, fontWeight = FontWeight.Bold)
            Spacer(Modifier.height(6.dp))
            Text(body)
        }
    }
}
