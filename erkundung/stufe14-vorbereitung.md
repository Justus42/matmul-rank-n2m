Außerhalb der Stufen, ungeprüft, kein Status.

# Vorarbeit für eine Stufe 14: Yang + 1 ab m = 12 und Steigung 1647/340 als ein Palomar-Eintrag

Stand 07.12.2026, Begleitchat. Diese Datei ist kein Protokolltext. Sie sammelt den Umfang, die Dateien und die offenen Entscheidungen für das Chatfenster, das den Abschnitt zu Stufe 14 in `PROTOKOLL.md` entwirft. Entschieden hat Justus nur: **Bündel** aus Yang + 1 für m ≥ 12 und der besten Steigung in einem Eintrag; m = 9, 10, 11 kommen später als eigene Einträge (Gleichheiten wie 3×2×7 und 3×2×8).

## 1. Ziel

**hergeleitet (Prosa)** — Zwei Sätze in einer Aussagen-Datei, beide für jeden Körper K:

```lean
theorem rank_three_two_slope_1647_340 (K : Type u) [Field K] (m : ℕ) :
    1647 * m ≤ 340 * tensorRank K 3 2 m

theorem rank_three_two_yang_plus_one (K : Type u) [Field K] (m : ℕ) (hm : 12 ≤ m) :
    24 * m + 7 ≤ 5 * tensorRank K 3 2 m
```

Namensraum `MatMulRank`, Aussagen-Datei nach dem Muster von `lean/MatMulRank/Challenge328.lean`, eine Comparator-Konfiguration mit beiden Namen in `theorem_names` (zulässig nach `palomar/ANFORDERUNGEN.md`, Abschnitt zu `comparator.json`).

**hergeleitet (Prosa)** — Warum das Bündel trägt: Die rationalen Schranken 1647m/340 und (24m + 7)/5 kreuzen sich zwischen 31 und 32. Für die ganzzahligen Schranken an R ist die Steigung ab m ≥ 32 mindestens so stark wie Yang + 1 und Yang + 1 für 12 ≤ m ≤ 31 mindestens so stark; nach dem Aufrunden gibt es auf beiden Seiten Gleichstände (etwa m = 33, beide 160). Berichtigt nach dem Hinweis in `steigung-150-31/quadratisch/chatgpt-abgleich-paket-19.md`. Die registrierten Einträge B-036 (m ≡ 2 mod 5) und B-037 (m ≡ 3 mod 5) sind Spezialfälle von Yang + 1: Für m = 5k + 2 ist 24m + 7 ≤ 5R gleichwertig zu 24k + 11 ≤ R, für m = 5k + 3 zu 24k + 16 ≤ R.

## 2. Abdeckung von Yang + 1 für m ≥ 12 (alle über jedem Körper)

| Restklasse m mod 5 | Werte | Lean-Satz | Ort | Stand |
|---|---|---|---|---|
| 2 | 12, 17, 22, … | `MatMulRank.lower_bound_family` (B-036) | `lean/` | geprüft |
| 3 | 13, 18, 23, … | `MatMulRank.lower_bound_family3` (B-037) | `lean/` | geprüft |
| 4 | 14, 19, 24, … | `lower_bound_yang_plus_one_four_mod_five` | `erkundung/…/paket-12/YangPlusOneAnyChar.lean` | ungeprüft |
| 0 | 15 | `lower_bound_yang_plus_one_fifteen` | `…/paket-15/SlopeFifteen.lean` | ungeprüft |
| 0, 1 | ab 17 (einschließlich 21) | `lower_bound_yang_plus_one_seventeen_all` | `…/paket-14/SlopeTwentyOne.lean` | in Stufe 13 portiert, ohne Status |
| 1 | 16 | `lower_bound_yang_plus_one_sixteen_any` | `…/paket-16/SlopeSixteenCharTwoWzeroR1.lean` | ungeprüft |

Zusätzlich deckt `lower_bound_yang_plus_one_small_any` (Paket 12) m = 12 und 13 ab, doppelt zu B-036 und B-037. Die Tabelle schließt jedes m ≥ 12. m = 7 und 8 folgen aus B-035 und B-038 (Gleichheiten), m = 9, 10, 11 sind offen.

## 3. Dateien

**hergeleitet (Prosa)** — Import-Abschluss, im Begleitchat aus den `import`-Zeilen auf `main` berechnet: Die Ziele brauchen 26 Dateien unter `erkundung/`; 17 davon sind die Kette aus Stufe 13. **Neu zu portieren sind neun Dateien** mit zusammen rund 12 000 Zeilen, ohne `sorry`:

