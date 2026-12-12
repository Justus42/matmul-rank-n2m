Außerhalb der Stufen, ungeprüft, kein Status.

# Familienschranke 25: zwei Einsparungen je 25 Spalten

## 0. Ergebnis und Lesestand

**hergeleitet (Prosa)** — Für jeden Körper $K$ mit mindestens drei Elementen und jedes $m\in\mathbb N$, $m\ge3$, folgt aus den im Auftrag genannten Bausteinen

$$\boxed{R_K(\langle3,2,m\rangle)\le 5m-\left\lfloor\frac{2m}{25}\right\rfloor.}$$

Die starke Induktion hat den festen Schritt 25 und genau die Basisbreiten 3 bis 27. Die Abbruchregel greift nicht. Kein zusätzlicher Rangbaustein, kein binäres Verfahren und keine untere Schranke werden benötigt.

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, nur lesend. Der GitHub-Connector meldete bei beiden Abfragen PR [#1032](https://github.com/Justus42/matmul-rank-n2m/pull/1032) noch als offen und nicht gemergt. Daher wurde die vollständige Lesenotiz §§20–21 am PR-Head `11f245b9f3e1f751455c8921e71cb2951975b5d0` gelesen (Blob `351b0c1932fe1fa609034e234d4bc8b0d6441b37`); [Datei](https://github.com/Justus42/matmul-rank-n2m/blob/11f245b9f3e1f751455c8921e71cb2951975b5d0/erkundung/steigung-fuenf/pappus/begleitchat-lesenotiz-fable-dichte-bloecke.md). Das zum Abrufzeitpunkt gemeldete `main` war `9e5a75007c340ce1e5d43536f8e8efb094f12d63`. Dort wurde [PappusFloor13.lean](https://github.com/Justus42/matmul-rank-n2m/blob/9e5a75007c340ce1e5d43536f8e8efb094f12d63/erkundung/steigung-150-31/lean/paket-pappus/PappusFloor13.lean) (Blob `db55a4f338288b8c4a081c0c17572c4589592625`) gelesen. Die ausstehende Bestätigung des Merge-Zustands beeinflusst die nachstehende rein arithmetische Folgerung nicht: Der 25er ist explizite Voraussetzung des Auftrags. Keine erneute Brent-Prüfung der Eingangsbausteine, keine Lean-Ausführung.

## 1. Voraussetzungen

**übernommen (Quelle)** — Fixiere $K$ mit $|K|\ge3$ und schreibe $R(m)=R_K(\langle3,2,m\rangle)$. Verwendet werden ausschließlich:

- HK: $R(m)\le5m$ für $m\ge3$.
- $R(13)\le64$, $R(14)\le69$, $R(15)\le74$, $R(16)\le79$.
- $R(25)\le123$ (Lesenotiz §§20–21).
- Subadditivität: $R(a+b)\le R(a)+R(b)$.

Alle Rechnungen erfolgen in $\mathbb N$; die Abrundung ist natürliche Division $(2m)/25$. Keine Annahme über Gleichheit der Rangobergrenzen mit den tatsächlichen Rängen.

## 2. Vollständige endliche Basistabelle

**hergeleitet (Prosa)** — Setze $F(m)=\lfloor 2m/25\rfloor$ und $B(m)=5m-F(m)$. Für $3\le m\le12$ gilt $F(m)=0$, für $13\le m\le24$ gilt $F(m)=1$, für $25\le m\le27$ gilt $F(m)=2$. In der Tabelle bedeutet Hn den HK-Baustein für Breite n, Sn einen der expliziten verbesserten Bausteine für Breite n. Jede Zeile verwendet entweder genau einen Baustein oder eine einmalige Anwendung der Subadditivität. Die angegebene Summe ist eine Obergrenze, nicht der tatsächliche Rang.

| m | Zerlegung | Summe der Schranken | Abrundung | Ziel |
|---:|:---|---:|---:|---:|
| 3 | H3 | 15 | 0 | 15 |
| 4 | H4 | 20 | 0 | 20 |
| 5 | H5 | 25 | 0 | 25 |
| 6 | H6 | 30 | 0 | 30 |
| 7 | H7 | 35 | 0 | 35 |
| 8 | H8 | 40 | 0 | 40 |
| 9 | H9 | 45 | 0 | 45 |
| 10 | H10 | 50 | 0 | 50 |
| 11 | H11 | 55 | 0 | 55 |
| 12 | H12 | 60 | 0 | 60 |
| 13 | S13 | 64 | 1 | 64 |
| 14 | S14 | 69 | 1 | 69 |
| 15 | S15 | 74 | 1 | 74 |
| 16 | S16 | 79 | 1 | 79 |
| 17 | S13 + H4 | 84 | 1 | 84 |
| 18 | S13 + H5 | 89 | 1 | 89 |
| 19 | S13 + H6 | 94 | 1 | 94 |
| 20 | S13 + H7 | 99 | 1 | 99 |
| 21 | S13 + H8 | 104 | 1 | 104 |
| 22 | S13 + H9 | 109 | 1 | 109 |
| 23 | S13 + H10 | 114 | 1 | 114 |
| 24 | S13 + H11 | 119 | 1 | 119 |
| 25 | S25 | 123 | 2 | 123 |
| 26 | S13 + S13 | 128 | 2 | 128 |
| 27 | S13 + S14 | 133 | 2 | 133 |

**hergeleitet (Prosa)** — Insbesondere genügen für $17\le m\le24$ der 13er und HK bei $m-13\in[4,11]$: $R(m)\le64+5(m-13)=5m-1$. Die Fälle 26 und 27 ergeben sich aus $64+64=128$ beziehungsweise $64+69=133$. Es werden keine HK-Bausteine der Breiten 1 oder 2 verwendet.

**gerechnet (Programm)** — `check.py` im Begleit-ZIP prüft die exakte Abdeckung aller 25 Basisbreiten, jede Summenbreite, die Zulässigkeit jedes einzelnen Bausteins, die Summe der Obergrenzen und den Vergleich mit dem Zielwert. In jeder Zeile ist die tabellierte Obergrenze sogar gleich $B(m)$. Die Skriptausgabe ist im ZIP enthalten. 25/25 Basisfälle, 25/25 Restprüfungen, 0 Fehler.

## 3. Starke Induktion mit festem Schritt 25

**hergeleitet (Prosa)** — Für jedes $m\ge3$ sei $P(m)$ die Behauptung $R(m)\le B(m)$. Führe starke Induktion über $m\in\mathbb N$ mit der Nebenbedingung $m\ge3$.

- Für $3\le m\le27$ gilt $P(m)$ nach §2.
- Sei nun $m\ge28$ und $P(n)$ für alle $3\le n<m$ gegeben. Setze $n=m-25$. Dann gilt $3\le n<m$ und $m=25+n$.

Subadditivität, der 25er und die Induktionshypothese geben

$$\begin{aligned}
R(m)&\le R(25)+R(n)\\
&\le123+5n-F(n).
\end{aligned}$$

Die Abrundung verschiebt sich exakt um 2:

$$\begin{aligned}
F(m)&=\left\lfloor\frac{2(n+25)}{25}\right\rfloor\\
&=\left\lfloor\frac{2n+50}{25}\right\rfloor\\
&=2+\left\lfloor\frac{2n}{25}\right\rfloor=2+F(n).
\end{aligned}$$

Damit ist

$$123+5n-F(n)=5(n+25)-(2+F(n))=5m-F(m).$$

Also gilt $P(m)$, und die starke Induktion schließt alle $m\ge3$ ab.

**hergeleitet (Prosa)** — Die Abrundungsidentität kann auch ausschließlich mit euklidischer Division gezeigt werden: Schreibe $2n=25q+r$ mit $0\le r<25$. Dann ist $2m=25(q+2)+r$, also $F(n)=q$ und $F(m)=q+2$. Der Rest bleibt exakt derselbe. Das Skript kontrolliert zusätzlich die Verschiebung für alle 25 möglichen Reste von n modulo 25; diese endliche Kontrolle ersetzt nicht das symbolische Argument.

## 4. Direkte Lean-Übertragung

**hergeleitet (Prosa)** — Wie bei `upper_bound_floor13` in `PappusFloor13.lean` genügt `Nat.strong_induction_on` mit `hopcroft_kerr` und `rank_add_columns`. Für den 25er ist zunächst die Aussage `h25 : tensorRank K 3 2 25 ≤ 123` als Voraussetzung zu übergeben; ein bereits vorhandener Satzname wird nicht angenommen. Die übrigen Bausteine stehen als Rangobergrenzen zur Verfügung. Für |K| ≥ 3 kann wie im Vorbild `h : ∃ a : K, a ≠ 0 ∧ a ≠ 1` benutzt werden.

Die nachstehende Taktikskizze verwendet absichtlich ein abstraktes `R : ℕ → ℕ`, damit sie keine neuen Namen für Rangbausteine erfindet. Die Hypothese `hsub` ist genau die Subadditivität. Sie gibt die vollständige Fallstruktur an; sie ist nicht kompiliert. Für den eigentlichen Rangtheorem-Wrapper werden die konkreten Eingangslemmata eingesetzt.

```lean
-- Taktikskizze, nicht kompiliert; import Mathlib genügt als Umgebung.
theorem floor25_from_blocks (R : ℕ → ℕ)
    (hk : ∀ n : ℕ, 3 ≤ n → R n ≤ 5 * n)
    (h13 : R 13 ≤ 64) (h14 : R 14 ≤ 69)
    (h15 : R 15 ≤ 74) (h16 : R 16 ≤ 79)
    (h25 : R 25 ≤ 123)
    (hsub : ∀ a b : ℕ, R (a + b) ≤ R a + R b)
    (m : ℕ) (hm : 3 ≤ m) : R m ≤ 5 * m - (2 * m) / 25 := by
  induction m using Nat.strong_induction_on with
  | ind m ih =>
    by_cases small : m < 13
    · have h := hk m hm
      have hz : (2 * m) / 25 = 0 := by omega
      omega
    by_cases base : m < 28
    · rcases show m = 13 ∨ m = 14 ∨ m = 15 ∨ m = 16 ∨
          (17 ≤ m ∧ m ≤ 24) ∨ m = 25 ∨ m = 26 ∨ m = 27 by omega with
          rfl | rfl | rfl | rfl | mid | rfl | rfl | rfl
      · simpa using h13
      · simpa using h14
      · simpa using h15
      · simpa using h16
      · have step := hsub 13 (m - 13)
        rw [show 13 + (m - 13) = m by omega] at step
        have hk' := hk (m - 13) (by omega)
        have hf : (2 * m) / 25 = 1 := by omega
        omega
      · simpa using h25
      · have step := hsub 13 13
        change R 26 ≤ R 13 + R 13 at step
        change R 26 ≤ 128
        omega
      · have step := hsub 13 14
        change R 27 ≤ R 13 + R 14 at step
        change R 27 ≤ 133
        omega
    · have hn : 3 ≤ m - 25 := by omega
      have hlt : m - 25 < m := by omega
      have step := hsub 25 (m - 25)
      rw [show 25 + (m - 25) = m by omega] at step
      have prev := ih (m - 25) hlt hn
      have hf : (2 * m) / 25 = (2 * (m - 25)) / 25 + 2 := by omega
      have hsafe : (2 * (m - 25)) / 25 ≤ 5 * (m - 25) := by omega
      omega
```

**hergeleitet (Prosa)** — Die explizite `hsafe`-Nebenbedingung verhindert, dass die natürliche Subtraktion im Induktionsschritt als abgeschnittene Differenz missverstanden wird. Alternativ kann man induktiv die subtraktionsfreie Form $R(m)+F(m)\le5m$ verwenden und erst am Schluss mit `omega` in die gewünschte Form übergehen. Die endlichen Fallzweige sowie die Division durch die Konstante 25 sind Presburger-Arithmetik; kein nichtlinearer Produktausdruck ist nötig. Das Vorbild nutzt exakt dieselbe Reihenfolge der Induktionshypothese: kleineres m, strikte Ungleichung, Mindestbreite.

## 5. Reproduktion und Abgrenzung

**gerechnet (Programm)** — ZIP entpacken und im entpackten Verzeichnis `python3 check.py` ausführen (keine externen Pakete). Der gespeicherte Lauf ist `check-output.txt`. Das Skript bricht bei einer falschen Tabellenzeile sofort mit einer Fehlermeldung ab.

**offen** — Die Lean-Taktikskizze wurde nicht ausgeführt. Die Formalisierung des 25er-Zertifikats und dessen projektinterne Prüfung bleiben separate Aufgaben. Der Merge von #1032 war über den Connector nicht bestätigt; §21 wurde deshalb direkt am PR-Head gelesen. Kein Anspruch auf Optimalität der Schranke. Keine Aussage über $\mathbb F_2$. Kein Push, kein PR, keine Repo-Änderung, kein Statuswechsel.
