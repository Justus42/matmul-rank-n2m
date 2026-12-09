Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Eigenwertbudget und Produktrang für A₁₀ und A₁₁

Ergebnis als neue Datei `chatgpt-a10-a11-profile.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Neuer Chat. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Lage

**übernommen (Quelle)** — Für A₉ in Charakteristik 2 gibt es eine vollständige Spektralprofil-Aufzählung mit Filter E (Eigenwertbudget) und Filter P (Produktrang), `chatgpt-a9-profile.md`, von Opus gegengelesen. Die allgemeine Fassung steht in `chatgpt-forschungsanalyse-m9-11.md` §4.1 und §4.2: Σ_β max(0, 2δ_β + ε_β − u_Ω) ≤ 2 dim D, dazu der Rangfilter gesättigter Klassen, auf dem Spektralbudget Σδ_β = 2m − u_Ω mit m_β ≥ 3δ_β (§3). Für A₁₀ und A₁₁ ist diese Aufzählung nie gemacht worden. Eine Bestandsaufnahme der Werkzeuge nennt sie als stärksten Kandidaten für m = 10 und 11.

## Ein Ziel

**Übertrage die Aufzählung aus `chatgpt-a9-profile.md` §1 bis §3 auf A₁₀ und A₁₁ in Charakteristik 2, jeweils mit u_Ω = 8.** Zwei Teilfragen:

1. **Übertragbarkeit.** Markiere in §1 und §2 von `chatgpt-a9-profile.md` jede Stelle, die eine A₉-Zahl oder eine nur bei m = 9 gegebene Eigenschaft benutzt (etwa dim V, Zahl der Ω-Geraden, kubische Unisolvenz). Gib für m = 10 und 11 den Ersatz an oder den fehlenden Satz. Für A₁₀ in Charakteristik 2 und für A₁₁ ist das Spektralbudget nur in Prosa hergeleitet (§3 der Forschungsanalyse); übernimm es als Eingang und sage das.
2. **Aufzählung.** Nur soweit Teilfrage 1 trägt: Zähle für m = 10 und m = 11 alle Spektralprofile auf, wende Filter E und Filter P an und liste die überlebenden Profile. Ein Programm ist erlaubt, mit vollständiger Ausgabe im Anhang wie in der A₉-Datei.

**Abbruchregel:** Hängt ein Filter an einer A₉-Eigenschaft ohne Ersatz, nenne den fehlenden Satz und wende für dieses m nur den anderen Filter an. Trägt keiner, höre nach Teilfrage 1 auf. Keine Profilarbeit über die Filter hinaus, keine Fallanalyse einzelner Profile.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-profile.md` (ganz)
- `erkundung/char2-allgemein/claude/pruefung-chatgpt-a9-profile.py`
- `erkundung/chatgpt-forschungsanalyse-m9-11.md` §3, §4, §6, §7.1

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)**, **gerechnet (Programm)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang eine Tabelle: m, Zahl der Profile vor und nach Filter E, nach Filter P, fehlender Satz.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 5 Seiten ohne Anhang.
