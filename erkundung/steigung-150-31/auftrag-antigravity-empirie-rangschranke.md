Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity: Rangschranke (9) und neue Koszul-Identitäten an echten Verfahren prüfen

Modell: **Gemini 4 Neon, Reasoning hoch.** Langer Rechenlauf, darf über Nacht laufen. Höchstens sechs Rechenblöcke zu je 30 Minuten. Ergebnisdatei `erkundung/steigung-150-31/quadratisch/antigravity-empirie-rangschranke.md`, Skripte im selben Ordner mit Präfix `antigravity-empirie-`, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Zweck

Fable versucht parallel, die projizierte Rangschranke (9) bei 2 ≠ 0 herzuleiten:

  4t_λ ≤ 4d_Y + d + 3g

Vorher soll geprüft werden, ob (9) an echten Zerlegungen überhaupt hält. Ein Gegenbeispiel spart den Beweisversuch. Außerdem hat ChatGPT zwei neue Identitäten der nächsten Koszul-Schicht vorgeschlagen (Grenzanalyse §5.2). Auch die sollen an echten Daten geprüft werden:

  dim HP₁ = 3v + i − h₁,  L = 6n − 8s + 3i + k₂ − h₂

## Aufgaben

1. **Testmenge echter Verfahren für ⟨3,2,m⟩**, alle mit voller Brent-Prüfung:
   - die HK-Konstruktion für m = 3 (Grenzanalyse Anhang B);
   - dein aktives Beispiel für m = 15 (`antigravity-rangschranke.md` §3);
   - die bewegten Zerlegungen aus `antigravity-gegenlesung-ecke.md` Anhang C;
   - direkte Summen dieser Bausteine, also Blockzerlegungen für größere m;
   - zufällige zulässige Basiswechsel. Gemeint sind Basiswechsel, die das Format erhalten, wie die Wirkung von GL₃ × GL₂ × GL_m. Dazu zufällige Verfahren mit Zusatzsummanden, die über r_min hinausgehen.

   Charakteristik 0 bzw. großes p, dazu einzelne Läufe in Charakteristik 2.
2. **Größen berechnen** im gemeinsamen bewegten SC/FE-Rahmen:
   - s, n, v, g, d, e, h*, x;
   - d_Ω, d_Y, q, u, u_S, t_λ, p;
   - i, h₁, L, k₂, h₂, wie in der Grenzanalyse §5.2 definiert.

   Gib für jedes Verfahren eine Zeile mit allen Werten aus.
3. **Prüfen:**
   - **(9) selbst:** Prüfe außerdem die Varianten (9′) und t_λ ≤ d_Ω/4 im reinen d-Stratum. Für welche Verfahren ist (9) laut den Quellen behauptet: für alle SC/FE-Verfahren oder nur für kurze? Prüfe genau diese Klasse.
   - **Die beiden neuen Identitäten:** Sind h₁, k₂, h₂ stets ≥ 0?
   - **Die bekannten Zeilen als Kontrolle:** DIM1, DIM2, Q19, R43, (N0).
4. **Bericht:**
   - Jede Verletzung mit vollständigen Daten, so dass ein anderes Modell sie nachrechnen kann.
   - Wenn nichts verletzt wird: Wie knapp ist (9) im engsten Fall?
   - Wie verteilen sich t_λ und d_Ω in der Testmenge?

Die Testmenge besteht aus Verfahren nahe oder über der Yang-Schranke, nicht aus hypothetischen Kurzverfahren. Ein Ergebnis ohne Verletzung stützt (9) also nur, beweist es nicht. Sag das ausdrücklich.

## Lies

- `CLAUDE.md`
- `erkundung/steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md` §0, §1.5, §1.6, §3.1, §5, Anhang B
- `erkundung/steigung-150-31/quadratisch/antigravity-rangschranke.md` (deine frühere Arbeit, mit Skripten)
- `erkundung/steigung-150-31/quadratisch/chatgpt-8-rangschranke.md` §A
- `erkundung/steigung-150-31/quadratisch/antigravity-gegenlesung-ecke.md` Anhang C

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Alle Skripte mit Rohausgabe. Ränge exakt, über ℚ(z) oder über endlichen Körpern mit Angabe von p.
