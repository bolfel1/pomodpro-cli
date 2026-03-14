# 🍅 Pomodoro Timer

Ein schöner, CLI-basierter Pomodoro-Timer zur Steigerung deiner Produktivität!

## Features

- ✨ Farbige, ansprechende Terminal-Anzeige
- ⏱️ Visueller Fortschrittsbalken
- 🔔 Akustische Benachrichtigungen
- 📊 Session-Tracking und Statistiken
- ⚙️ Vollständig konfigurierbar
- ⏸️ Pause/Resume-Funktion

## Installation

Keine Installation erforderlich! Benötigt nur Python 3.6+

## Verwendung

### Grundlegende Nutzung

```bash
./pomodoro.py
```

Dies startet den Timer mit Standardeinstellungen:
- Arbeitszeit: 25 Minuten
- Kurze Pause: 5 Minuten
- Lange Pause: 15 Minuten
- Zyklen bis lange Pause: 4

### Mit benutzerdefinierten Zeiten

```bash
# Arbeitszeit auf 45 Minuten setzen
./pomodoro.py -w 45

# Alle Zeiten anpassen
./pomodoro.py -w 50 -s 10 -l 30

# Zyklen bis lange Pause ändern
./pomodoro.py -c 3
```

### Optionen

| Option | Beschreibung | Standard |
|--------|--------------|----------|
| `-w, --work` | Arbeitszeit in Minuten | 25 |
| `-s, --short-break` | Kurze Pause in Minuten | 5 |
| `-l, --long-break` | Lange Pause in Minuten | 15 |
| `-c, --cycles` | Anzahl Zyklen bis lange Pause | 4 |
| `-h, --help` | Hilfe anzeigen | - |

### Bedienung während des Timers

- **Ctrl+C**: Timer pausieren
  - **[C]**: Weiter machen
  - **[Q]**: Beenden (speichert Statistiken)

## Beispiele

### Klassischer Pomodoro (25/5/15)
```bash
./pomodoro.py
```

### Intensiv-Modus (50/10/30)
```bash
./pomodoro.py -w 50 -s 10 -l 30
```

### Schnelle Sessions (15/3/10)
```bash
./pomodoro.py -w 15 -s 3 -l 10
```

## Tipps

1. **Bleib fokussiert**: Nutze die Arbeitszeit für eine einzelne Aufgabe
2. **Mach wirklich Pause**: Steh auf, beweg dich in den Pausen
3. **Tracking**: Notiere, wie viele Pomodoros du für Aufgaben brauchst
4. **Anpassung**: Experimentiere mit den Zeiten, um deinen optimalen Rhythmus zu finden

## Statistiken

Der Timer speichert automatisch Statistiken in `~/.pomodoro/stats.json`

## Pomodoro-Technik

Die Pomodoro-Technik wurde von Francesco Cirillo entwickelt und basiert auf:

1. ⏰ Wähle eine Aufgabe
2. ⏱️ Stelle den Timer auf 25 Minuten
3. 💪 Arbeite fokussiert bis der Timer klingelt
4. ☕ Mache eine kurze Pause (5 Min)
5. 🔄 Nach 4 Pomodoros: Lange Pause (15-30 Min)

Viel Erfolg! 🚀