| Quelle unter `erkundung/steigung-150-31/lean/` | Inhalt |
|---|---|
| `paket-12/YangPlusOneAnyChar.lean` | m = 12, 13 und m ≡ 4 mod 5 |
| `paket-15/SlopeFifteen.lean` | m = 15 |
| `paket-16/SlopeSixteen.lean` | m = 16 bei 2 ≠ 0 |
| `paket-16/SlopeSixteenCharTwo.lean` | m = 16, Charakteristik 2 |
| `paket-16/SlopeSixteenCharTwoClose.lean` | ebenso |
| `paket-16/SlopeSixteenCharTwoWzero.lean` | ebenso, Zweig w = 0 |
| `paket-16/SlopeSixteenCharTwoYline.lean` | ebenso, Y-Linie |
| `paket-16/SlopeSixteenCharTwoWzeroR1.lean` | ebenso, w = 0, R = 1; Endsatz für m = 16 über jedem Körper |
| `paket-18/SlopePairSpace.lean` | Schnitt (N1), Steigung 1647/340 |

Die Dateien `*Probe.lean` aus Paket 16 und alle Challenge- und Solution-Dateien der Pakete gehören nicht dazu.

**offen** — **Neu zu schreiben ist eine kleine Bündeldatei** (Vorschlag: Paket 19 unter `erkundung/`, vor der Stufe, damit die Stufe eine reine Portierung bleibt): `rank_three_two_yang_plus_one` aus der Tabelle in §2 per Fallunterscheidung nach m mod 5, mit B-036 und B-037 aus `lean/MatMulRank/` (Umrechnung 5·(24k + 11) = 24m + 7 bzw. 5·(24k + 16) ≥ 24m + 7). Dazu Aussagen- und Lösungsdatei für beide Sätze. Auftrag an Claude Code (Opus genügt). Ob die Bündeldatei `YangBounds` oder `MatMulRank` importiert, entscheidet der Bauplan; B-036 und B-037 liegen in `MatMulRank` mit `tensorRank_eq_yangBounds`.

## 4. Voraussetzungen und Reihenfolge

1. Stufe 13 ist beendet, B-039 geprüft und `stufe13` von Justus nach `main` gemergt. Stufe 14 baut auf der portierten Kette auf und ändert sie nicht.
2. Paket 19 (Bündeldatei, Aussagen- und Lösungsdatei) liegt unter `erkundung/` und baut in einer Sitzung ohne `sorry`.
3. Aussagen-Abgleich zu Paket 19 außerhalb der Stufe (wie bei Paket 17 und 18 durch ChatGPT), damit die Stufe nicht an der Aussage hängt.

## 5. Charakteristik 2

**hergeleitet (Prosa)** — Das Bündel gilt über jedem Körper, Charakteristik 2 eingeschlossen. Sie braucht keine eigene Annahme, steckt aber in sechs der neun neuen Dateien (Paket 16) und in B-036/B-037. Die Steigung 606/125 gilt nur bei 2 ≠ 0 und gehört nicht ins Bündel.

## 6. Offene Entscheidungen für den Protokolltext

- **Wegdatei:** Für Yang + 1 gibt es mehrere Wege (je Restklasse). Eine Wegdatei je Satz oder eine gemeinsame? Vorschlag: eine Wegdatei für 1647/340 (Fortsetzung von `lean/prosa/s13_steigung_weg.md` um den Schnitt (N1)) und eine Übersicht für Yang + 1, die je Restklasse auf die Prosa zeigt.
- **Prosa-Quellen für die Wege:** Pakete 12, 15, 16 haben Berichte (`bericht-*.md`) und Prosa unter `steigung-150-31/quadratisch/` und `char2-allgemein/`; welche davon gegengelesen sind, steht in `erkundung/begleitchat-uebergabe.md` und den Lesenotizen. Für (N1): `quadratisch/chatgpt-ecke-deltaA-vier.md`, gegengelesen von Antigravity.
- **Literaturwache:** Zusatzfrage wie in Stufe 13, angepasst auf 1647/340 und auf Yang + 1 für ⟨3,2,m⟩.
- **Abbruchregel 3:** Formulierung so, dass die Unschärfe aus Stufe 13 (offener Punkt 38 in `STATUS.md`) nicht wiederkehrt.
- **402/83 (B-039):** bleibt als Satz im Hauptbaum, wird aber nicht eigens eingereicht; das Bündel ersetzt es für Palomar.
- **Bündel mit m = 7 und 8?** Möglich wäre „m ≥ 7, m ∉ {9, 10, 11}“ über B-035 und B-038. Vorschlag: nein, die Aussage bleibt einfacher mit m ≥ 12.
