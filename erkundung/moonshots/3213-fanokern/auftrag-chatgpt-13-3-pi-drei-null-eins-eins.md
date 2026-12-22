Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 13.3, π′ = 3, Rest des Nebentupels (0,1,1)

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei, Programme mit `run.sh` und Ausgabe als ZIP.

## Lage

Alle Dateien liegen unter `erkundung/moonshots/3213-fanokern/`. Nach deinen Berichten, die nicht gegengelesen sind, gilt:
- `chatgpt-13-3-pi-drei-eins-eins-eins.md`: Das Nebentupel (1,1,1) ist leer.
- `chatgpt-13-3-pi-drei-nebentupel.md`: Von (0,1,1), also u = 0, bleiben 66 Zeilen und 149 Breitensignaturen, alle mit β = w = (6,8,8) bis auf Farben. Davon:
  - 24 lokale Modelle mit gemeinsamem Bildbudget, jedes nur mit j ≤ 12 (§8, `final/final-0.jsonl`, `pencilout/contract-0.jsonl`, `final/jointbudget.txt`);
  - nach κ₀ verteilt: 22 Zeilen bei κ₀ = 6, 23 bei 7, 19 bei 8, 2 bei 9.

Dein neuer Hebel aus (1,1,1) §5 ist ein zusätzlicher gemeinsamer Annullator f der Farbhüllen mit f(D^E) = 0 und f ≠ 0 auf ker Ψ, zusammen mit den Punktträgern U_c ⊗ J(v_c) ∈ B_c^E. Nach deiner Vermutung in §6 greift er immer dann, wenn D^E ∩ ker Ψ knapp unter ker Ψ bleibt und lokale Relationen reine Tensoren in D^E erzwingen.

Den Zweig (0,0,1) bearbeitet Opus.

## Ziel

**Die 66 Zeilen von (0,1,1) leeren**, oder so weit wie möglich. Den Weg wählst du. Naheliegend ist der Annullator-/Punktträger-Hebel auf den 24 Bildtypen, aber bei u = 0 musst du Klassenraum, Scherung und Rangbilanz neu prüfen: Es gibt das einzelne Y statt der Zusatz-Ω, die fehlende Y-Farbe, 3(w₂ + t₂) − β₂ ≥ 15 und dim Z ∈ {3, 4}.

Prüfe dabei für jedes Modell, ob dim D^E = Σ dim D_c gilt. Nenne die Summe ausdrücklich (27 oder 28).

**Abbruchregel:** höchstens drei Stunden, nur diese 66 Zeilen. Gelingt es nicht ganz, nenne die überlebenden Modelle und Zeilen und das fehlende Werkzeug. Besteht eine Konfiguration alle Tests, liefere sie vollständig.

## Lieferung

- Ein Bericht `chatgpt-13-3-pi-drei-null-eins-eins.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Zuordnung „OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)“.
- Jede Aussage ist als hergeleitet, nachgerechnet oder übernommen (mit Fundstelle) gekennzeichnet.
- Programme mit `run.sh`, Referenzausgaben und Vergleich am Ende, als ZIP. Nenne die Laufzeit des vollen Laufs.
- `run.sh` endet mit Fehlercode 0, auch mit gesetztem `PYTHONSAFEPATH`.
- Keine Statuswörter außer „vermutet“.
