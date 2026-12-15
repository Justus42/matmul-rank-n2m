# V-H1: Hesse-Superatom für ⟨3,2,m⟩ – Atombild und Zufallssuche

Außerhalb der Stufen, ungeprüft, kein Status. Bericht: `erkundung/steigung-fuenf/claudecode-hesse-superatom.md`. Programme: `erkundung/steigung-fuenf/hesse-superatom/`.

- Ziel: Ein Baustein (Kern mit x = 0 im Sinn von `erkundung/steigung-fuenf/pappus/claude/fable-kernsatz.md`) auf der Hesse-Konfiguration 9₄12₃ mit ℓ < 6e, also Steigung unter 54/11 für ⟨3,2,m⟩. Auftrag `erkundung/auftrag-claudecode-hesse-superatom.md`, außerhalb der Stufen.
- Idee: Vier Geraden je Wendepunkt sollten Atome mit mehr als einem Umweg je Farbe tragen (d̄ > 3 in der Graph-Buchführung der Musteranalyse). Zwei Wege: (a) Atome im Koordinatenbild auf Hesse aufzählen, (b) Kerne auf den zwölf Geraden frei suchen (simulated annealing über Gerade, gefärbtes Punkttripel und Gewicht je Term, exakte Ränge über GF(4), GF(7), GF(13)).
- Woran es scheiterte:
  - (a) Im Koordinatenbild an Satz W (`fable-jenseits-k.md` §2): Stützung (S) und lokale Erzeugung (E) geben p² − 7p + 9 ≥ 0, also mindestens sechs Geraden je Atom. `local.py q atoms` zählt auf Hesse: keine Geradenmenge mit p ≤ 5 erfüllt (N), (S), (E); bei p = 6 sind es 414, keine mit Vierfachpunkt; Vierfachpunkte erst ab p = 7. Der Vierfachpunkt bringt zwei Relationen, kostet aber eine siebte Gerade.
  - (b) Die Zufallssuche findet die bekannten Kerne S+S (ℓ = 14, e = 2) und F27 (ℓ = 27, e = 4) auf Hesse nicht wieder: nicht vom Zufallsstart, nicht mit vorgegebener Symmetrie (7 bzw. 9 freie Terme), nicht nach zufälligem Ersetzen von zwei Termen des fertigen Kerns, und nach Ersetzen eines einzigen Terms nur in 10 von 40 Läufen. Ausgabe typisch: `best-x histogram: x=1:35 x=2:5`. Die Landschaft hat viele Zustände mit x = 1 bis 3 und keinen Zug zu x = 0. Der Nichtfund an den Zielgrößen sagt deshalb nichts.
  - Vollständige Nachbarschaften der bekannten Kerne (ein Term getauscht; zwei heraus, einer hinein; bei S+S über GF(4) auch zwei getauscht) enthalten nur Varianten innerhalb des Neun-Geraden-Netzes und keine Kürzung.
- Was man daraus lernt:
  - Im Koordinatenbild ist auf Hesse nichts zu holen. Die Fortsetzung „eine Spalte zurück je Umleitung" über drei Umleitungen hinaus trägt nicht.
  - Lokal neu ist nur der Vierfachstern: vier Terme auf den vier Geraden durch einen Wendepunkt mit vier verschiedenen Gewichtsrichtungen erfüllen B1 genau dann, wenn das Doppelverhältnis der Gewichte nicht das der Geraden ist (`local.py q star`). Dort versagt die Stützungsaussage von Ungleichung P. Ob daraus ein Kern mit x = 0 wird, ist offen.
  - Freies simulated annealing über Kerne ist für diese Frage das falsche Werkzeug. Wer weitersucht, sollte aus Sternen aufbauen (Mengen gefärbter Geraden mit ψ_s = 2ρ_s an jedem Stern, die einen Vierfachstern enthalten) und Sol_vec exakt lösen. Ein Hesse-eigener Term kommt nie allein: Er zieht über die Sternbedingung mindestens zwei weitere neue Terme nach sich.
  - Ein Nichtfund ist kein Beweis.
- Runde und Datum: außerhalb der Stufen, 15.12.2026.
