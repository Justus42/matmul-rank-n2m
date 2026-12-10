Außerhalb der Stufen, ungeprüft, kein Status.

# Notiz: Wo ist bei A₉ der Fall u_Ω ≤ 6 erledigt?

Suche des Begleitchats in `erkundung/char2-allgemein/` am 09.12.2026 (Stand `main` nach PR #828). Anlass: `claude/claudecode-a9-groebner.md` (Abschnitt zu den Eingängen, Punkt 3) und `pruefung-a9-uomega7.md` vermerken, dass aus den gelesenen Quellen nicht hervorgeht, wo u_Ω ≤ 6 behandelt wird.

## Befund

**übernommen (Quelle)** —
- `claude/fable-gegenlesung-a10.md` (Fables Gegenlesung von `chatgpt-a10-ungerade.md`, PR #585), Absatz nach der Vergleichstabelle A₉/A₁₀: „Einheitlich gilt u_Ω = dim V_∞ − dim D, Σδ_β = 2m − u_Ω und Σε_β = |Y| − 3(2m − u_Ω). Bei A₉ gibt das u_Ω ∈ {7, 8}.“ Das Argument für (4) aus `chatgpt-a10-ungerade.md` greife auch bei A₉.
- `claude/fable-querschnitt-9-11.md`, Aussage K3: aus (i) Σδ_β ≥ 2m − u_Ω und (ii) m_β ≥ 3δ_β folgt 3u_Ω ≥ 2m + 2; für m = 9 also u_Ω ∈ {7, 8}, Schlupf 1 bzw. 4; u_Ω = 8 ist der Fall D = 0.
- u_Ω = 8 (D = 0, vollständige Inzidenz) ist durch Astras Kapazitätsrechnung ausgeschlossen (`chatgpt-a9-uomega7-defektgerade.md` §1: 30 Markierungen nötig, höchstens 29).

**hergeleitet (Prosa)** — Rechnung: |Y| = 4m − 2 = 34, Σδ_β = 18 − u_Ω, Σε_β = 34 − 3(18 − u_Ω) = 3u_Ω − 20 ≥ 0, also u_Ω ≥ 7. Damit ist u_Ω ≤ 6 (dim D ≥ 2) ausgeschlossen, sofern Σδ_β = 2m − u_Ω für allgemeines u_Ω bei m = 9 gilt.

## Einordnung

**hergeleitet (Prosa)** —
- Die Lücke ist keine offene Mathematik, sondern eine fehlende Ausschrift: Für A₁₀ ist das Spektralbudget für allgemeines u_Ω hergeleitet (ChatGPT) und gegengelesen (Fable). Für A₉ steht nur Fables einzeiliger Übertrag; Satz C in `claude/fable-a9-interpolation.md` ist ausdrücklich für u_Ω = 7 formuliert.
- Für die Wegdatei zu A₉ ist dieser Übertrag als eigener Eingang aufzuführen und von einem Nicht-Claude-Modell gegenzulesen (Teil von A-TRANSFER aus `erkundung/chatgpt-forschungsanalyse-m9-11.md`, beschränkt auf m = 9).

**offen** — ausgeschriebener Übertrag von (4) und (13) aus `chatgpt-a10-ungerade.md` auf m = 9 für allgemeines u_Ω.
