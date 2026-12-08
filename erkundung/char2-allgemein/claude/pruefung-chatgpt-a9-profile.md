Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-a9-profile.md`

Bericht von ChatGPT zum Auftrag `auftrag-chatgpt-a9-profile.md`, von Justus übergeben. Abgelegt unverändert (SHA-256 beginnt mit `6d5de5421ecfd93b`), Lesestand `bd25139`. Gelesen ganz.

## Nachrechnung

**hergeleitet (Prosa)** — Die Aufzählung ist mit einem eigenen Programm neu gerechnet (`pruefung-chatgpt-a9-profile.py`, SHA-256 beginnt mit `38ce0ffca339b199`, Aufruf `python3 -I -B`, nur Standardbibliothek): 195 Profile, 83 übrig, 112 ausgeschlossen, gleich dem Bericht. Als Filter genügt dabei die lokale Schranke m_β − δ_β ≤ 8 aus (E1); die Summenschranke aus (E2) streicht nichts zusätzlich, wie der Bericht sagt. Nicht nachgeprüft: (E1) selbst, (P2), (A1) bis (A3) und §4.3.

## Ergebnis

**übernommen (Quelle)** —
1. **Filter E trägt** für A₉ mit u_Ω = 7 und dim D = 1, ergänzt um eine lokale Schranke: Ausgeschlossen sind gesättigte Klassen mit δ ≥ 5 und ein Schlupfträger mit δ ≥ 4. Zwei gesättigte Klassen (4,12) erzwingen ρ = 1.
2. **Filter P trägt**, streicht aber als reine Zahlenbedingung nichts. Er braucht geometrische Daten.
3. **83 Profile bleiben**, darunter das bearbeitete Profil 10 × (1,3) + 1 × (1,4) = (1; 1¹⁰).
4. **Neu und profilunabhängig:** det Dmat(x) = (x + β_*) · ∏_β (x + β)^{2δ_β} vom Grad 23 (A3), eine allgemeine Form von (S20); dazu dim(Π_β ∩ U′) = m_β − δ_β − e_β (A2) und eine Partnerkapazität (A1).
5. **Fünf Profile näher betrachtet,** keines ausgeschlossen. Die fehlenden Aussagen sind zwei Klassenlemmata: ein Ausschluss der Einzelklasse (0,1) und ein Ausschluss der gesättigten Klasse mit Korang zwei (6 Formen auf F³ ⊗ H_β, dim H_β = 2), dazu für Profil IV der Korang zwei mit Schlupf.

## Einordnung

**hergeleitet (Prosa)** —
- **Das bearbeitete Profil ist eins von 83.** Der bisherige Weg Profil für Profil ist damit zu lang. Das spricht für Aussagen über Klassentypen statt über Profile.
- **Ein Lemma würde fast alles abräumen.** Von den 83 Profilen haben nur vier ausschließlich gesättigte Klassen mit δ = 1: (0; 1¹¹), (1; 1¹⁰), (2; 1⁹), (3; 1⁸) (eigene Zählung, Skript oben). Ein Ausschluss gesättigter Klassen mit δ ≥ 2 ließe genau diese vier übrig. Die Klassen mit δ = 3 und 4 kämen dabei mit; ob ein Argument für δ = 2 auf sie übergeht, ist offen.
- **Folge für die Gröbner-Probe:** Ein Zertifikat für Fassung R schlösse eins von 83 Profilen. Fassung V oder eine profilunabhängige Teilfamilie hat deutlich mehr Wert. Fassung R bleibt als Machbarkeitstest sinnvoll.
- **Vor einem Folgeauftrag** sollten (E1), (A2) und (A3) außerhalb von ChatGPT gegengelesen werden, denn ein Klassenlemma baut darauf auf.

**offen** — Ob gesättigte Klassen mit Korang zwei ausgeschlossen werden können. Ob (A3) zusammen mit (F12) mehr hergibt als (S20).
