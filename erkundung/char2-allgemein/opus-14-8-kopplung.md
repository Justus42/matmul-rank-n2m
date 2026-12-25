Außerhalb der Stufen, ungeprüft, kein Status.

# opus-14-8-kopplung · 14.8, h=6, (2,2,2): gemeinsame zweite Ausgaberelation über U_r

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Kopplung: Ist der sichtbare Schlüssel eindimensional (k=1<u=2), so ist U_r=⟨z,μ⟩ mit einem unbekannten binären Vektor μ auf Ω. Er ist an allen sieben Punkten derselbe. Dann gelten (K1) Rang[s z μ]=r_τ+2 und (K2) dim⟨Pfad_p, z, μ⟩≤h_p+2 an jedem Punkt p. | hergeleitet | aus Codex' Begründungen in `codex-14-8-schluss.md` §§3–4 (§1) |
| Bei k=u=2 bringt die Kopplung nichts Neues: Der Schlüssel spannt U_r schon auf. | hergeleitet | §1 |
| Die 11 Zeugen aus `opus-14-8-d2` erfüllen die Kopplung nicht. Bei jeder Wahl von μ scheitert schon ihre Hülle an einem einzelnen Punkt, an Punkt 3 oder Punkt 1. | nachgerechnet | Suche (`kopplsim`) und davon unabhängige Aufzählung (`kopplung.py`, Modus check), §3 |
| (81,1024,8226,131072): ausgeschlossen | hergeleitet und nachgerechnet | 37 Ausgaberäume: 30 schließt `opus-14-8-d2` aus, die 7 mit Zeugen fallen hier an der Kopplung (§4). Unter den übernommenen Eingängen (§0). |
| (81,1024,65536,8224): ausgeschlossen | hergeleitet und nachgerechnet | 4 Ausgaberäume: 2 bei `opus-14-8-d2`, 2 hier |
| (81,1024,65536,16544): ausgeschlossen | hergeleitet und nachgerechnet | 19 Ausgaberäume: 17 bei `opus-14-8-d2`, 2 hier |
| Keine Zerlegung gefunden, also auch keine Nachprüfung als Verfahren der Länge 69 | nachgerechnet | §4 |
| Gleichungen mit den wirklichen Pfadkoeffizienten (Rest der Ω-Pfade modulo volle reine Pfade und Blockpfade) liefern nichts über den Schlüssel hinaus | nachgerechnet, außerhalb von `run.sh` | Ansatz 1, §2. Kein Ergebnis oben hängt daran. |

**Folgerung (hergeleitet, bedingt).** Nach `opus-14-8-d2` war bei 14.8 nur noch h=6 mit u=2 in diesen drei Tafeln offen. Mit §4 bleibt unter den Eingängen von §0 dort keine Tafel. Der Bericht ist nicht gegengelesen. Alle Aussagen hängen an den übernommenen, ebenfalls ungeprüften Berichten.

