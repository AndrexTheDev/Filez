# Filez – vektorbasierte Android-Introanimation

Das Repo enthält das Originalvideo als Referenz und eine flache Vektor-Rekonstruktion des Logos als Lottie. Die Animation besteht aus 15 nativen Shape-/Solid-Layern (keine Video-Frames, Bitmaps, Netzwerkzugriffe oder WebView), ist vier Sekunden lang, 24 fps und besitzt eine 720 × 1280 ViewBox. Die Flächen werden zeitversetzt zusammengesetzt; der Download-Pfeil folgt und das fertige Zeichen bleibt stehen.

## Android-Integration

`android-integration/` enthält den direkt in ein Android-App-Modul übernehmbaren Raw-Resource-JSON-Export, Compose-Beispiel und Hintergrundfarbe. Das Compose-Beispiel liegt in `android-integration/FilezIntro.kt`; passe die `package`-Zeile und den Import deiner App-`R`-Klasse an (im Beispiel `com.example.filez.R`). Der Generator aktualisiert sowohl die Root-Datei als auch die Android-Ressource:

```bash
python tools/build_lottie.py
```

Füge in `app/build.gradle.kts` hinzu:

```kotlin
dependencies {
    implementation("com.airbnb.android:lottie-compose:6.6.7")
}
```

Kopiere `android-integration/src/main/res/raw/filez_logo_intro.json` nach `app/src/main/res/raw/filez_logo_intro.json` und die Werte aus `android-integration/src/main/res/values/filez_intro.xml` in die `values`-Ressourcen deiner App. In Compose rufst du `FilezIntro(onFinished = { navController.navigate("home") { popUpTo("intro") { inclusive = true } } })` als einmaliges Startziel auf.

### Verhalten auf unterschiedlichen Android-Handys

- Das Intro verwendet den gesamten verfügbaren Compose-Bereich und `ContentScale.Fit`: Logo und Paket bleiben unverzerrt, auch bei schmalen/länglichen Displays. Freie Fläche bleibt im exakt passenden dunklen Hintergrund, statt die Grafik abzuschneiden.
- `Modifier.fillMaxSize()` passt sich an Fenstergröße, Split-Screen und Rotation an. Es ist keine feste Pixelgröße oder Dichteannahme enthalten.
- Das Symbol sitzt in der Komposition zentriert und bleibt in der Safe-Area gut erkennbar. Für edge-to-edge kann die Activity die Systemleisten transparent über demselben dunklen Hintergrund zeichnen; Systemleisten nicht mit dem Logo überdecken.
- Die Lottie-Datei wird lokal als `res/raw` geladen. Der Navigations-Callback wird nach dem einmaligen Abspielen ausgelöst. Bei einem Ladefehler wird sofort weiter navigiert; bei ungewöhnlich langem Animationslauf greift ein 8-Sekunden-Fallback.
- Das Logo ist dekorativ; der Compose-Container hat eine kurze TalkBack-Beschreibung. Nach dem Callback sollte der Fokus auf dem Inhalt des Hauptbildschirms liegen.
- Für den echten Android-12+-System-Splash `androidx.core:core-splashscreen` mit statischem Icon/Monochrom-Icon verwenden. Danach das viersekündige Lottie nur zeigen, wenn ein längeres Branding-Intro gewünscht ist; bei häufigem App-Start kann es übersprungen oder verkürzt werden.

## Quelldateien und Prüfung

- `filez-logo-intro.json`: Haupt-Lottie-Artefakt.
- `android-integration/src/main/res/raw/filez_logo_intro.json`: Android-Resource-Kopie, vom Generator synchron gehalten.
- `android-integration/FilezIntro.kt`: responsive Jetpack-Compose-Einbindung.
- `logo-intro.svg`: unabhängige Browser-Vorschau.
- `tools/build_lottie.py`: reproduzierbarer JSON-Generator ohne Python-Abhängigkeiten.

Das Markenzeichen wurde anhand des Videos flach als Vektor nachgebildet; die räumlichen Licht- und Kamerabewegungen der 3D-Videoaufnahme sind bewusst nicht simuliert. Für echte Geräte-/Compose-Tests muss die Integration in ein Android-Projekt mit SDK und Gradle erfolgen; in diesem Repository ist kein vollständiges Android-App-Projekt enthalten.
