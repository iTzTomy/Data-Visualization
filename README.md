# OECD Wirtschafts-Dashboard

## 📊 Projektübersicht

Ein interaktives Datenvisualisierungs-Dashboard zur Erkundung von Wirtschaftsindikatoren aus OECD-Datensätzen. Dieses Projekt kombiniert ein Flask REST-API Backend mit einem Streamlit Frontend, um dynamische Visualisierungen von Einkommensungleichheit, Einkommenswachstum, Einschulungsraten und Migrationsdaten bereitzustellen.

**Kurs:** Datenvisualisierung (11. Übungszettel)  
**Team-Mitglieder:**
- Rifat Abdur Rob (5569970)
- Tomy Duong (5574757)
- Lennard Scholz (5595162)
- Hristo Popovski (5576331)

---

## 🗂️ Datenquellen

Alle Datensätze stammen von der **OECD (Organisation für wirtschaftliche Zusammenarbeit und Entwicklung)**:

1. **Einkommensverteilungs-Datenbank** (`Income distribution database.csv`)
   - Enthält Gini-Koeffizienten zur Messung der Einkommensungleichheit
   - Quelle: OECD Income Distribution Database
   - Metriken: Gini-Index-Werte nach Land und Jahr

2. **Einschulungsrate nach Alter** (`Enrolment rate by age.csv`)
   - Bildungseinschreibungsstatistiken segmentiert nach Altersgruppen
   - Quelle: OECD Education Statistics
   - Altersgruppen: Unter 3, 3-5, 6-14, 15-19, 20-24, 25-29

3. **Volkswirtschaftliche Gesamtrechnungen - Einkommen** (`NAAG Chapter 2 Income.csv`)
   - Einkommenswachstum und BIP-bezogene Metriken
   - Quelle: OECD National Accounts Statistics
   - Metriken: Reale Wachstumsraten der Haushaltseinkommen

4. **Internationale Migrationsdatenbank** (`International migration database.csv`)
   - Migrationszuströme nach Land und Jahr
   - Quelle: OECD International Migration Database
   - Metriken: Zuflüsse ausländischer Bevölkerung

---

## 🏗️ Projektstruktur

```
.
├── app.py                                    # Flask REST-API Backend
├── dashboard.py                              # Streamlit Frontend-Anwendung
├── README.md                                 # Diese Datei
├── Income distribution database.csv          # Gini-Koeffizienten-Daten
├── Enrolment rate by age.csv                # Bildungseinschreibungsdaten
├── NAAG Chapter 2 Income.csv                # Einkommenswachstumsdaten
└── International migration database.csv      # Migrationsdaten
```

---

## 🚀 Installation & Einrichtung

### Voraussetzungen

- Python 3.8 oder höher
- pip Paketmanager

### Erforderliche Bibliotheken

Installieren Sie die Abhängigkeiten mit pip:

```bash
pip install flask pandas streamlit requests plotly
```

Oder erstellen Sie eine `requirements.txt`:

```
flask>=2.0.0
pandas>=1.3.0
streamlit>=1.20.0
requests>=2.26.0
plotly>=5.0.0
```

Dann installieren:

```bash
pip install -r requirements.txt
```

---

## 🖥️ Anwendung starten

### Schritt 1: Flask API Backend starten

Öffnen Sie ein Terminal und führen Sie aus:

```bash
python app.py
```

Die API startet auf `http://127.0.0.1:5000`

Sie sollten sehen:
```
Starting Flask API on http://127.0.0.1:5000
```

### Schritt 2: Streamlit Dashboard starten

Öffnen Sie ein **zweites Terminal** und führen Sie aus:

```bash
streamlit run dashboard.py
```

Das Dashboard öffnet sich automatisch in Ihrem Browser unter `http://localhost:8501`

---

## 📡 API-Endpunkte

### Basis-URL: `http://127.0.0.1:5000`

| Endpunkt | Methode | Parameter | Beschreibung |
|----------|---------|-----------|--------------|
| `/countries` | GET | Keine | Gibt Liste aller verfügbaren Ländercodes zurück |
| `/gini` | GET | `country` (optional), `year` (optional) | Gibt Gini-Koeffizienten-Daten zurück |
| `/enrollment` | GET | `country` (optional) | Gibt Einschulungsraten nach Alter zurück |
| `/income_growth` | GET | `country` (optional), `year` (optional) | Gibt Einkommenswachstumsdaten zurück |
| `/migration` | GET | `country` (optional), `year` (optional) | Gibt Migrationszustromsdaten zurück |

