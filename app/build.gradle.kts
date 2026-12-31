plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
    id("org.jetbrains.kotlin.plugin.compose")
}
android {
    namespace = "com.aqil.coloros17.iconpack"
    compileSdk = 35
    defaultConfig {
        applicationId = "com.aqil.coloros17.iconpack"
        minSdk = 26
        targetSdk = 35
        versionCode = 1
        versionName = "0.1.0"
    }
    // Dua varian untuk membandingkan ukuran di ColorOS; keduanya bisa terpasang bersamaan.
    flavorDimensions += "format"
    productFlavors {
        create("bitmap") {
            dimension = "format"
            resValue("string", "app_name", "ColorOS 17 Icon Pack")
        }
        create("adaptive") {
            dimension = "format"
            applicationIdSuffix = ".adaptive"
            resValue("string", "app_name", "ColorOS 17 Adaptive")
        }
    }
    buildFeatures { compose = true }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions { jvmTarget = "17" }
}
dependencies {
    implementation(platform("androidx.compose:compose-bom:2024.10.01"))
    implementation("androidx.compose.material3:material3")
    implementation("androidx.activity:activity-compose:1.9.3")
}
