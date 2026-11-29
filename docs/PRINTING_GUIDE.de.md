# 🖨️ Druckanleitung - BinderPokedex Gen 1

## Wichtig: Druckeinstellungen

Die PDF **MUSS exakt zu 100%** ohne Skalierung gedruckt werden, damit die Kartengröße (63.5 × 88.9 mm) korrekt passt!

---

## 📋 Schritt-für-Schritt Anleitung

### Schritt 1: PDF öffnen
- Öffne die Datei `BinderPokedex_Gen1.pdf` mit deinem PDF-Viewer
- Empfohlen: Adobe Acrobat Reader, Preview (macOS), oder System-Standard

### Schritt 2: Druckdialog öffnen
- **Windows:** Ctrl + P
- **Mac:** Cmd + P
- **Linux:** Ctrl + P

### Schritt 3: Druckeinstellungen konfigurieren

#### **KRITISCH - Skalierung:**
```
Skalierung: 100% (KEINE Anpassung!)
           oder "Tatsächliche Größe"
           oder "None"
```

**Wichtig:** Nicht "An Seite anpassen", nicht "Auf A4 verkleinern", nicht "Zoom"!

#### **Papierformat:**
```
Papierformat: A4 (210 × 297 mm)
```

#### **Ränder/Margins:**
```
Ränder: Minimal/Standard (randlos nicht erforderlich)
```

#### **Farbe:**
```
Farbmodus: Farbe (Color/RGB)
Qualität:  Hoch / Best
```

#### **Papiertyp (empfohlen):**
```
Papiertyp: Normales Papier
           oder Glossy/Seidenmatt (für bessere Bildqualität)
Gewicht:   80-90 g/m² (Standard)
           oder höher für stabilere Karten
```

---

## 🖥️ Spezifische Anleitung nach Software

### Adobe Acrobat Reader (Windows/Mac/Linux)
1. **Datei** → **Drucken** (Ctrl/Cmd + P)
2. Unter **"Seite einrichten"** oder **"Mehr Einstellungen"**:
   - ✅ **"Tatsächliche Größe"** aktivieren (oder Skalierung auf 100%)
3. Unter **"Papier"**:
   - ✅ Papierformat: **A4**
   - ✅ Ausrichtung: **Hochformat (Portrait)**
4. Drucker wählen
5. **Drucken**

### macOS Preview
1. **Datei** → **Drucken** (Cmd + P)
2. Unter **"Papiereinstellungen"**:
   - Papierformat: **A4**
3. Unter **"Papierbehandlung"** oder **"Layout"**:
   - Skalierung: **100%** (nicht "Automatisch skalieren")
4. **Drucken**

### Windows Print Dialog
1. **Datei** → **Drucken** (Ctrl + P)
2. **"Weitere Optionen"** oder **"Erweiterte Einstellungen"** öffnen
3. Skalierung: **"Keine"** oder **"100%"**
4. Papierformat: **A4**
6. **Drucken**

---

## ⚙️ Drucker-Empfehlungen

### Ideal für dieses Projekt:
- **Tintenstrahldrucker** mit Farbausgabe
- **Merkmale:** A4-Druck, randlose Optionen, Qualitätsdruck
- **Beispiele:** Epson EcoTank, Canon Pixma, HP Envy

### Nicht empfohlen:
- ❌ Schwarzweiß-Drucker (Bilder verlieren Farbe)
- ❌ Alte Drucker ohne moderne Skalierungsoptionen
- ❌ Drucker mit mangelnder A4-Unterstützung

### Druckerei-Option:
- Für professionelle Qualität: PDF zu einer lokalen Druckerei bringen
- Einstellung: 100% Größe, Farbdruck, A4 Papier

---

## ✂️ Nach dem Drucken: Ausschneiden

### A4-Papierkanten als Schnittkanten nutzen

Das Druckraster `--cut-layout paper-edge` ist für Einleger und in Karten
aufgeteilte Poster verfügbar. Es nutzt bei **A4, Hochformat und 100 %** die
Papierkanten links, rechts und oben. Schneide senkrecht bei **70 und 140 mm**
von links. Schneide waagerecht bei **94, 188 und 282 mm** von oben.
Der letzte Schnitt trennt unten einen Papierstreifen von **15 mm** ab.
Die feinen hellgrauen Schnittlinien sind durchgehend bis zum Blattrand
angelegt. Die senkrechten Linien führen durch den unteren Reststreifen.