### Beispiel API-Aufrufe

```bash
# Alle Länder abrufen
curl http://127.0.0.1:5000/countries

# Gini-Daten für Deutschland abrufen
curl http://127.0.0.1:5000/gini?country=DEU

# Einschulungsdaten für USA abrufen
curl http://127.0.0.1:5000/enrollment?country=USA

# Migrationsdaten für 2023 abrufen
curl http://127.0.0.1:5000/migration?year=2023
```

---

## 🎨 Dashboard-Funktionen

### 1. Länderauswahl
- Auswahl von bis zu 2 Ländern zum Vergleich
- Dropdown mit Ländercodes und vollständigen Namen
- Länder: Österreich, Belgien, Kanada, Deutschland, Frankreich, UK, Italien, USA und mehr

### 2. Interaktive Weltkarte
- Visualisiert Migrationszuströme global
- Farbcodiert nach Migrationsvolumen
- Einstellbarer Jahres-Slider (2012-2023)
- Hebt ausgewählte Länder hervor

### 3. Einkommensungleichheit (Gini-Koeffizient)
- **Visualisierungsoptionen:**
  - Liniendiagramm
  - Balkendiagramm
- Zeitbereichs-Slider (2000-2024)
- Vergleich von Trends über Länder hinweg

### 4. Einkommenswachstum
- **Visualisierungsoptionen:**
  - Liniendiagramm
  - Balkendiagramm
- Zeigt reale Wachstumsraten der Haushaltseinkommen
- Zeitbereichs-Slider für Trendanalyse

### 5. Einschulungsrate nach Alter
- **Visualisierungsoptionen:**
  - Balkendiagramm (gruppiert)
  - Kreisdiagramm
- Altersgruppen: Unter 3, 3-5, 6-14, 15-19, 20-24, 25-29
- Nebeneinander-Vergleich für 2 Länder (Kreisdiagramm-Modus)

### 6. Anpassungsoptionen
- Kategorien ein-/ausschalten via Checkboxen
- Mehrere Visualisierungsstile pro Kategorie
- Einstellbare Zeitbereiche
- Responsive Layout

---

## 🔧 Technische Umsetzung

### Backend (Flask API)

**Hauptmerkmale:**
- RESTful API-Design
- Pandas für Datenverarbeitung
- Fehlerbehandlung für fehlende Daten
- Numerische Typkonvertierung für Zuverlässigkeit
- Groß-/Kleinschreibung-unabhängiger Ländercode-Abgleich

**Datenverarbeitung:**
```python
# Typ-Bereinigung
df['TIME_PERIOD'] = pd.to_numeric(df['TIME_PERIOD'], errors='coerce')
df['OBS_VALUE'] = pd.to_numeric(df['OBS_VALUE'], errors='coerce')

# Filtern und Bereinigen
df.dropna(subset=['OBS_VALUE'])
```

### Frontend (Streamlit)

**Hauptmerkmale:**
- Interaktive Widgets (Slider, Dropdowns, Checkboxen)
- Plotly für dynamische Visualisierungen
- Caching mit `@st.cache_data` für Performance
- Responsive Spaltenlayouts
- Benutzerdefinierte Farbschemata für dunkles Theme

**Visualisierungstechnologien:**
- **Plotly Express:** Linien-, Balken-, Kreisdiagramme
- **Plotly Choropleth:** Interaktive Weltkarte
- **Streamlit Columns:** Nebeneinander-Vergleiche

---

## 📊 Datenfelder

### Gemeinsame Felder in allen Datensätzen

| Feld | Beschreibung |
|------|--------------|
| `REF_AREA` | ISO 3-Buchstaben Ländercode (z.B. DEU, USA) |
| `TIME_PERIOD` | Jahr der Beobachtung |
| `OBS_VALUE` | Beobachteter Wert (metrik-spezifisch) |

### Datensatz-spezifische Felder

**Einschulungsdaten:**
- `AGE`: Altersgruppencode (z.B. Y6T14 = 6-14 Jahre)
- `EDUCATION_LEV`: Bildungsniveau (_T = Gesamt)

