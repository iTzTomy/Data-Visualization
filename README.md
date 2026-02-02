# OECD Wirtschafts-Dashboard

## Projektübersicht

Ein interaktives Dashboard zur Visualisierung von OECD-Wirtschaftsindikatoren. Das Projekt kombiniert ein Flask REST-API Backend mit einem Streamlit Frontend.

**Kurs:** Datenvisualisierung (11. Übungszettel)  
**Team-Mitglieder:**
- Rifat Abdur Rob (5569970)
- Tomy Duong (5574757)
- Lennard Scholz (5595162)
- Hristo Popovski (5576331)

---

## Datenquellen

Alle Datensätze stammen von der OECD:

1. **Income distribution database.csv** - Gini-Koeffizienten zur Messung der Einkommensungleichheit
2. **Enrolment rate by age.csv** - Bildungseinschreibungsstatistiken nach Altersgruppen
3. **NAAG Chapter 2 Income.csv** - Einkommenswachstum und BIP-bezogene Metriken
4. **International migration database.csv** - Migrationsströme nach Land und Jahr

---

## Installation

### Voraussetzungen
- Python 3.8 oder höher

### Bibliotheken installieren

```bash
pip install flask pandas streamlit requests plotly
```

---

## Anwendung starten

### Schritt 1: Flask API Backend starten

```bash
python app.py
```

Die API startet auf `http://127.0.0.1:5000`

### Schritt 2: Streamlit Dashboard starten

In einem zweiten Terminal:

```bash
streamlit run dashboard.py
```

Das Dashboard öffnet sich automatisch unter `http://localhost:8501`

---

## API-Endpunkte

**Basis-URL:** `http://127.0.0.1:5000`

| Endpunkt | Parameter | Beschreibung |
|----------|-----------|--------------|
| `/countries` | Keine | Liste aller verfügbaren Ländercodes |
| `/gini` | `country`, `year` (optional) | Gini-Koeffizienten-Daten |
| `/enrollment` | `country` (optional) | Einschulungsraten nach Alter |
| `/income_growth` | `country`, `year` (optional) | Einkommenswachstumsdaten |
| `/migration` | `country`, `year` (optional) | Migrationszustromsdaten |

---

## Dashboard-Funktionen

- **Länderauswahl:** Vergleich von bis zu 2 Ländern
- **Interaktive Weltkarte:** Visualisierung von Migrationsströmen mit Jahres-Slider
- **Einkommensungleichheit:** Gini-Koeffizienten als Linien- oder Balkendiagramm
- **Einkommenswachstum:** Reale Wachstumsraten als Linien- oder Balkendiagramm
- **Einschulungsraten:** Darstellung nach Altersgruppen als Balken- oder Kreisdiagramm
- **Zeitbereichsfilter:** Anpassbare Zeiträume für alle Visualisierungen

---

## Fehlerbehebung

**API startet nicht:**
- Stellen Sie sicher, dass alle 4 CSV-Dateien im selben Verzeichnis wie `app.py` liegen

**Dashboard-Verbindungsfehler:**
- Überprüfen Sie, ob die Flask API auf Port 5000 läuft
- Stellen Sie sicher, dass `API_BASE = "http://127.0.0.1:5000"` in dashboard.py steht

**Fehlende Daten:**
- Nicht alle Länder haben Daten für alle Jahre
- Versuchen Sie verschiedene Zeitbereiche

---
## Wichtigste Verbesserungen (nach Peer-Feedback)

- Vollständige Ländernamen statt nur ISO-Codes (z. B. CHE => Switzerland)
- Konsistente Reihenfolge: Sidebar-Checkboxen = Visualisierungs-Reihenfolge (Migration => Gini => Growth => Enrollment)
- Chronologische Sortierung der Altersgruppen in Pie-Charts (Under 3 => 3-5 => … => 25-29)
- Weltkarte + Zeit-Slider nur sichtbar, wenn Migration-Kategorie aktiviert

---

**Zuletzt aktualisiert:** 02. Februar 2026