Die Stücke messen **70 × 94 mm**. Das Raster zentriert jedes Motiv mit
**5 mm Weißraum an jeder Seite** und verkleinert es proportional auf
**60 × 84 mm**. Zwischen zwei Motiven liegen **10 mm**, mit der Schnittlinie
genau in der Mitte. Ein Testdruck zeigt, ob die Zuschnitte in deine
Bindertaschen passen. Für Zuschnitte im exakten Kartenmaß von
**63,5 × 88,9 mm** verwende das Standardlayout und schneide entlang der
Motivkanten.

Für Einleger ergänzt du `--cut-layout paper-edge` beim Aufruf von
`generate_pdf`. Für ein eigenständiges Poster etwa:

```bash
python -m scripts.pdf.generate_artwork_pdf --scope enton-sammlung --language de --poster-page-mode cards --cut-layout paper-edge
```

### A4-Druckfläche mit aneinanderliegenden Motiven nutzen

Das Druckraster `--cut-layout print-area` legt die Motive ohne Zwischenraum
aneinander und behält ihre Proportionen bei. Ein volles Raster misst bei
100 % ungefähr **200,5 × 280,7 mm**. Pro Feld ergeben sich
**66,83 × 93,57 mm**. Schneide das Raster an den vier hellgrauen Außenlinien
aus und trenne die Motive an den inneren Linien. Ein Testdruck zeigt,
ob der bedruckbare Bereich deines Druckers das Raster vollständig abdeckt.

### Extended Artwork Pages

