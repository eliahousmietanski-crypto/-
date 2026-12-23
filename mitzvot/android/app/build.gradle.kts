import java.time.LocalDate

// Application Android de Louah HaMitsvot : la page, les textes et les polices sont embarqués dans l'APK
// (dossier assets/www, produit par mitzvot/outils/construire_hors_ligne.py) ; aucune connexion n'est nécessaire.
plugins {
    id("com.android.application")
}

val buildDate: String = LocalDate.now().toString()

android {
    namespace = "org.louah.hamitsvot"
    compileSdk = 34

    defaultConfig {
        applicationId = "org.louah.hamitsvot"
        minSdk = 24
        targetSdk = 34
        // Numéro croissant à chaque construction : une nouvelle version s'installe par-dessus l'ancienne.
        versionCode = (System.currentTimeMillis() / 60000L - 29_000_000L).toInt()
        versionName = buildDate
    }

    signingConfigs {
        // Clé fixe rangée dans le dépôt : chaque nouvelle version s'installe sur la précédente,
        // sans désinstaller, donc sans perdre les mitsvot cochées.
        create("louah") {
            storeFile = file("../louah.keystore")
            storePassword = "louahhamitsvot"
            keyAlias = "louah"
            keyPassword = "louahhamitsvot"
        }
    }

    buildTypes {
        release {
            isMinifyEnabled = false
            signingConfig = signingConfigs.getByName("louah")
        }
        debug { signingConfig = signingConfigs.getByName("louah") }
    }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
}

dependencies {
    implementation("androidx.webkit:webkit:1.11.0")
}

// Refuse de construire sans la page embarquée
tasks.named("preBuild") {
    doFirst {
        if (!file("src/main/assets/www/index.html").exists())
            throw GradleException("Lancer d'abord : python3 mitzvot/outils/construire_hors_ligne.py mitzvot/android/app/src/main/assets")
    }
}
