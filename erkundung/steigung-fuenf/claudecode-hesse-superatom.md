Außerhalb der Stufen, ungeprüft, kein Status.

# Claude Code: Hesse-Superatom für ⟨3,2,m⟩

Auftrag: `erkundung/auftrag-claudecode-hesse-superatom.md`. Programme: `erkundung/steigung-fuenf/hesse-superatom/` (Aufrufe in `LIESMICH.md` dort). Fehlversuch: `versuche/V-H1-hesse-superatom-suche.md`.

Gelesen: `CLAUDE.md`, der Auftrag, `erkundung/fable-musteranalyse.md`, `erkundung/fable-grundfragen.md`, `erkundung/begleitchat-lesenotiz-grundfragen.md`, `erkundung/grundfragen-programme/LIESMICH.md` und `kernel_ledger.py`, `erkundung/steigung-fuenf/claudecode-hesse-pruefstein.md` (erste Hälfte) mit Auftrag und Lesenotiz, unter `erkundung/steigung-fuenf/pappus/`: `claude/fable-kernsatz.md`, `claude/fable-umleitung.md`, `claude/fable-jenseits-k.md`, `claude/fable-eine-relation.md` (§1, §2), die Anfänge von `claude/fable-schranke-14.md` und `chatgpt-gegenlesung-fable-satz-w.md`, `chatgpt-whiteley-geradenkomponenten.md` (§0 bis Anfang §3), `gemini-gegenlesung-gks.md`, Teile von `begleitchat-lesenotiz-fable-dichte-bloecke.md`, die drei Programme `begleitchat-f27-bau.py`, `begleitchat-f40-f108-bau.py`, `begleitchat-kernsatz-gegenprobe.py`; dazu `erkundung/LANDKARTE.md` (§1.1 bis §1.4), `verfahren/README.md`, `versuche/README.md` und die Dateiliste von `versuche/`. Nicht gelesen: `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `pruefvermerke/`, `archiv/`. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

Marken: **gerechnet (Programm)**, **hergeleitet (Hand)**, **übernommen (Quelle)**, **offen**. Alles Hergeleitete ist Handarbeit eines Laufs und nicht gegengelesen.

## 0. Ergebnis vorweg

1. **Kein Fund.** Ich habe keinen Baustein auf der Hesse-Konfiguration mit ℓ < 6e gefunden, also kein Verfahren unter 54/11·m, und auch keinen neuen Baustein anderer Größe. Deshalb liegt kein JSON bei. Ein Nichtfund ist kein Beweis.
2. **übernommen + gerechnet:** In der Koordinatenklasse (alle Geradenräume W_τ sind Koordinatenräume einer Basis) ist die Frage schon durch Satz W aus `fable-jenseits-k.md` beantwortet: Jedes Atom braucht p_v ≥ 6 Geraden, in jeder Geometrie, auch mit vier Geraden je Punkt. Auf Hesse bestätigt die Aufzählung das: Unter allen 4095 Geradenmengen erfüllt keine mit p ≤ 5 die drei Bedingungen (N), (S), (E). Bei p = 6 sind es 414, und keine davon benutzt einen Vierfachpunkt (§3). Ein Atom mit „mehr als einem Umweg je Farbe" zu Kosten unter 6 scheitert in dieser Klasse an der Zählung p² − 7p + 9 ≥ 0 aus Stützung und lokaler Erzeugung. Das ist die benennbare Stelle. Die Geradenkomponenten-Schnittschranke ist es nicht.
3. **hergeleitet + gerechnet:** Außerhalb der Koordinatenklasse habe ich an Hesse lokal eine neue Freiheit gefunden, den Vierfachstern (§4): Vier Terme auf den vier Geraden durch einen Wendepunkt, mit vier paarweise verschiedenen Gewichtsrichtungen in einem zweidimensionalen Raum, erfüllen B1 genau dann, wenn das Doppelverhältnis der Gewichtsrichtungen vom Doppelverhältnis der vier Geraden verschieden ist. An so einem Stern ist die Stützungsaussage von Ungleichung P falsch. Die Beschränkung von Ungleichung P auf höchstens drei Geraden je Ort ist also nötig. Hier müsste ein Hesse-Baustein die bekannten Argumente umgehen.
4. **gerechnet:** Die bekannten Kerne S+S, F27, F40 und F108 liegen auf Hesse (über GF(4), GF(7), GF(13)). Sie benutzen dort nur das Neun-Geraden-Netz aus drei der vier Dreiecke und zeigen die bekannte Signatur (§2).
5. **gerechnet:** Die Zufallssuche (simulated annealing, auch mit Symmetrie) hat nichts gefunden. Sie findet aber auch die bekannten Bausteine nicht wieder. Nach Störung eines einzigen Terms kehrt sie nur in 10 von 40 Läufen zurück. Ihr Nichtfund hat deshalb kein Gewicht (§5.1). Belastbar sind nur die vollständig aufgezählten Nachbarschaften der bekannten Kerne (§5.2): Ein-Term-Tausch und Zwei-Term-Tausch liefern nur Varianten innerhalb des Netzes, „zwei Terme heraus, einer hinein" liefert kein x = 0.
6. **offen:** Ob es außerhalb der Koordinatenklasse einen Baustein mit ℓ < 6e gibt, auf Hesse oder anderswo. Ein globales Hindernis habe ich nicht gefunden. Die Sternzählung allein erzwingt nur ℓ ≥ 3e (§4.2).

## 1. Übersetzung der Frage

**übernommen (Quelle)** — `fable-kernsatz.md`, Satz B: Ein Kern mit ℓ Termen hat x = 3·rk R − D − rk Ψ ≥ 0. Bei x = 0 liefert Satz A ein Verfahren für ⟨3,2,m⟩ mit m = 2ℓ − rk R und r = 6m − ℓ Produkten. In der Klasse 𝔐 (rk R = D − e, σ_f = 2ℓ − 2D + 3e = 0) ist m = ℓ − e/2 und r = 5ℓ − 3e.

**hergeleitet (Hand)** — Die Steigung ist r/m = 5 − e/(2ℓ − e). Unter 54/11 liegt sie genau für ℓ < 6e. In der Graph-Buchführung der Musteranalyse (§1.2, Steigung 5 − 1/(14 − d̄)) ist ℓ/e = (15 − d̄)/2. „Mehr als ein Umweg je Farbe", also d̄ > 3, heißt daher: im Mittel weniger als sechs Terme je Gewicht. Die Musteranalyse führt die Formel für Atome mit vier oder mehr Umleitungen selbst als Extrapolation.

**übernommen (Quelle), ungeprüft** — Die im Repo geführten unteren Schranken 165/34 und 1626/335 lassen nur ℓ ≥ etwa 3,9e zu. Mit den exakten Werten bei m = 13 bis 16 bleiben als kleinste Ziele: e = 4 mit ℓ = 19 bis 23 und e = 6 mit ℓ = 24 bis 35.

## 2. Die bekannten Bausteine auf Hesse

**gerechnet (Programm)** — `hesse_lib.py`. Die Konfiguration: neun Wendepunkte von x³ + y³ + z³ = 0, zwölf Geraden (x = 0, y = 0, z = 0 und x + ωⁱy + ωʲz = 0) in vier Dreiecken, zwölf Ecken. Jeder Wendepunkt liegt auf vier Geraden, jede Ecke auf zwei, jede Gerade trägt drei Wendepunkte und zwei Ecken. Über GF(4) sind das alle 21 Punkte der Ebene.

**gerechnet (Programm)** — Drei der vier Dreiecke bilden das Neun-Geraden-Netz aus `fable-kernsatz.md` §5.1. Die drei Geraden des vierten Dreiecks sind die Farbklassen. Die Zusatzpunkte der Umleitungspaare fallen auf Ecken. So gesetzt ergibt sich über GF(4), GF(7) und GF(13) jeweils dasselbe:

| Kern | ℓ | e | D | rk R | rk Ψ | x | m | r | Einheitspaare (Satz A) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| S+S | 14 | 2 | 17 | 15 | 28 | 0 | 13 | 64 | alle erfüllt |
| F27 | 27 | 4 | 33 | 29 | 54 | 0 | 25 | 123 | alle erfüllt |
| F40 | 40 | 6 | 49 | 43 | 80 | 0 | 37 | 182 | alle erfüllt |
| F108 | 108 | 18 | 135 | 117 | 216 | 0 | 99 | 486 | nicht gebaut, nur die Zahlen |

**gerechnet (Programm)** — `ledger_check.py`: Dieselben drei Kerne über GF(2³¹ − 1), dem Modul von `kernel_ledger.py`. Alle Einheitspaare sind erfüllt, und `kernel_ledger.py` meldet für alle drei λ = υ = 0, s = 3σ, p* = 2s, chain = [0], pair = (6, 6). Das ist die Signatur der bekannten Bausteine (freie Rückkehr).

**gerechnet (Programm)** — `symmetry.py`: Die projektive Symmetriegruppe der Konfiguration hat Ordnung 216. Das Gerüst von S+S und von F40 ist unter einer Spiegelung invariant, die zwei Farben vertauscht. Das Gerüst von F27 ist unter einem Element der Ordnung 3 ohne festen Wendepunkt invariant, das die Farben zyklisch dreht. Die Gewichte werden dabei permutiert.

## 3. Koordinatenklasse: Satz W auf Hesse

**übernommen (Quelle)** — `fable-jenseits-k.md` §2, gegengelesen durch ChatGPT (trägt mit Reparatur): Sind alle W_τ Koordinatenräume, dann ist ℓ ≥ Σ_v p_v, und für jedes Atom v muss die Geradenmenge P_v erfüllen: (N) die Normalen spannen K³ auf, (S) jede Gerade trifft die übrigen in mindestens drei Orten, (E) die Relationen der Normalen werden von den Relationen an Mehrfachpunkten erzeugt. Daraus folgt p² − 7p + 9 ≥ 0, also p ≥ 6.

**gerechnet (Programm)** — `local.py q atoms`, für q = 4, 7, 13 mit gleichem Ergebnis. Geprüft sind alle nichtleeren Teilmengen der zwölf Geraden, (E) exakt als Rangbedingung:

| p | 1 bis 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Geradenmengen mit (N), (S), (E) | 0 | 414 | 720 | 495 | 220 | 66 | 12 | 1 |

- Bei p = 6 haben 360 Mengen genau drei Dreifachpunkte und 54 genau vier (vollständiges Viereck). Keine hat einen Vierfachpunkt. Das passt zu `fable-jenseits-k.md` §3 („ein Vierfachpunkt lässt keinen Platz für einen dritten Relationspunkt").
- Vierfachpunkte treten ab p = 7 auf (432 der 720 Mengen).

**hergeleitet (Hand)** — Lesart für die Auftragsfrage. Ein Vierfachpunkt liefert zwei lokale Relationen statt einer. Das senkt die Kosten nicht: Ein Atom durch einen Vierfachpunkt hat auf Hesse mindestens sieben Geraden. Die Regel „eine Spalte zurück je Umleitung" lässt sich also nicht über drei Umleitungen hinaus fortsetzen. In der Koordinatenklasse bleibt es bei ℓ ≥ 6e.

## 4. Was an Hesse lokal neu ist

### 4.1 Sternbilanz

**übernommen (Quelle), umformuliert** — Das ist die Flexform aus `fable-eine-relation.md` §1 in Sternen gezählt. Für einen Stern s (farbiger Punkt) mit k_s Termen sei ρ_s der Rang der Gewichte a_t und ψ_s der Rang der Tensoren a_t ⊗ η_t (η_t die Normale der Geraden von t). Sol_sc sei der Raum der z ∈ K^ℓ, deren Einschränkung auf jeden Stern im Zeilenraum von (a_t[i]) liegt. Sol_vec sei dasselbe mit (a_t[i]·η_t[j]). Dann ist rk R = D − dim Sol_sc, rk Ψ = Σψ_s − dim Sol_vec und

x = Σ_s (2ρ_s − ψ_s) + dim Sol_vec − 3·dim Sol_sc.

**gerechnet (Programm)** — `stars.py`: Die Identität stimmt an S+S, F27, F40 über GF(4), GF(7), GF(13), an Zufallskernen und an Beinahetreffern der Suche mit dem exakten x der Gegenprobe überein (kein Gegenbeispiel in den gerechneten Fällen). Die bekannten Kerne haben Σ(2ρ_s − ψ_s) = 0, dim Sol_sc = e, dim Sol_vec = 3e.

### 4.2 Was die Sternzählung hergibt

**hergeleitet (Hand)** — In 𝔐 mit x = 0 und σ = e/2 gilt an jedem Stern ψ_s = 2ρ_s (das ist B1), also k_s ≥ 2ρ_s. Summiert: 3ℓ = Σk_s ≥ 2D = 2ℓ + 3e, also ℓ ≥ 3e. Der Überschuss Σ(k_s − 2ρ_s) ist genau ℓ − 3e. Bei den bekannten Kernen ist er 8, 15, 22 (für e = 2, 4, 6). Unter 54/11 müsste er kleiner als 3e sein. Mehr als ℓ ≥ 3e folgt aus der Zählung nicht. Die Lücke zwischen 3,9e und 6e schließt sie nicht.

### 4.3 Der Vierfachstern

**hergeleitet (Hand)** — Ein Stern mit ρ_s = 2 braucht vier Terme, deren Tensoren a_t ⊗ η_t den vierdimensionalen Raum V_s ⊗ y^⊥ aufspannen. Bei drei Geraden durch den Ort müssen zwei der vier Terme auf derselben Geraden liegen. Bei vier Geraden mit Normalen η₁, η₂, η₁ + η₂, η₁ + κη₂ kann jede Gerade genau einen Term tragen, mit Gewichten a, b, a + b, a + μb. In der Basis a⊗η₁, a⊗η₂, b⊗η₁, b⊗η₂ sind die vier Tensoren (1,0,0,0), (0,0,0,1), (1,1,1,1), (1,κ,μ,μκ). Sie sind genau für μ ≠ κ unabhängig. κ ist das Doppelverhältnis der vier Geraden, μ das der vier Gewichtsrichtungen.

**gerechnet (Programm)** — `local.py q star`, am Wendepunkt 0 mit seinen vier Geraden:

| q | κ | Rang 4 bei vier verschiedenen Richtungen für | Rang 3 für |
|---|---:|---|---|
| 4 | 3 (= ω²) | μ = 2 | μ = 3 |
| 7 | 3 | μ = 2, 4, 5, 6 | μ = 3 |
| 13 | 4 | μ = 2, 3, 5, …, 12 | μ = 4 |

κ erfüllt κ² − κ + 1 = 0 (äquianharmonisch). Über GF(4) gibt es genau eine zulässige Wahl von μ.

**hergeleitet (Hand)** — Folgen.

- An einem Vierfachstern sind alle W_τ ∩ W_σ null, und doch gilt B1. Die Stützungsaussage von Ungleichung P (`fable-jenseits-k.md` §4: eine Spalte auf τ liegt in der Summe der W_τ ∩ W_σ) ist dort falsch. Ungleichung P lässt sich also nicht unverändert auf Orte mit vier Geraden ausdehnen.
- Die vier Geradenräume sind in keiner Basis zugleich Koordinatenräume. Ein Kern mit einem Vierfachstern liegt außerhalb der Klasse von Satz W.
- Eine Stützung ohne gemeinsame Gewichte gibt es auch bei drei Geraden, wenn eine Gerade zwei Terme trägt (Gewichte a, b auf der ersten, a + b auf der zweiten, a + μb mit μ ≠ 0, 1 auf der dritten). Das entspricht dem Dreirichtungs-Schlupfloch von Q11 aus `fable-jenseits-k.md` §5. Neu an Hesse ist nur, dass alle vier Terme auf verschiedenen Geraden liegen können.

### 4.4 Warum Hesse-eigene Terme nur im Verbund auftreten

**hergeleitet (Hand)** — Die neun Wendepunkte lassen sich nicht so mit drei Farben färben, dass alle zwölf Geraden dreifarbig sind: Die vier Geraden durch einen A-Punkt trügen je einen B- und einen C-Punkt, es gäbe also nur einen A-Punkt, und dasselbe Argument an einem B-Punkt ergäbe nur einen B-Punkt. Wer alle vier Dreiecke benutzt, muss einen Wendepunkt in zwei Farben benutzen.

**hergeleitet (Hand)** — In der Netzlage sind die Geraden des vierten Dreiecks einfarbig, und die bekannten Kerne benutzen jeden Wendepunkt in genau einer Farbe. „Hesse-eigen" nenne ich einen Term auf einer Geraden des vierten Dreiecks oder mit einem Wendepunkt in netzfremder Farbe. Jeder Stern braucht zwei Geraden (ψ_s = 2ρ_s).

- Ein Stern an einem Wendepunkt in netzfremder Farbe besteht nur aus neuen Termen, braucht also mindestens zwei.
- Durch eine Ecke des vierten Dreiecks gehen nur zwei der zwölf Geraden, beide aus dem vierten Dreieck. Ein Term auf einer solchen Geraden hat entweder eine Ecke dort oder zwei Wendepunkte in netzfremder Farbe. In beiden Fällen zieht er mindestens zwei weitere neue Terme nach sich, und spätestens der zweite benutzt einen Wendepunkt in netzfremder Farbe.

Ein Hesse-eigener Teil kommt also nur im Verbund vor. Wie groß er mindestens ist, habe ich nicht ausgezählt. Das begrenzt die Aussagekraft von §5.2: Der Tausch eines Terms kann keinen Hesse-eigenen Term enthalten, der Tausch zweier Terme höchstens einen Stern in netzfremder Farbe, aber keinen Term auf dem vierten Dreieck.

## 5. Suche

### 5.1 Zufallssuche

**gerechnet (Programm)** — `hsearch.c`, simulated annealing über Kerne (Term = Gerade, drei gefärbte Punkte der Geraden, Gewicht in K^E), exakte Ränge über GF(q). Die Auswertung der Endfassung stimmt an 120 Kernen mit der exakten Python-Rechnung überein (`verify.py`), eine frühere Fassung an 162 weiteren.

Eichung an den bekannten Größen, jeweils ohne Treffer:

| Lauf | Ergebnis |
|---|---|
| Zufallsstart, Energie x + Strafterm, (E, ℓ) = (2, 14) und (4, 27) | bleibt bei x ≥ 2 in entarteten Zuständen (fast alle Terme auf einer Geraden) |
| Zufallsstart, Energie nach der Signatur der bekannten Kerne, (2, 14), 80 Starts mit je 150 000 Schritten über GF(4) und GF(7) | bestes x = 1 in 73 Starts, kein x = 0 |
| dasselbe mit Sternbilanz in der Energie | bestes x = 2 oder 3 |
| symmetrisch (Symmetrie und Gewichtswirkung von S+S bzw. F27 vorgegeben, 7 bzw. 9 freie Terme) | bestes x = 1 (S+S), x = 3 (F27), kein x = 0 |
| Start am bekannten Kern, k Terme zufällig ersetzt, Temperatur 0,5 → 0,1 (S+S: k = 2, 4, 6, 9; F27: k = 2, 4, 6; F40: k = 3) | kein Rückweg zu x = 0 |
| dasselbe bei Temperatur 0,1 → 0,05, S+S | k = 1: 10 von 40; k = 2: 0 oder 1 von 40; k = 3: 0 von 40 |

Die Suche findet also einen bekannten Baustein nicht einmal dann zuverlässig wieder, wenn nur ein Term fehlt. Die Landschaft hat viele Zustände mit x = 1 bis 3 und keinen Zug zu x = 0. An den Zielgrößen habe ich nur kurze Läufe gemacht: (E, ℓ) = (4, 19) und (4, 23) frei über GF(4) und GF(7), (4, 21) mit der Symmetrie von F27, (6, 27), (6, 30) und (6, 33) mit einer Translation der Ordnung 3, die die Farben dreht. Je 12 bis 30 Starts mit 200 000 Schritten, bestes x zwischen 3 und 6, kein x = 0. Diese Läufe sagen nichts.

### 5.2 Vollständige Nachbarschaften der bekannten Kerne

**gerechnet (Programm)** — `hsearch` mit `nbhd=`, ausgewertet mit `variants.py`. Der neue Term läuft über alle zwölf Geraden, alle 60 geordneten Tripel aus den fünf Punkten der Geraden und alle Gewichte bis auf Skalierung. Jeder Fund ist exakt nachgerechnet.

| Ausgangskern | Körper | Tausch | geprüfte Kerne | x = 0 ohne Rückkehr zum Ausgangskern | davon außerhalb des Netzes | kleinstes x > 0 |
|---|---|---|---:|---:|---:|---:|
| S+S | GF(4) | 1 heraus, 1 hinein | 50 400 | 18 | 0 | 2 |
| S+S | GF(7) | 1 heraus, 1 hinein | 80 640 | 36 | 0 | 2 |
| S+S | GF(13) | 1 heraus, 1 hinein | 141 120 | 72 | 0 | 2 |
| S+S | GF(4) | 2 heraus, 1 hinein | 327 600 | 0 | – | 2 |
| S+S | GF(7) | 2 heraus, 1 hinein | 524 160 | 0 | – | 2 |
| S+S | GF(13) | 2 heraus, 1 hinein | 917 280 | 0 | – | 2 |
| S+S | GF(4) | 2 heraus, 2 hinein | 589 516 200 | 143 verschiedene Kerne (359 Fundzeilen) | 0 | 1 |
| F27 | GF(4) | 1 heraus, 1 hinein | 1 652 400 | 270 | 0 | 2 |
| F27 | GF(4) | 2 heraus, 1 hinein | 21 481 200 | 0 | – | 2 |
| F27 | GF(7) | 1 heraus, 1 hinein | 7 776 000 | 864 | 0 | 2 |

- Alle Funde liegen im Netz: keine Gerade des vierten Dreiecks, kein Wendepunkt in netzfremder Farbe. Sie haben dieselben Zahlen (ℓ, D, rk R, rk Ψ, m, r) wie der Ausgangskern. Acht der 143 Zwei-Term-Varianten von S+S setzen ein Umleitungspaar an eine andere Ecke des Netzes. An allen Varianten von S+S ist das Verfahren nach Satz A gebaut, alle Einheitspaare sind erfüllt. Bei F27 sind nur die Zahlen exakt nachgerechnet.
- Kürzen um einen Term („zwei heraus, einer hinein") gibt kein x = 0. Das kleinste x ist 2. Für S+S passt das zu Satz L (ℓ ≥ 14 bei e = 2 in 𝔐).
- Nach §4.4 prüfen diese Läufe vor allem, ob sich ein bekannter Kern mit Hesse-Mitteln kürzen oder örtlich abwandeln lässt. Einen Baustein eigener Bauart können sie nicht finden.

## 6. Woran es hängt

- **Atombild, Koordinatenklasse:** Die Stelle ist Satz W. (S) und (E) geben p² − 7p + 9 ≥ 0. Auf Hesse ist das nachgezählt (§3). Ein Vierfachpunkt bringt zwei Relationen, kostet aber eine siebte Gerade.
- **Außerhalb der Koordinatenklasse:** Kein Hindernis hergeleitet. Der Vierfachstern erfüllt B1 lokal und entgeht sowohl Satz W als auch Ungleichung P. Ob er sich zu einem Kern mit x = 0 schließen lässt, ist offen. Wenn ein Hindernis besteht, ist es global: Der Raum Sol_vec muss genau die 3e trivialen Hebungen enthalten, und in allen Beinahetreffern der Suche war er bei erfüllter Sternbedingung zu groß (dim Sol_vec = 8 oder 10 statt 6 bei e = 2).
- **Geradenkomponenten-Schnittschranke:** Sie ist ein Filter für vorgelegte Kerne. Ich habe sie nicht angewandt, weil kein Kandidat neuer Bauart mit kleinem x vorlag. Die Zustände mit x = 1 bis 3 aus §5.1 sind Fallen der Suche ohne erkennbare Struktur.
- **Suchverfahren:** Simulated annealing über freie Kerne taugt für diese Frage nicht (§5.1). Aussichtsreicher wäre ein Aufbau aus Sternen: erst Mengen gefärbter Geraden mit ψ_s = 2ρ_s an allen Sternen aufzählen, die einen Vierfachstern enthalten, dann Sol_vec exakt lösen.

## 7. Lücken

- Die Suche deckt die Zielgrößen (e = 4, ℓ = 19 bis 23; e = 6, ℓ ≤ 35) praktisch nicht ab.
- Die Nachbarschaften sind nur für die eine Netzlage auf Hesse und nur über kleinen Körpern gerechnet, die Zwei-Term-Nachbarschaft nur für S+S über GF(4).
- Die Herleitungen in §4 sind kurz und nicht gegengelesen. Satz W, Ungleichung P, die Flexform und die unteren Schranken sind übernommen.
- Die Aufzählung in §3 prüft die Bedingungen (N), (S), (E) an ungefärbten Geradenmengen. Sie baut keine Kerne.
- `kernel_ledger.py` rechnet modulo 2³¹ − 1. Die Kerne über GF(4), GF(7), GF(13) sind dort nicht eingegeben, nur dieselben Kerne über GF(2³¹ − 1).

## 8. Verbrauch

Drei Rechenblöcke, jeder unter 30 Minuten, auf vier Kernen, zusammen etwa 23 Minuten Wanduhr:

1. Eichung und Zufallssuche an den bekannten Größen (§5.1): etwa 5 Minuten.
2. Vollständige Nachbarschaften mit einem neuen Term (§5.2): etwa 3,5 Minuten.
3. Zwei-Term-Nachbarschaft von S+S über GF(4) (681 s), Ein-Term-Nachbarschaft von F27 über GF(7) (28 s), kurze Läufe an den Zielgrößen (151 s): etwa 14,5 Minuten.

Die exakten Python-Rechnungen (§2 bis §4, Nachrechnen der Funde) brauchen jeweils Sekunden. Keine Subagenten, keine Fremdmodelle, kein fremder Code. Aus dem Repo benutzt: `pappus/begleitchat-kernsatz-gegenprobe.py` (geladen, nicht kopiert) und `erkundung/grundfragen-programme/kernel_ledger.py`.