**Migrationsdaten:**
- Zuströme gemessen in Tausenden Personen

---

## 🐛 Fehlerbehebung

### API startet nicht
**Problem:** CSV-Dateien nicht gefunden  
**Lösung:** Stellen Sie sicher, dass alle 4 CSV-Dateien im selben Verzeichnis wie `app.py` liegen

### Dashboard-Verbindungsfehler
**Problem:** "Keine Länder verfügbar" oder Verbindungs-Timeout  
**Lösung:** 
1. Überprüfen Sie, ob die Flask API auf Port 5000 läuft
2. Firewall-Einstellungen prüfen
3. Stellen Sie sicher, dass `API_BASE = "http://127.0.0.1:5000"` in dashboard.py steht

### Fehlende Daten
**Problem:** "Keine Daten gefunden" Meldungen  
**Lösung:** 
- Nicht alle Länder haben Daten für alle Jahre
- Versuchen Sie verschiedene Zeitbereiche
- Prüfen Sie, ob das Land im `/countries` Endpunkt existiert

### Visualisierung wird nicht angezeigt
**Problem:** Leere Diagramme  
**Lösung:**
1. Aktivieren Sie die Kategorie-Checkbox in der Seitenleiste
2. Wählen Sie mindestens ein Land aus
3. Passen Sie den Zeitbereich an die Datenverfügbarkeit an

---

## 📝 Änderungsprotokoll

### Version 1.0 (Januar 2026)
- ✅ Erstveröffentlichung
- ✅ Flask REST-API mit 5 Endpunkten
- ✅ Streamlit Dashboard mit 4 Visualisierungskategorien
- ✅ Interaktive Weltkarte für Migrationsdaten
- ✅ Ländervergleich (bis zu 2 Länder)
- ✅ Mehrere Visualisierungsstile (Linien-, Balken-, Kreisdiagramme)
- ✅ Zeitbereichsfilterung
- ✅ Optimierung für dunkles Theme

### Aktuelle Updates
- ✅ "Balkendiagramm (Gestapelt)" durch "Kreisdiagramm" für Einschulungsvisualisierung ersetzt
- ✅ Nebeneinander-Kreisdiagramm-Vergleich für 2 Länder hinzugefügt
- ✅ Verbesserte Altersgruppenbeschriftung und -sortierung
- ✅ Erweiterte Fehlerbehandlung und Benutzerfeedback

---

## 🎯 Zukünftige Erweiterungen

Potenzielle Funktionen für zukünftige Versionen:

- [ ] Export von Daten nach CSV/Excel
- [ ] Weitere OECD-Länder hinzufügen
- [ ] Zusätzliche Datensätze einbinden (Arbeitslosigkeit, Gesundheit, etc.)
- [ ] Mehrjahres-Vergleichsanimationen
- [ ] Statistische Analyse-Tools (Korrelation, Trends)
- [ ] Benutzerdefinierte Ländergruppen
- [ ] PDF-Berichtserstellung
- [ ] Datenbank-Backend für größere Datensätze
- [ ] Authentifizierung für Datenaktualisierungen

---

## 📄 Lizenz

Dieses Projekt wurde für Bildungszwecke als Teil einer universitären Studienleistung erstellt.

**Datenlizenz:** Alle OECD-Daten unterliegen den OECD-Nutzungsbedingungen  
**Code-Lizenz:** Verfügbar für Bildungszwecke

---

## 🙏 Danksagungen

- **OECD** für die Bereitstellung umfassender Wirtschaftsdatensätze
- **Plotly** für leistungsstarke Visualisierungsbibliotheken
- **Streamlit** für schnelle Dashboard-Entwicklung
- **Flask** für leichtgewichtiges API-Framework
- Dozenten und wissenschaftliche Mitarbeiter für die Unterstützung

---

## 📧 Kontakt

Für Fragen oder Probleme bezüglich dieses Projekts kontaktieren Sie bitte die oben aufgeführten Team-Mitglieder.

**Universität:** [Name Ihrer Universität]  
**Kurs:** Datenvisualisierung  
**Semester:** Wintersemester 2025/2026

---

**Zuletzt aktualisiert:** 26. Januar 2026