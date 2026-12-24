Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Workflow für die neuen F₂-Lean-Pakete

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`.

**Freigabe:** Justus hat diese neue Workflow-Datei am 24.12.2026 ausdrücklich freigegeben. Die Freigabe gilt nur für die eine Datei unten.

## Lage

Fünf Lean-Pakete liegen in offenen Pull Requests, jeweils mit ihrer Modulliste im eigenen Ordner:

| PR | Ordner | Modulliste |
|---|---|---|
| #2051 | `erkundung/char2-allgemein/lean/paket-sk/` | `paket-sk-module.txt` |
| #2052 | `erkundung/char2-allgemein/lean/paket-f2-arith/` | `paket-f2-arith-module.txt` |
| #2054 | `erkundung/char2-allgemein/lean/paket-a12/` | `paket-a12-module.txt` |
| #2055 | `erkundung/char2-allgemein/lean/paket-f2-induktion/` | `paket-f2-induktion-module.txt` |
| #2057 | `erkundung/char2-allgemein/lean/paket-fano-schutz/` | `paket-fano-schutz-module.txt` |

Kein Workflow baut sie. `erkundung-n2n.yml` baut ältere Pakete, deren Modulliste neben dem Ordner liegt (`…/lean/paket-x-module.txt`). Die neuen Pakete haben die Liste im Ordner selbst.

## Ziel

Schreibe genau eine neue Datei `.github/workflows/erkundung-f2-pakete.yml`. Vorbild ist `erkundung-n2n.yml`. Verwende `.github/scripts/erkundung_pakete.py` unverändert weiter.

Anforderungen:
1. **Matrix** über die fünf Pakete oben, je mit dem Pfad der Modulliste im Paketordner. Ein Kommentar am Kopf sagt, wie man ein weiteres Paket aufnimmt.
2. **Prüfungen wie im Vorbild:**
   - `lake build` genau für die gelisteten Module;
   - Fehlschlag bei einer Meldung „declaration uses 'sorry'“;
   - Fehlschlag bei einer Achse außer propext, Classical.choice und Quot.sound.
   - Nichts wird ins Repo zurückgeschrieben. `lean/`, `lakefile.toml`, `lake-manifest.json` und `lean-toolchain` bleiben unberührt.
3. **Auslöser:**
   - `pull_request` mit Pfaden unter den fünf Paketordnern und der Workflow-Datei selbst;
   - `push` auf `main` mit denselben Pfaden;
   - `workflow_dispatch` mit einem optionalen Eingang `pr` (Nummer eines Pull Requests). Ist `pr` gesetzt, baut der Lauf den Merge-Stand dieses Pull Requests (`refs/pull/<pr>/merge`). So lassen sich die fünf offenen Pull Requests nach dem Merge dieser Datei prüfen, ohne auf ihre Zweige zu pushen.
   - Prüfe den Eingang `pr` als reine Ziffernfolge, bevor er benutzt wird. Setze ihn nie direkt in einen Shell-Befehl ein, sondern übergib ihn über eine Umgebungsvariable.
4. **Fehlt die Modulliste** eines Matrix-Eintrags im gebauten Stand, wird der Eintrag mit einer gut sichtbaren Meldung „übersprungen: Modulliste fehlt“ beendet, nicht als Fehlschlag. Das gilt etwa für den eigenen Pull Request dieses Auftrags, solange die Pakete nicht auf `main` liegen.
5. Hängt ein Paket von einem anderen der fünf ab, stelle die Abhängigkeit über die Modullisten fest und dokumentiere sie im Kopfkommentar. Ändere die Modullisten nicht. Brauchen sie eine Änderung, schreibe das in deinen Bericht.
6. `permissions: contents: read`, `timeout-minutes` wie im Vorbild, `concurrency` je Ref und Paket.

**Nicht ändern:** alle bestehenden Workflows, `.github/scripts/`, `lean/`, die Paketordner, `PROTOKOLL.md`, `CLAUDE.md`. Ist eine Änderung am Skript unvermeidbar, ändere es nicht, sondern beschreibe sie im Bericht.

**Prüfung vor dem Pull Request:** `actionlint` (mit shellcheck) ohne Befund, falls verfügbar; sonst YAML-Prüfung und Durchsicht von Hand. Schreibe das Ergebnis in den Bericht.

## Lieferung

- Die Workflow-Datei.
- Ein kurzer Bericht `erkundung/lean-machbarkeit/opus-workflow-f2-pakete.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Inhalt:
  - was die Datei tut;
  - die Abhängigkeiten zwischen den Paketen;
  - das Ergebnis der Prüfung;
  - wie man nach dem Merge je offenen Pull Request einen Lauf über `workflow_dispatch` mit `pr` startet.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit `opus-workflow-f2-pakete` und enthält keine Ziffern, Zahlwörter oder Urteile.
- Keine Fremdmodelle.