**Übernommen.** Lesestand: main bei commit 383fdc2 (Merge #2065). Die Auftragsdatei kam mit commit 94f6492 hinzu. Keine Fremdmodelle. Neu sind nur dieser Bericht und der Ordner `opus-14-8-kopplung/`.

## 0. Eingänge

**Übernommen** (ungeprüft, wie in den Quellen):
- (IH_14): R₂(j)≥5j für 3≤j<14, dazu R(⟨3,2,1⟩)=6 und R(⟨3,2,2⟩)=11. Sie geht nur über die übernommenen Berichte ein. R₂(14) ist kein Eingang und wird nirgends verwendet.
- Profil 14.8 wie in `opus-14-8-d2.md`: r=69, |Ω|=19+u, |Y|=50−u, Ω-Ausgaberang 19, U_r=ker C_Ω mit dim U_r=u, Y-Pfaddimension 27−u. Hier ist u=2, also (2,2,2).
- `codex-14-8-schluss.md` §§3–4 mit `linear.py`: Schlüssel z_t, das Ausgabekriterium dim⟨(s_t,z_t)⟩=r_τ+k samt Begründung, der Punktpreis d_p≤h_p+u mit Σh_p=27−u und h_p≤dim W_p*+b_p+freie Blöcke, das h=6-Modell mit wirklichen Blockkosets.
- `opus-14-8-d2.md` §§1, 3–6:
  - die gemeinsame Auswahl (Bedingungen 1 und 2 dort);
  - die Instanzen aus `h6inst.py`;
  - die exakte Suche `search.hpp`;
  - die Entscheidungen der 60 Ausgaberäume mit u=2 in den drei Tafeln, davon 49 ausgeschlossen, 11 mit Zeugen;
  - die Hängestelle §6.

**Übernommen (Code, unverändert benutzt).** `opus-14-8-d2/h6inst.py` wird über seinen Pfad geladen. `opus-14-8-d2/search.hpp` und `common.hpp` werden eingebunden, `opus-14-8-d2/h6sim.cpp` wird übersetzt. Die Prüfsummen stehen in `ref/inputs.txt`. Neu sind nur:
- `kopplung.py`: ersetzt die Ausgabefunktion `emit` von `h6inst.py`;
- `kopplsim.cpp`: Hauptprogramm um `search.hpp`;
- `mu0.awk`: Gegenprobe;
- `run.sh`.

## 1. Die Kopplung

**Hergeleitet.** Fest sind eine der drei Tafeln, ein Blocksatz und ein Ausgaberaum mit sichtbarem Schlüssel z, wie in `opus-14-8-d2` §3. Alle 11 Ausgaberäume mit Zeugen haben k=dim⟨z⟩=1 und N=r_τ+k=19 (r_τ=18). Der Schlüssel spannt also nur eine Gerade in U_r auf. U_r hat Dimension 2. Es gibt daher einen zweiten Vektor μ∈F₂^Ω mit U_r=⟨z,μ⟩. μ ist unbekannt, aber ein einziger Vektor: U_r=ker C_Ω hängt nicht vom Punkt ab.

Codex begründet sein Kriterium in §3 so: Die Zeilenkombinationen aus der Ausgabe annihilieren den Schlüssel und erzeugen das ganze Zielbild. Das gilt für jede Spalte in U_r, also auch für μ. Genauer: Jedes λ im Zeilenraum von C_Ω liegt in U_r^⊥. Daher gilt Σλ_t(s_t,z_t,μ_t)=(Zielvektor,0,0), und diese Zielvektoren erzeugen das ganze Zielbild der Dimension r_τ. Die Spalten z und μ sind linear unabhängig. Die Zeilen (z_t,μ_t) erzeugen daher F₂². Zusammen:

- **(K1)** dim⟨(s_t,z_t,μ_t): t∈S⟩ = r_τ+2 = N+1.

Codex' Punktpreis (§4) beruht darauf, dass die Kombinationen λ∈U_r^⊥ die lokalen Pfade an p in das Bild der Y-Pfade abbilden, mit Dimension höchstens h_p. U_r^⊥ hat Kodimension 2. Die Abbildung λ↦(λ·Pfad_p, λ·z, λ·μ) hat daher ein Bild der Dimension höchstens h_p+2:

- **(K2)** d_p := dim⟨(Pfad_p(t), z_t, μ_t): t∈S⟩ ≤ h_p+2 an jedem der sieben Punkte, mit demselben μ.

Dazu kommen unverändert Σh_p=27−u und h_p≤dim W_p*+b_p+frei_p. Daraus folgen dieselben Kappen und Kosten wie in `opus-14-8-d2` §1, jetzt mit den neuen d_p.

**Hergeleitet (Unterschied zu opus-14-8-d2).** Die Suche dort prüft dim⟨Pfad_p, z⟩≤h_p+2. Das heißt: Es gibt an jedem Punkt ein eigenes μ_p, das an p lokal ist, also μ_p=φ_p(Pfad_p, z) auf S. Damit wächst die Dimension nicht. (K2) verlangt dasselbe μ an allen Punkten. Ist μ an p nicht lokal, steigt d_p um eins. Das ist die Kopplung, die §6 dort als fehlend nennt. Bei k=2 spannt z schon U_r auf. Dann sind (K1) und (K2) die alten Bedingungen.

**Hergeleitet (Codierung).** Ein Kandidat t mit Zeile (v_t, ρ_p(t)) wird verdoppelt zu (t,μ=0) und (t,μ=1). μ wird an v angehängt (N→N+1) und an jede lokale Zeile, als weitere Schlüsselkoordinate. Eine wirkliche Zerlegung wählt zu jedem t∈S die Kopie mit ihrem Wert μ_t. Diese Auswahl erfüllt (K1), (K2) und die Kosten in der verdoppelten Instanz. Gleiche Zeilen mit verschiedenem μ sind erlaubt, denn beide Kopien dürfen gewählt werden. Entschieden wird mit der unveränderten Suche `search.hpp` über abgeschlossene Mengen. Nicht codiert sind:
- C_Ω μ=0, also dass μ wirklich in U_r liegt;
- der Syzygientest mit der vollen Basis ⟨z,μ⟩;
- die Produktzahl.

Das sind Relaxationen. Ausschlüsse gelten also auch mit diesen Bedingungen.

**Hergeleitet (Fallteilung, `kopplung.py` cases()).** Die verdoppelten Instanzen sind groß: 338 bis 466 Kandidaten. Einige laufen direkt zu lange (§6). Deshalb wird nach den Punkten geteilt, an denen μ lokal ist. Die Punkte stehen in einer Kette p₁,…,p₇, geordnet nach der Dimension D_p des Spanns L_p aller lokalen Zeilen.
- **Fall B(p_j, φ):** μ ist an p₁…p_{j−1} nicht lokal und an p_j lokal, mit μ=φ(ρ_{p_j}) für eine Linearform φ auf L_{p_j}. Jede Form auf dem Spann der gewählten Zeilen setzt sich auf L_p fort. Jeder Kandidat erhält μ=φ(ρ_{p_j}(t)), unverdoppelt.
- **Fall R:** μ ist an keinem Punkt lokal. Dann wächst d_p an allen sieben Punkten um eins, und die Werte μ_t beeinflussen nur noch (K1). Die Kandidaten bleiben unverdoppelt mit μ=0. Dazu kommt ein Kandidat z* mit v=e_μ und lokaler Zeile e_μ an allen Punkten. Jede wirkliche Auswahl S mit μ ergibt S∪{z*}, das die Bedingungen ebenso erfüllt.
- **Nicht lokale Punkte:** An p₁…p_{j−1} wird das μ-Bit aus den lokalen Zeilen gestrichen. Ein Zusatzkandidat f* mit neuem Ausgabebit (er muss gewählt werden) und einer neuen lokalen Dimension genau an diesen Punkten erzwingt dort d_p+1.

Jede Auswahl fällt in genau einen Fall: in B mit dem ersten Kettenpunkt, an dem μ lokal ist, sonst in R. φ und φ+Schlüssel geben dieselbe Instanz bis auf den Basiswechsel μ→μ+z. Solche Paare werden einmal geschrieben. φ mit μ∈⟨z⟩ entfällt wegen (K1).

**Hergeleitet (Entscheidung, `kopplsim.cpp`).** Je Instanz rechnet `kopplsim` wie `h6sim`:
- Stufe 5: Punktpreis je Punkt einzeln. Scheitert sie, lautet das Ergebnis «local».
- Stufe 6: die gemeinsame Suche auf allen Punktpaaren, dann auf allen sieben Punkten. Scheitert sie auf einem Paar, lautet das Ergebnis «sub», sonst «full».

Bei «sub» gehen die übrigen Punkte nur mit ihrem Preis aus Stufe 5 ein. Das ist eine Relaxation, also schließt auch «sub» aus. Ein Ausgaberaum gilt als ausgeschlossen, wenn seine verdoppelte Instanz oder jeder seiner Fälle ausgeschlossen ist.

## 2. Ansätze

1. **Gleichungen statt Ränge** (kein Fortschritt). Für jede Instanz habe ich die Ω-Pfade mit ihren wirklichen Koeffizienten modulo F+B reduziert. F sind die vollen reinen Pfade aller Punkte und Farben, B die gewählten Blockpfade. Gefragt war, ob die Reste eine Gleichung über den Schlüssel hinaus tragen. In allen Instanzen der drei Tafeln war der Rest eine Funktion des Schlüssels: Spann der Reste der Dimension 1 bei k=1 und 2 bei k=2. Das passt zu Codex §4: Der Produktrest steht schon in der Schlüsselzeile. Gerechnet außerhalb von `run.sh`, Skript nicht beigelegt.
2. **Verdoppelte Instanz direkt** (Teilfortschritt). Die Kopplung aus §1 wird direkt entschieden. Für die Ausgaberäume 146, 148 und 177 geht das schnell. Die Räume 7 und 9 brauchen je 6 bis 8 Minuten. Raum 11 brach ich nach 27 Minuten bei 7 GB ab, Raum 187 nach über 20 Minuten bei 10 GB (§6).
3. **Fallteilung nach lokalem μ** (entscheidet alles). Siehe §1.

Die Abbruchregel greift nicht.

## 3. Die Zeugen von opus-14-8-d2

**Nachgerechnet** (`ref/witness.txt`, `ref/check.txt`). Jede Zeile beschränkt die verdoppelte Instanz auf die Hülle der d2-Zeugen (PICKS aus `opus-14-8-d2/ref/h6sim.txt`), mit beiden μ-Kopien. «Spann» ist die Dimension des lokalen Spanns dieser Hülle mit μ.

`kopplsim` liefert für alle 11 Zeugen «local»: Stufe 5 scheitert schon. Unabhängig davon zählt `kopplung.py` (Modus check) ohne `search.hpp` an jedem Punkt alle Unterräume des lokalen Spanns mit Dimension gleich der Kappe auf. Sie sind die gemeinsamen Kerne von Linearformen in reduzierter Stufenform. Getestet wird, ob die Kandidaten darin Ausgaberang 20 erreichen. Beide Verfahren stimmen überein.

| Raum | Tafel | d₁…d₇ (d2) | Spann mit μ | Kappen | scheitert an |
|---:|---|---|---|---|---|
| 7 | (81,1024,8226,131072) | 6 6 6 5 6 4 5 | 7 7 7 6 7 5 6 | 6 6 6 6 6 6 6 | 3, 5 |
| 9 | (81,1024,8226,131072) | 6 6 6 5 6 4 5 | 7 7 7 6 7 5 6 | 6 6 6 6 6 6 6 | 3 |
| 11 | (81,1024,8226,131072) | 6 5 6 5 6 5 5 | 7 6 7 6 7 6 6 | 6 6 6 6 6 6 6 | 3 |
| 12 | (81,1024,8226,131072) | 6 5 6 5 6 5 5 | 7 6 7 6 7 6 6 | 6 6 6 6 6 6 6 | 3 |
| 25 | (81,1024,8226,131072) | 6 6 6 5 6 4 5 | 7 7 7 6 7 5 6 | 6 6 6 6 6 6 6 | 3 |
| 29 | (81,1024,8226,131072) | 6 6 6 5 6 4 5 | 7 7 7 6 7 5 6 | 6 6 6 6 6 6 6 | 3, 5 |
| 31 | (81,1024,8226,131072) | 6 5 6 5 6 5 5 | 7 6 7 6 7 6 6 | 6 6 6 6 6 6 6 | 3 |
| 146 | (81,1024,65536,8224) | 6 6 5 5 4 6 6 | 7 7 6 6 5 7 7 | 6 6 6 6 6 6 6 | 1 |
| 148 | (81,1024,65536,8224) | 6 5 6 5 6 5 6 | 7 6 7 6 7 6 7 | 6 6 6 6 6 6 6 | 3 |
| 177 | (81,1024,65536,16544) | 6 6 6 5 6 5 5 | 7 7 7 6 7 6 6 | 6 6 6 6 6 5 6 | 1, 2, 3, 5, 6 |
| 187 | (81,1024,65536,16544) | 6 5 5 5 6 6 6 | 7 6 6 6 7 7 7 | 6 5 6 6 6 6 6 | 1, 2, 5, 6, 7 |

**Hergeleitet (Lesart).** An den genannten Punkten liegt der Zeuge schon an der Kappe. Die Kopplung verlangt dort ein lokales μ. Keine Linearform auf der Hülle liefert ein μ, mit dem die Kandidaten der Hülle Ausgaberang 20 erreichen. Die Zeugen nutzten also an diesen Punkten jeweils ein anderes μ_p. Das schließt nur die gefundenen Zeugen aus. Alle Auswahlen deckt §4 ab.

## 4. Alle Auswahlen der drei Tafeln

**Nachgerechnet** (`ref/plan.txt`, `ref/summary.txt`, `ref/tables.txt`). Gerechnet wird über alle Kandidaten der 11 Ausgaberäume mit d2-Zeugen, nicht nur über die Hüllen der Zeugen. Die übrigen 49 Ausgaberäume der drei Tafeln schließt `opus-14-8-d2` schon ohne Kopplung aus. Die Kopplung verschärft nur, also bleiben sie ausgeschlossen. `run.sh` rechnet diese 60 Entscheidungen mit `h6sim` nach (`ref/plain-d2.txt`: 60 von 60 gleich).

Vier Ausgaberäume ergeben zeichengleich dieselbe verdoppelte Instanz wie ein früherer: 12 und 31 wie 11, 25 wie 9, 29 wie 7. Sie erben dessen Entscheidung.

| Raum | Tafel | Verfahren | Fälle | Ergebnis |
|---:|---|---|---|---|
| 7 | (81,1024,8226,131072) | Fallteilung | 386: 17 local, 369 full | ausgeschlossen |
| 9 | (81,1024,8226,131072) | Fallteilung | 386: 17 local, 369 full | ausgeschlossen |
| 11 | (81,1024,8226,131072) | Fallteilung | 394: 17 local, 377 full | ausgeschlossen |
| 12, 31 | (81,1024,8226,131072) | wie 11 | – | ausgeschlossen |
| 25 | (81,1024,8226,131072) | wie 9 | – | ausgeschlossen |
| 29 | (81,1024,8226,131072) | wie 7 | – | ausgeschlossen |
| 146 | (81,1024,65536,8224) | direkt | 1: sub | ausgeschlossen |
| 148 | (81,1024,65536,8224) | direkt | 1: full | ausgeschlossen |
| 177 | (81,1024,65536,16544) | direkt | 1: sub | ausgeschlossen |
| 187 | (81,1024,65536,16544) | Fallteilung | 2618: 58 local, 2560 sub | ausgeschlossen |

Je Tafel (`ref/tables.txt`):

| Tafel | Ausgaberäume (u=2) | ausgeschlossen bei d2 | mit d2-Zeugen | hier ausgeschlossen | Ergebnis |
|---|---:|---:|---:|---:|---|
| (81,1024,8226,131072) | 37 | 30 | 7 | 7 | ausgeschlossen |
| (81,1024,65536,8224) | 4 | 2 | 2 | 2 | ausgeschlossen |
| (81,1024,65536,16544) | 19 | 17 | 2 | 2 | ausgeschlossen |

Keine Instanz und kein Fall besteht, also gibt es keine Zerlegung, die als Verfahren der Länge 69 nachzuprüfen wäre.

## 5. Gegenproben

**Nachgerechnet** (`ref/gegenproben.txt`, `ref/mu0-witnesses.txt`, `ref/plain-d2.txt`):
- **Ohne Verdopplung** (Modus plain): Die 60 unverdoppelten Instanzen gehen durch `h6sim` von `opus-14-8-d2`. Alle 60 Entscheidungen stimmen mit `opus-14-8-d2/ref/h6sim.txt` überein, auch die 11 Zeugen. Die Instanzen von `kopplung.py` sind also die von d2.
- **Ohne zweite Relation** (mu0): In den Zeugenhüllen bleiben nur die Kopien mit μ=0, die μ-Spalte fällt weg (N→N−1, `mu0.awk`). Alle 11 Zeugen kommen zurück, mit den Dimensionen aus d2. Der Ausschluss in §3 beruht also allein auf der zweiten Relation.
- **Gleichwertige Suchvarianten** auf einer Stichprobe aus den ersten 40 Fällen von Raum 7 und der direkten Instanz von Raum 146: ohne Schranke 2 (nobound2), ohne Stufe-5-Untergrenzen (simlb), ohne verbotene Geschwister (noforbid). Jede gibt dieselbe Ausgabe. Nur alle sieben Punkte statt erst der Paare gibt dieselben Entscheidungen.
- **Beide Verfahren an Raum 146:** Er wird einmal direkt entschieden (sub) und einmal über die Fallteilung (362 Fälle, keiner besteht).
- **Außerhalb von `run.sh`** (`ref/aussen-direkt.txt`, wird nicht verglichen): verdoppelte Instanzen direkt mit `h6sim`, ohne Fallteilung. Die Räume 7 (395 s) und 9 (451 s) sind dort ebenfalls ausgeschlossen («full»), passend zur Fallteilung. Ebenso 146, 148 und 177. Bei den Räumen ohne d2-Zeugen, soweit gerechnet, steht durchweg ein Ausschluss. Raum 11 habe ich nach 27 Minuten abgebrochen.

**Hergeleitet (Anmerkung zu einer älteren Gegenprobe).** Mein erster Entwurf der Gegenprobe ohne zweite Relation setzte wie `simrank` in `opus-14-8-d2` §7 den geforderten v-Rang auf N−1 herab. Er gab nur 7 der 11 Zeugen zurück. Der Grund liegt in `search.hpp`: Die Verzweigung wählt eine Form φ≠0, die den Spann von C annulliert, und verlangt einen Kandidaten mit φ(v)=1. Das ist nur bei gefordertem vollem Rang N vollständig. Bei Rang N−1 kann eine Lösung ganz in ker φ liegen. `simrank` ist also keine reine Abschwächung der Suche. Die Entscheidungen von `opus-14-8-d2` berührt das nicht, denn dort rechnet jeder echte Lauf mit vollem Rang. Ersetzt habe ich die Probe durch mu0, das die Instanz selbst ändert und vollen Rang behält.

## 6. Laufzeit und Grenzen

**Nachgerechnet.** Direkt verdoppelt (Ansatz 2, `ref/aussen-direkt.txt`):
- Raum 7: 395 s, 9,7 Mio. Knoten;
- Raum 9: 451 s;
- Raum 148: 74 s;
- Raum 177: 97 s;
- Raum 11: nach 27 min bei 7 GB abgebrochen;
- Raum 187: nach über 20 min bei 10 GB abgebrochen.

Mit Fallteilung liegen die Räume 7 und 9 bei je rund 200 s, 11 bei rund 1000 s und 187 bei rund 450 s. Daher rechnet `run.sh` die Räume 146, 148 und 177 direkt und die übrigen mit Fallteilung, in zwei Teilen parallel.

Offen bleibt nichts innerhalb dieses Modells. Die Grenzen liegen in den Eingängen:
- Das h=6-Modell und das Ausgabekriterium von Codex sowie die Instanzen und Ausschlüsse von `opus-14-8-d2` sind übernommen und ungeprüft.
- Die Herleitung von (K1) und (K2) in §1 stützt sich auf Codex' Begründungen in §§3–4. Wer sie prüft, sollte vor allem dies prüfen: Die Kombinationen in U_r^⊥ bilden an jedem Punkt in das Y-Pfadbild ab, mit Dimension höchstens h_p.

## 7. Reproduktion

**Nachgerechnet.** `opus-14-8-kopplung/run.sh` (POSIX) übersetzt `opus-14-8-d2/h6sim.cpp` und `kopplsim.cpp` und rechnet:
1. die Instanzen: plain, witness, check, plan (`ref/instances.txt`, `ref/check.txt`), dazu die Prüfsummen der übernommenen Dateien (`ref/inputs.txt`);
2. plain mit `h6sim` und Abgleich mit d2 (`ref/plain.txt`, `ref/plain-d2.txt`), parallel dazu die Zeugenhüllen (`ref/witness.txt`); dann den Entscheidungsplan in zwei Teilen (`ref/plan.txt`, `ref/summary.txt`, `ref/tables.txt`);
3. die Gegenproben aus §5 (`ref/gegenproben.txt`, `ref/mu0-witnesses.txt`).

Jede Ausgabe wird mit `ref/` verglichen. Es laufen immer höchstens zwei Prozesse. Benötigt werden Python 3 (ohne Zusatzpakete, kein pip) und ein C++17-Compiler. Die Ordner `opus-14-8-d2/` und `codex-14-8-schluss/` müssen daneben liegen.

Reproduktionslauf mit `PYTHONSAFEPATH=1 taskset -c 0,1 sh run.sh`, also auf genau zwei Kernen: Rückgabecode 0, «Referenzvergleich identisch», Laufzeit 1469 s (24,5 min). Der Lauf mit `--write` brauchte 1542 s. Die Grenze von 30 Minuten ist damit nur mit etwa 15 bis 20 Prozent Luft eingehalten.

| Datei | Inhalt |
|---|---|
| `kopplung.py` | Instanzen: plain, verdoppelt, Zeugenhüllen, Prüfung check, Fallteilung, Plan |
| `kopplsim.cpp` | Entscheidung je Instanz mit `opus-14-8-d2/search.hpp`: Stufe 5, Paare, alle sieben Punkte |
| `mu0.awk` | Gegenprobe ohne zweite Relation |
| `run.sh` | Reproduktion und Referenzvergleich |
| `ref/` | Referenzen; `ref/aussen-direkt.txt` stammt aus Läufen außerhalb von `run.sh` |
