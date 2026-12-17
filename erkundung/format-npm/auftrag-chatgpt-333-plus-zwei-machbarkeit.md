Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): Machbarkeitsprobe ⟨3,3,m⟩ ≥ 6m + 3 über jedem Körper

**Ein Ziel.** Repo: github.com/Justus42/matmul-rank-n2m (öffentlich, Stand `main`).

**Frage:** Erzwingt eine Zerlegung von ⟨3,3,m⟩ der Länge 6m + 2 über einem beliebigen Körper für hinreichend großes m ein gemeinsames Restprofil? Und schließen unsere Rückkehr- oder Dualraumwerkzeuge dieses Profil aus?

**Ausgangslage, nur Prosa außer wo vermerkt:**
- **Beweis von 6m + 2:** `erkundung/fable-333-plus-eins.md` (m ≥ 7, gegengelesen in `erkundung/antigravity-gegenlesung-333.md`).
- **Die Fälle m = 5 und 6:** `erkundung/codex-astra-333-m5-m6.md`. Satz 4 der Stufe 17 ist in Lean geprüft (B-044).
- **Werkzeuge:**
  - S1, `erkundung/format-npm/chatgpt-stapleton-plus-eins.md`: Normalform, (SN), Dualraum, Budgets;
  - S2, `erkundung/format-npm/chatgpt-stapleton-plus-zwei.md`: (DG), (Q-out), (Q-sub);
  - `erkundung/format-npm/antigravity-stapleton-potential.md` §2.1: (KD), (K-DG). Laut Tabelle dort liegt n = p = 3 außerhalb ihres Bereichs.
- **Spielraum nach oben:** ⟨3,3,6⟩ ≤ 40 (Smirnov). Bei m = 6 wäre 6m + 3 = 39, also nur eins darunter.

**Erfolg ist eines von beiden:**
- ein Satz 6m + 3 ≤ R_K(⟨3,3,m⟩) für alle m ≥ m₀, mit explizitem m₀ und Prosabeweis relativ zu den genannten Eingängen;
- oder ein klar benanntes strukturelles Hindernis: welches Restprofil bleibt, und welcher Schritt der Werkzeuge greift dort nicht, mit Grund.

**Nicht verfolgen:**
- keine Sonderfallrunden für kleine m (auch nicht m = 5, 6);
- kein Lean;
- keine Vollauflistung aller Profile;
- keine Steigung über 6. Das hieße, dass der erzwungene Zusatz mit m wächst; das gehört nicht in diesen Auftrag.

**Abbruchregel:** Steht nach dem ersten Durchgang durch die Werkzeuge weder ein gemeinsames Restprofil noch ein Ausschluss fest, hörst du auf. Benenne, woran es hängt.

**Form:** Liefere das Ergebnis als Markdown-Datei (Bericht).
- Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Ergebnis zuerst, als Tabelle: Aussage, Belegart, fehlender Schritt.
- Markiere jeden Absatz als „hergeleitet“, „übernommen (Quelle)“ oder „offen“.
