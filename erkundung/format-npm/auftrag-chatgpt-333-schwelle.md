Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): Schwelle 148 bei ⟨3,3,m⟩ ≥ 6m + 3 mit den neuen Mehrschnitten senken

**Ein Ziel.** Repo: github.com/Justus42/matmul-rank-n2m (öffentlich, Stand `main`).

**Frage:** R_K(⟨3,3,m⟩) ≥ 6m + 3 ist für m ≥ 148 gegengelesen. Lässt sich die Schwelle mit deinen Mehrschnitten deutlich senken? Ideal wäre eine Schwelle, ab der die übrigen m klein und endlich sind.

**Lage:**
- **6m + 3 ab m = 148:** `erkundung/format-npm/fable-delta-positiv.md` (Kanalzerlegung (KZ), (KS)), gegengelesen in `erkundung/format-npm/opus-gegenlesung-kanalzerlegung.md`. Die Schwelle 148 kommt allein aus Δ = 1.
- **Eingänge:**
  - `erkundung/format-npm/chatgpt-333-plus-zwei-machbarkeit.md`: Δ = 0 fällt ab m = 34, die dünne Rückkehr ab m = 6.
  - `erkundung/format-npm/chatgpt-333-delta-eins-ausschluss.md`: Δ = 1 fällt ab m = 148.
  - `erkundung/format-npm/chatgpt-333-delta-zwei-zwischenstand.md`: Δ = 2.
- **Dein früherer Mehrschnitt für Δ = 1** lässt die Fenster (5,0,1) für m = 34–57, (4,0,2) für 34–102 und (3,0,3) für 34–147 offen. Er liegt noch nicht auf `main`, du kennst ihn.
- **Neue, gegengelesene Werkzeuge** für n ≥ 4:
  - (MS4) bei Δ = 0 (`chatgpt-l2-restprofile.md`, Lesungen `opus-gegenlesung-l4-ms4.md`, `antigravity-gegenlesung-ms4.md`);
  - (MM) mit Blockpreis (M) bei Δ ≥ 1 (`chatgpt-mehrschnitt-delta-eins.md`, Lesungen `opus-gegenlesung-mehrschnitt-delta-eins.md`, `antigravity-gegenlesung-mehrschnitt-delta-eins.md`);
  - (Z) mit Teilrückkehrraum und Koordinatenverkürzung (`chatgpt-schwellenrand.md`, noch nicht gegengelesen).
- **Zur Übertragung auf n = p = 3:** Es ist a = 2. Der Kernschritt von (MS4)/(MM) braucht dim V* = 3 > 2 = dim E. Prüfe, ob die übrigen Voraussetzungen und die Schreibweise von Fables 333-Bilanz (g + 2ε₁ + 2Δ + t₁ = 8) zusammenpassen.

**Erfolg ist eines davon:**
- 6m + 3 für alle m ≥ m₀ mit explizitem m₀ deutlich unter 148, mit Prosabeweis relativ zu den Eingängen;
- das Schließen eines oder mehrerer der drei Δ = 1-Fenster oder ein niedrigeres m₀ für Δ = 0;
- ein klar benanntes Hindernis bei der Übertragung auf n = 3.

Den Weg wählst du.

**Nicht verfolgen:**
- Sonderfallrunden für die verbleibenden kleinen m unterhalb deines m₀;
- Lean;
- eine Steigung über 6;
- die Lücken L1 und L3 bei kleinem m.

**Abbruchregel:** Steht nach einem ersten Durchgang (Übertragung von (MS4) und (MM) auf ⟨3,3,m⟩, Anwendung auf Δ = 0, 1, 2) keine Senkung der Schwelle, hörst du auf und benennst, woran es hängt.

**Form:** Liefere das Ergebnis als Markdown-Datei (Bericht).
- Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Ergebnis zuerst, als Tabelle: Aussage, Belegart, fehlender Schritt.
- Markiere jeden Absatz als „hergeleitet“, „übernommen (Quelle)“ oder „offen“.
- Nenne den Lesestand (Commit von `main`) und dich als Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert).