[Erzeuge das separate Schnitt-PDF](USAGE.de.md#eigenständige-artwork-pdfs) und
drucke es auf **A4 im Hochformat bei 100 % / Tatsächliche Größe**. Schneide die
acht Einleger entlang der Eckmarkierungen aus. Jeder Einleger misst
**63,5 × 88,9 mm**. Sortiere sie in derselben 3×3-Anordnung wie auf dem PDF
ein. Die Originalkarte kommt ins mittlere Fach.

### Lokale 2×2-Poster auf einer A4-Seite

Ein mit `standard_2x2` erzeugtes Motiv liegt in den vier Feldern links oben:
Titel links oben, Infobox rechts oben und zwei Pokémon darunter. Die rechte
Spalte und die untere Reihe des üblichen 3×3-A4-Druckrasters bleiben leer. Die
vier Poster-Karten werden weiterhin bei **100 % / Tatsächliche Größe** gedruckt
und anschließend gemeinsam in eine 2×2-Binderseite einsortiert.

### Lokale 4×3-Poster auf zwei A4-Seiten

Ein mit dem Custom-Layout `wide_4x3` erzeugtes Motiv wird nicht verkleinert.
Die PDF verteilt seine zwölf Ausschnitte spaltenweise auf zwei Blätter:

- Seite 1 enthält die linken drei Artwork-Spalten als vollständiges 3×3-Raster.
- Seite 2 enthält die vierte Artwork-Spalte senkrecht in der ersten Spalte.
- Die übrigen sechs Felder der zweiten Seite bleiben leer; die Schnittlinien
  bleiben als Orientierung sichtbar.

Beim Auslegen kommt Seite 2 rechts neben Seite 1. Das Artwork ist dadurch auf
Seite 1 bereits korrekt angeordnet und wird rechts nur um die vierte Spalte
ergänzt.

Beide Seiten ebenfalls mit **100 % / Tatsächliche Größe** auf A4 drucken. Der
Modus `full-page` ist für ein zusammenhängendes 4×3-Blatt nicht A4-tauglich und
benötigt A3 im Querformat.

### Was du brauchst:
- ✂️ Scharfe Schere oder Cutter-Messer
- 📏 Lineal (optional, für präzise Schnitte)
- 🛑 Schneidunterlage (optional, für Sicherheit)

### Anleitung:
1. **Schnittkanten wählen**
   - Die gestrichelten Linien mittig im 5-mm-Zwischenraum ergeben Zuschnitte mit weißem Rahmen.
   - Für **63,5 × 88,9 mm** schneide entlang der Motivkanten.

2. **Schneidtechnik:**
   - Option A: Mit der Schere entlang der gestrichelten Linien schneiden
   - Option B: Mit Cutter-Messer und Lineal für präzisere Ergebnisse
   - Tipp: Erst vertikal schneiden, dann horizontal

3. **Reihenfolge (empfohlen):**
   - Erst die Linien zwischen den Spalten schneiden (vertikal)
   - Dann die Linien zwischen den Zeilen schneiden (horizontal)
   - Dann die einzelnen Karten aus den Reihen schneiden

4. **Qualitätskontrolle:**
   - Überprüfe, dass alle Kanten gerade sind
   - Beschädigte Kanten können mit der Schere nachbearbeitet werden

---

## 📐 Größenprüfung

Ein Zuschnitt entlang der Motivkanten hat diese Maße:

```
┌─────────────────────┐
│                     │
│   63.5 mm Breite    │
│                     │
│ 88.9 mm             │
│ Höhe                │
│                     │
└─────────────────────┘
```

**Test:** Karte sollte perfekt in eine Standard-TCG-Bindertasche passen!

---

## 🎨 Papierqualität & Optionen

### Standard (80g/m² Normalpapier)
- ✅ Günstig
- ✅ Ausreichend für Binder
- ⚠️ Kann leicht durchscheinen bei sehr hellem Licht

### Empfohlen (90-120g/m² Matt/Seidenmatt)
- ✅ Bessere Stabilität
- ✅ Karten fühlen sich hochwertiger an
- ✅ Besserer Glanz der Pokemon-Bilder
- ⚠️ Etwas teurer

### Premium (Glossy/Photo-Papier)
- ✅ Professionelle Qualität
- ✅ Bilder wirken sehr lebhaft
- ✅ Sehr stabil
- ⚠️ Kann spiegeln / blenden bei Licht
- ⚠️ Teurer

---

## ❌ Häufige Fehler vermeiden

| Fehler | Problem | Lösung |
|--------|---------|--------|
| Skalierung nicht 100% | Karten zu groß/klein | Druckdialog prüfen, Skalierung auf 100% setzen |
| Mit Seitenrändern drucken | Bilder abgeschnitten | Skalierung auf 100% prüfen; minimale Standardränder reichen |
| Schwarzweiß-Modus | Keine Farben | Farbmodus/Farbe in den Druckoptionen auswählen |
| Falsches Papierformat | Schnittlinien falsch | Papierformat auf A4 prüfen |
| Zu schnell ausschneiden | Krumme Schnitte | Langsam und präzise schneiden, evtl. Lineal nutzen |

---

## 💡 Tipps & Tricks

✅ **Vor dem Druck:**
- Druckvorschau prüfen (Print Preview)
- Auf einem Testblatt testen, falls möglich
- Drucker-Kalibrierung überprüfen

✅ **Beim Druck:**
- Genug Papier nachlegen (17 Seiten!)
- Drucker während des Drucks nicht unterbrechen
- Tinte/Toner Level überprüfen

✅ **Nach dem Druck:**
- Karten vor dem Ausschneiden kurz trocknen lassen
- In einer ebenen Fläche lagern (nicht rollen!)
- An einem kühlen, trockenen Ort aufbewahrt

✅ **Zum Ausschneiden:**
- Mit einem scharfen Werkzeug arbeiten (stumpfe Scheren machen raue Kanten)
- Mit der geraden Kante (gestrichelte Linie) anfangen
- Langsam und konzentriert arbeiten

---

## 📞 Häufig gestellte Fragen (FAQ)

**F: Kann ich in Schwarzweiß drucken?**  
A: Technisch ja, aber nicht empfohlen. Die Pokemon-Bilder verlieren ihre Farbe und wirken langweilig.

**F: Muss der Drucker randlos drucken können?**  
A: Ideal ja, aber nicht zwingend. Wenn nicht: Minimale Ränder einstellen.

**F: Welches Papier ist am besten?**  
A: 90g/m² Matt/Seidenmatt ist der beste Kompromiss zwischen Qualität und Kosten.

**F: Wie lange dauert das Ausschneiden?**  
A: Für 151 Karten ca. 1-2 Stunden mit der Schere, schneller mit Cutter-Messer und Lineal.

**F: Können die Karten beschädigt werden?**  
A: Nur wenn zu grob ausgeschnitten. Mit ruhiger Hand und scharfem Werkzeug kein Problem.

**F: Passen die Karten wirklich in die Bindertaschen?**  
A: Das Motiv misst **63,5 × 88,9 mm**. Wenn du den weißen Rahmen stehen lässt, prüfe die Größe deiner Bindertasche mit einem Testzuschnitt.

---

**Viel Spaß beim Drucken und Ausschneiden! 🎴✂️**

*Letzter Update: 18. Januar 2026*
