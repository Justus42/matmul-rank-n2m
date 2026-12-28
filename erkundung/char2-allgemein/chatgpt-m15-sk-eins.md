Außerhalb der Stufen, ungeprüft, kein Status.

# m = 15: Restatlas und Kurventest auf der reinen Verlustlinie

**Lesestand (übernommen/geprüft):** `709e2500f367e1cf82e4f16134095d3ec7f27e96`, [Commit](https://github.com/Justus42/matmul-rank-n2m/commit/709e2500f367e1cf82e4f16134095d3ec7f27e96), erster Main-Commit mit `erkundung/char2-allgemein/auftrag-chatgpt-m15-sk-eins.md`; Vorgänger `d62c56a113582131c7c1eae7b95824534fa080f2` liefert HTTP 404 für dieselbe Datei. Nur lesend, 28.12.2026. Eine Sitzung, keine Fremdmodelle/Subagenten, kein Lean. Voraussetzung (IH₁₅), **nicht** R₂(15).

## Ergebnistafel

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Konsolidierte Restliste, insbesondere neue Projektionsgrenze B−2 statt B−1; Nr.11 auch ohne B*=25, Qm-D2 mit neuer stärkerer Kapazität | übernommen, Teil 1 | sämtliche lokalen m15-Zeilen, keine neue Rechnung zur Lagebilanz |
| Exakter F₄-Spezialatlas, 1.441.536 Annullatorebenen → 1.599 Bahnen eines binären Untergruppenwechsels; 46 T-Tafeln durch elf Vertreter abgedeckt | hergeleitet/nachgerechnet, §2 | sₖ=1, B*=25, h=7, j=2, m′=15 |
| Gemeinsamer polynomialer K₁-Kanal, primitiver Relationsoperator und voller Brent-Spanntest: 46.260 L- bzw. 6.405.120 Q-Kurven vor Filtern → 1.875 L / 14.250 Q | hergeleitet/nachgerechnet, §3 | L bei zehn Vertretern; Q bei allen elf (nur Nr.23) |
| Gemeinsamer Ausgabesignaturtest, tatsächliche Einzel-/Dreier-Farbblöcke: 4.497 → 2.478 L-Kurve–u-Zeilen; 7.686 → 2.388 Q-Zeilen; keine Entfernung wegen einer Kappe | hergeleitet/nachgerechnet, §4 | vollständiger Kurven-Oberatlas, kein vollständiger Faktorlift |
| **Alter echter Einpunkt-Singularfall Nr.23 entfällt**: bei T-Vertreter 8 alle 1.134 Q-Kurven nach Universaltest entfernt; bestehender L-Ausschluss übernommen | nachgerechnet/übernommen, §5 | (1,2)-Annullatorkurve; unter den Eingängen von h-sieben §§2.4,3.2 |
| **Alle Reste von Nr.14 und 20 sowie die Q-Kurven von Nr.23 liegen auf denselben drei T-Tafeln 0,1,2.** Bei T=4,5,7,8 bleibt keine der drei Zielzeilen | nachgerechnet, §5.1 | nullbasierte T-Nummern von liftiso.jsonl; Nr.14/20 Vertreter 8 bereits im Vorbericht |
| **Kleinster neuer Rest: 495 explizite Kurven-Oberbahnen** (L:97/101/190 nach u=1/2/3; Q:107 bei u=3); 308 mit positivem notwendigem Signaturraum, nur noch 187 aufgrund einer Kappe | nachgerechnet, §5.1 | `ref/final-compressed.jsonl`; keine der drei Profilzeilen insgesamt entfernt |

**Beleggrenze:** alle neuen Ausschlüsse sind relativ zum übergebenen h7-Atlas und den dortigen Roh-/Blockeingängen, nicht zu einem fremdgeprüften vollständigen m15-Beweis. Insbesondere theta-drei-vier, h-sieben, B23 und die eigentliche m15-Registerkette werden nicht durch diese Rechnung erneut gegengelesen. Die Gegenlesungen `opus-gegenlesung-mehrkanal-pole.md` und `opus-gegenlesung-rohrelationssatz.md` am Lesestand bestätigen die allgemeinen Werkzeuge mit den dortigen Präzisierungen, unter ihren Eingängen. Die neue Rechnung verwendet keine stärkere m′=14-Projektion.

## Teil 1 — Restliste vorab (übernommen; kein neuer Filterlauf für diese Bestandsaufnahme)

### 1.0 Leseschlüssel und globale Ausgangslage

Alle relativen Dateinamen unten liegen in `erkundung/char2-allgemein/`, sofern nicht anders angegeben. Nr. sind die Indizes **0…50** aus `chatgpt-m15-theta/rows.json` nach den Vorfiltern, nicht die Nummern 15.i des DIM-Profils. Tupel `(u,dΩ,q)` in dieser Reihenfolge; D=dΩ+q, ℓ₀=D−u; B, ε wie in theta. `LB` = `antigravity-m15-lagebild.md` §1. `R3` = `chatgpt-m15-r3h.md`; `H7` = `chatgpt-m15-r3h-h-sieben.md`; `ZV` = `chatgpt-m15-theta-drei-vier.md`; `Roh` = `chatgpt-f2-rohrelationssatz.md`; `MK`, `PO` = `chatgpt-defektquotient-mehrkanal.md`, `chatgpt-f2-transporterbuedel-pole.md`; `QD2` = `antigravity-m15-qm-d-zwei.md`; `QM` = `antigravity-m15-qm.md`. Prüfsummen der benutzten Quellen stehen im ZIP.

**Übernommen:** `opus-m15-f2-lage.md` §§2–5 hat nach DIM, Kubik, Lemma F, Q0, 2g≤d+e genau 15.1, 15.2, 15.3, 15.9, 15.10; in der älteren Lageübersicht `erkundung/lage-n2m.md` ist der straffe Einrelationenrest noch nicht abgetragen. LB fasst die 51 theta-Zeilen zusammen (Opus' frühere Zählung vor weiteren Filtern: 53). Die sachliche Zuordnung richtet sich nach dem neueren konkreten Register, nicht nach der älteren Übersicht. R₂(15) liegt nicht als Eingang vor, und R₂(14)=70 wird hier nur als Teil von (IH₁₅) verwendet. Die folgende Übersicht ist kein Statuswechsel.

| Hauptzweig | Rest am Lesestand | Fundstelle |
|---|---|---|
| 15.1, 15.2, 15.3 θ=0 | in der straffen Kette kein Rest ausgewiesen, relativ zu E3–E7; die vier straffen Defektprofile sind zudem separat gegengelesen | Opus-Lage §3, LB §1.1; `chatgpt-sechzehner-defekt-m15.md`, `opus-gegenlesung-defekt-m15.md` |
| 15.3 θ≥1 | offen, n=4, k_H=11 (2 Tupel) bzw. 12 (16 Tupel), (k_H,L)=(11,21),(12,23),(12,24). Keine zusammengeführte Endliste; insbesondere fehlende Bilanz/Normalenpreise, anders als bei m=13/14 | Opus-Lage §§4–5.2, LB §1.1; nicht aus dem h7-Atlas ableitbar |
| 15.9/15.10 | siehe nachfolgende 51er-Zuordnung | `chatgpt-m15-theta.md` §6, LB §1.2 |

### 1.1 R3h und erledigte lineare Nachbarn (k_H=14)

| Nr. | Tupel | Teilfall / kleinster übernommener Rest (vor diesem Auftrag) | genaue Fundstelle |
|---:|---|---|---|
| 11 | (1,1,2) | h=6, m′=15: B*=25 leer nach Roh; B*=26 nur ursprüngliche Marken 16,63; 14.988+14.988 = 29.976 gelockerte Schnittmodelle mit wirklicher Rohrelation. m′=14, B*=24: 97 erreichbare Marken. B*=23 nach neuer Zweiverlustgrenze nicht pauschal leer; ℓ₀=2-Register vorhanden, genaue Zuordnung der jüngeren B23-Marken zu Nr.11 noch nicht konsolidiert. | Roh §§5.1–5.3, `ref/lift11.txt`; `chatgpt-m15-r3h-nr17.md` §5, `11-r14-B24-reachable.txt`; ZV §3.3, `ref/out/test1.txt` |
| 13 | (1,2,1) | h=6, m′=15, B*=26: fünf T und die gemeinsame Ausnahmekopplung entfernt; alter m′=14-Teil war leer unter (4). Ohne (4) B*=24 möglich, zu diesem neu zugelassenen Rand kein vollständiger Nr.13-Endtest sicher zugeordnet. | `chatgpt-m15-r3h-nr13.md` §§0–4; R3 §4; ZV §§1,3.3 (B=26 erlaubt B*=24); `ref/out/test1.txt` enthält den jüngeren allgemeinen Rand |
| 17 | (2,1,2) | h=6, beide Vollbildregister entfernt; B25 auch analytisch verkürzt. m′=14 B*=23 leer; die acht B24-Markierungen unter höchstens zwei Verlustorten durch den älteren Test abgedeckt; kein Rest auf diesen Eingängen. | `chatgpt-m15-r3h-nr17.md` §§1–4, Roh §5.1, ZV §3.3, `ref/out/final17-23.txt`, `final17-24.txt` |
| 19 | (2,2,1) | h=6, m′=15, B*=26: sämtliche 272 Schnitte entfernt, alter m′=14-Schluss unter (4); der neu erlaubte B24-Rand nicht sicher zeilengenau zugeordnet. | `chatgpt-m15-r3h-nr19-farblift.md` §§0–5; ZV §3.3, `test2.txt` |
| 14 | (1,2,2) | h≤6 linear: bei m′=15 B*=25 90 T/1856 Marken, B*=26 5 T/206 Marken; m′=14 B*=24 61 T/1507 Marken im alten Register, neues B23 bei ℓ₀=3 nicht pauschal leer. h=7,j=2: siehe unten; h≥8 und j=3-Zweig entfernt. | R3 §§5–6; ZV §3.3 `test1.txt`; PO §§1–3; H7 §§1–3 |
| 20 | (2,2,2) | h≤6 linear: m′=15 B*=25 66 T/680 Marken, B*=26 5 T/142 Marken; m′=14 B*=24 62 T/136 Marken im alten Register; neuer B23 bei ℓ₀=2 nicht pauschal leer. h=7,j=2 siehe unten. | R3 §§5–6, ZV §3.3 `test2.txt`, H7 §§1–3 |
| 23 | (3,2,2) | h≤6 linear: m′=15 B*=25 leer, B*=26 12 Marken → 248 genaue Block-/Signaturmarken. m′=14 B*=23 leer; B*=24 zwei Marken W=65/129 auf T=(81,1024,8226,131072); H7 dazu vier Block-/Signaturmarken. Reine Sechserquadriken leer bei B*≥23. | R3 §§5–6, H7 §5 (`six.py` und Restregister), ZV §3.2–3.3 `ref/out/final23-24.txt` |
| 21,22 | (3,1,2),(3,2,1) | alte reine Rang-drei-Zweige leer, bezüglich der alten Registereingänge; bei m′=14 ist der zusätzliche B−2-Rand für ℓ₀=0 und u≤3 durch ZV §3.2 behandelt (B≥25). | `chatgpt-m15-theta-drei.md` §§2–5, ZV §3.2 |
| 24 | (4,2,2) | reine Lage: dim K₀=1 (24 Modelle, 60 Marken) entfernt; dim K₀=2, h≤7, ohne vollständiges Zweikanalregister. Keine Übertragung des u≤3-Tests auf u=4. | `chatgpt-m15-theta-drei.md` §8; LB §3 `direct4-rest.txt` |
| 0,1; 9,10,12,15,16,18 | R3e; R3l | gemäß LB §1.2 A aus den dort übernommenen linearen Eingängen entfernt, keine neue Rechnung und kein neuer Projektionsschluss | theta-drei §6, `chatgpt-m15-theta-zwei.md` |

**Präzisierung zur alten Projektionsannahme (übernommen):** ZV §§1–2 zeigt B*≥B−2 im m′=14-Zweig. Der stärkere Preis (4) aus theta-drei (B*≥B−1) darf nicht benutzt werden, wenn er nicht separat hergestellt wurde. Die Zusammenfassung `ZV/ref/out/summary.txt` listet explizit positive B23-Modelle bei ℓ₀=2/3: `test1.txt` 384/452, `test2.txt` 504/498, `test3.txt` 517/502 (übernommene Registerzählung; keine neu zugeordnete Tupelzählung). Daher habe ich die fehlende Zuordnung bei Nr.11,13,14,19,20 bewusst offengelassen. ZV trägt die verbesserten Nr.17/23-Schlüsse ausdrücklich in §3.3 nach; kein pauschaler Freispruch des kompletten 14er-Sechserregisters aus der leeren B23-Liste mit ℓ₀=1.

### 1.2 Gemeinsamer h7-Rand der Nr.14/20/23 (übernommen)

| m′, B*, j(ℒ), sₖ | Stand vor diesem Bericht | Register/Fundstelle |
|---|---|---|
| h≥8 bzw. h=7,j=3 | kein Rest nach Pol/Bündelpreis | PO §1; MK §2; `opus-gegenlesung-mehrkanal-pole.md` |
| 14, B*=23,j=2 | gesamter B23-Rand einschließlich binärer Kern, Nichtbinärtangente, Diagonalzweig entfernt, **bedingt** auf ZV und die späteren Berichte | ZV §§4–5; `chatgpt-m15-h-sieben-b23.md` §§2–5, `chatgpt-m15-b23-diagonal.md`, `chatgpt-m15-b23-kern.md` §§6–7 |
| 14,B*≤22 bzw. ≥24,h=7 | B*≤22 nicht möglich nach Zweiverlust, ≥24 nach Satz S nicht möglich | ZV §§1–2; PO §2.1 |
| 15, B*=25,j=2,sₖ=2 Faktorfall | Diagonalzweig entfernt; übrige Poltypen entfernt | PO §§3–4, H7 §1 (alle drei Diagonalregister leer) |
| 15, B*=25,j=2,sₖ=1 | zehn L-Tafeln für Nr.14/20 (Vertreter 8 L alt leer), elf Tafeln für Nr.23 einschließlich (1,2)-Typ | H7 §§2.3–2.4, `ref/liftiso.jsonl` |
| echter Einpunkt-Singularfall | lineare Kurve bereits entfernt; Nr.23 einzig (1,2) auf alter Tafel (Vertreter 8) | H7 §3.2, PO §5 |

**Nach dem vorliegenden Auftrag** ist die letzte Zeile ganz entfernt; die Verlustlinie bleibt im präzisen 495-Bahnen-Kurvenregister des zweiten Teils. Der B23-Abschluss wird durch diesen Bericht weder erneut beansprucht noch erweitert.

### 1.3 Qm (k_H=15, alle 18 Zeilen; übernommen)

Die Zahlen in den D=2-Zeilen beziehen sich jeweils nur auf den linearen Sechserraum h=6,c=4,K₀=0,dim K₁=1. Roh §4 entfernt dort B*=25/26. QD2 hat in einem anderen Ordnungsparameter `(P_b,T_b,s_b)` weitere Q-Form- und Blocktests; die volle Kreuzung der beiden positiven Restregister ist nicht sicher publiziert. Beide notwendigen Schranken sind anzuwenden, ich gebe ihre Schnittmenge **nicht** durch Multiplikation/Addition von Zählwerten vor. `ref/qmprice.txt` = Register von Roh; QD2 §5 weist die Formklassen pro Zeile aus.

| Nr. (Profil) | (u,dΩ,q) | Rest / Register |
|---|---|---|
| 4 (15.9) | (0,1,1) | h=5,c=5: 73+2916 Quadrikstifte (QM §4); h=6,7 mit e=1 nicht allgemein registriert (QM §5) |
| 7 (15.9) | (1,1,1) | h=5…8,K₀≤1,K₁≤3,e=1; h6,c4,K₀=0 nur die fünf Tafeln Nr38 (QM §5, Roh §4 für den angegebenen Rahmen); Rest Mehrkanal/konstant ohne Vollregister |
| 26 | (0,0,2) | Roh §4 82 Tafeln / 2102 Wp nach B*≥27, QD2 §3.2/§5 (25,0,6):321; (24,1,5):396; ≤23:404 vor neuer Kreuzung. Konstantes H h5: Quadrikstifte nicht aufgezählt |
| 28 | (0,1,1) | Roh §4 82 Tafeln /2001 Wp; QD2 §3.2/§5 (26,0,4):96; (25,1,3):108; ≤24:114 vor Kreuzung. Konstantes H h5: B*≥26-Stifte nicht aufgezählt |
| 30 | (0,2,0) | 82 T B*≥27, QD2 §3.1/§5: bei (27,0,2) 53 B27 entfernt, 29 B28 bleiben (T32:361/544 θ-Klassen); (26,1,1),(25,2,0) 82 T. h5: 73+2916 Stifte für binäre μ, vierquadrischer nichtbinärer Fall nicht aufgezählt |
| 34 | (1,0,2) | Roh §4 nur 5 T /57 Wp (anstelle 127); QD2 §3.2/§5 Blockzählung 5/32/80/127 vor Kreuzung. h5 offen, α(z) und d−dΩ=2 |
| 36 | (1,1,1) | Roh §4 nur 5 T /57 Wp (anstelle 17); QD2 §3.2/§5 Blockzählung 5/5/8/17 vor Kreuzung. h5 offen, α(z) und d−dΩ=1 |
| 38 | (1,2,0) | 5 T: QD2 §2/§5 B27 Einzelblock (27,0,1) entfernt, Dreier (26,1,0) u₁=0 entfernt, B27 u₁=u₀ Rest 8288 (654/3657 θ),96 (406/2067), Vertreter 4128/4192; B28 123/544 bzw.239/544 θ; h5 konstantes H mit U_r≠0 nicht aufgezählt |
| 29 | (0,1,2) | D=3, QM §5 ohne Mehrkanalregister; PO §6.1 entfernt maximalen j=3,u=0-Zweig, kleinere j und h≤6 offen |
| 31 | (0,2,1) | D=3, wie Nr29; B=26 |
| 37 | (1,1,2) | D=3, QM §5; max j=3: h8 und Rang-drei-Relationen leer, zwei Rang-eins-Modelle in PO §6.1 (Zuordnung zu einzelnen Tupeln nicht separat verzeichnet). Roh §4 nur für injektiven h6-Teil m′=15: B25 fällt. |
| 39 | (1,2,1) | D=3, wie Nr37, B=26; niedrigere j/h offen |
| 43 | (2,1,2) | D=3; max j=3,u=2 leer (PO §6.1); injektiver h6-Teil B25 leer (Roh §4), andere h≤6 / j offen |
| 45 | (2,2,1) | D=3; max j=3,u=2 leer; kleinere j/h≤6 offen (PO §6.1, QM §5) |
| 32 | (0,2,2) | D=4, B25, h≤12,K₁≤7; kein vollständiges Mehrkanalregister (QM §5) |
| 40 | (1,2,2) | D=4, kein vollständiges Mehrkanalregister (QM §5) |
| 46 | (2,2,2) | D=4, kein vollständiges Mehrkanalregister (QM §5) |
| 49 | (3,2,2) | D=4, kein vollständiges Mehrkanalregister (QM §5) |

Zum j=3-Rand bei D=3: PO §6.1 nennt bei u=1 genau zwei Rang-eins-Normalformen `(R=[1,1,0],d=1,(f,g)=(2,1) oder (1,2))`, die gemeinsamen Modelle nach der dortigen Rang-/Polarprüfung. Kein separater Nachweis, welche dieser beiden das exakte ℓ₀-, q- und Einzelprofil aller 15.10-Zeilen erfüllt. Das ist die explizite Zuordnungsgrenze.

### 1.4 Übrige k_H=15-Zeilen (übernommen)

| Nr. | Klasse | Rest / Fundstelle |
|---|---|---|
| 2,3 (15.9) | Q1c | (0,0,1) fehlende Sättigung bei q=1; (0,1,0) konstante Einzelvariante leer, 43/44 I=0-Modelle mit Suchgrenze, 23 I>0-Marken separat offen; theta §§5.2–5.4, LB §1.2 B |
| 25,27 | Q1c | (0,0,1),(0,1,0), h=c=5, binärer Quadrikstift, Fehlersättigung nicht vollständig, kein komplettes Register; theta §§5.3,6; LB §1.2 B |
| 5,6,33,35 | D1u1 | im linearen Ein-Kanal-Teil entfernt (theta §3 nach LB §1.2 A) |
| 8 (15.9) | Qp (2,1,1) | dim K₀=1 aus `chatgpt-m15-qp-rest.md` gegengelesen; dim K₀=2 und Obergrenze zwei aus `chatgpt-m15-k0-zwei.md`; kein weiterer Rest unter diesen Eingängen |
| 41,42 | Qp (2,0,2),(2,1,1) | dim K₀=1, 30 Formen (B*=28:6 c4,24 c3), ε=4 bzw.2: Σ nicht injektiv auf E_Y, Qp-Endtest ε=0 reicht nicht. Fable `fable-m15-q-merkmal.md` §2.3, `ref/models.txt`, LB §4.3 |
| 44 | Qp (2,2,0) | ε=0, dim K₀=1: entfernt, gegengelesen; K₀=1 als Eingang aus Fable §2.3 prüfen, LB §1.2 A |
| 47 | Qp (3,1,2) | dim K₀=1: 66→42 Modelle, LB §4 (die 24 σ=1 B27 auf T=(8,5152,32768) entfernt); dim K₀=2 h6 (`k0-zwei` §6); dim K₀=3 h≤7 (LB §5), kein Vollregister |
| 48 | Qp (3,2,1) | dim K₀=1 (ε=0) entfernt durch `chatgpt-m15-u-drei.md`, gegenlese Qp; dim K₀=2 h6, dim K₀=3 h≤7, wie Nr47 |
| 50 | Qp (4,2,2) | dim K₀=1: 222/228 und letzte 6 entfernt (`chatgpt-m15-u-vier.md`, `antigravity-m15-u-vier-rest.md` §§4–6). dim K₀=2 h≤7; dim K₀=3 h≤7; dim K₀=4 h≤8, LB §§1,5, keine Mehrkanalliste |

**Gegenlesungsgrenze:** LB, QM, QD2, ZV, H7, B23 und die späteren R3-Farbberichte sind hier übernommene Forschungsregister. `opus-gegenlesung-m15-qp.md` prüft die dim-K₀=1-Kette im dortigen ε=0-Rahmen. `opus-gegenlesung-rohrelationssatz.md` trägt die neue Preisabschätzung unter den benannten Eingängen und weist insbesondere auf die richtige m′=15-Injektivität der Qm-Übertragung hin. Die Restliste ist eine Zuordnung von Quellen, nicht eine neue Rechnung dieser anderen Zeilen. Unklar gebliebene Teile sind ausdrücklich als solche benannt.

## Teil 2 — Gemeinsamer Kurventest bei sₖ=1

### 2.1 Festes binäres Modell und F₄-Atlas (übernommen/hergeleitet)

Aus H7 §§2.3–2.4 stammt die vollständige Liste der binären Isomorphievertreter. Bezeichne A=F₂³, V=F₂⁷; T ist sechs-dimensional in A*⊗V*, X′=T^⊥⊂A⊗V, dim X′=15. Die sieben binären Abbildungen G_j sind die Labelprojektionen auf A. H(z)⊂V_F^* hat generisch Dimension fünf (F=F₂(z)); N(z)=H(z)^⊥⊂V_F ist zweidimensional. Wir verwenden die in H7 angegebenen 46 T-Tafeln mit konkreten Wechselmatrizen. Die `liftiso.jsonl` ist numerischer Eingang, nicht von neuem als vollständig aus der gesamten Zerlegung hergeleitet. Ihre 46 Wechsel werden im Prüfer unabhängig zurückgerechnet.

**Übernommen:** Bei jeder nichtbinären inneren Farbe hat die H-Zeilenkarte Rang 14 und genau eine Relation; generisch und bei ω hat sie Rang drei (theta §2.1, G3, F; kein neuer Rangnachweis). Einen Rang-drei-Preis an anderen nichtbinären Spezialfarben setzen wir **nicht** voraus. Im Zweig sₖ=1 ist ihr rechter Kern generisch F·(p⊗ν(z)) mit einem festen **binären** Fano-Punkt p (H7 §2.3). Deshalb gelten bei z=ω in F₄, ω²+ω+1=0, die folgenden notwendigen Bedingungen:

1. T∩(A*⊗N(ω)^⊥) ist eine Gerade λ; die sechs ausgewerteten Koordinatenzeilen des Operators T→A*⊗N(ω)* haben Rang 5.
2. Die zugehörige 3×7-Relationsmatrix R_λ hat Rang 3.
3. X′_F₄∩(A⊗N(ω)) hat Dimension 1 und eine reine binäre Fano-Achse p. Äquivalent: die beiden sechsstelligen Kontraktionszeilen T(p) auf N(ω) sind abhängig. Der p muss bei allen Nichtbinärfarben derselbe sein: die generische reine p-Kernbedingung ist eine polynomiale Minorenidentität, und der Kern bleibt dort eindimensional.

**Hergeleitet:** Enumeriere die 1.365 projektiven Linien λ in F₄⁶. Die drei Zeilen von R_λ haben bei Rang drei einen vierdimensionalen Annullator E≤F₄⁷. N(ω) muss ein Zweierraum in E sein; die F₄-Gaußzahl dafür ist 357. `f4.cpp` erzeugt diese 357 per kanonischem Gaußschlüssel, prüft 1–3 und eindeutige λ-Zuordnung jeder akzeptierten N. Keine Beschränkung auf eine frei gewählte Ergänzung der beiden Hüllenzusätze, keine Annahme eines festen Korrekturpaares D.

**Nachgerechnet:** Rohzahl 1.441.536 gültige Paare (T,N(ω)). `aut.py` berechnet den binären Endomorphismenraum der Labelabbildungen, wählt bis zu zehn invertierbare Einheiten pro T und verifiziert jede; auf N wirkt der inverse transponierte Wechsel. `orbit.cpp` deckt die ganze Liste mit den Orbits dieser ausdrücklich erzeugten Untergruppe ab. Die Anzahl ist eine obere Zahl von Isomorphievertretern, keine Behauptung, dass alle voneinander inequivalent sind. Die vollständigen Orbitgrößen und Schlüssel liegen in `ref/orbits.txt`. Eine fehlende zufällige Einheit vergrößert allenfalls die Orbits-Liste, kann keinen Fall entfernen. Die F₄-Rangprüfer werden unabhängig durch direkte GF(4)-Linearcombinationen in `probes.py` kontrolliert.

### 3. Gemeinsamer K₁-Kanal (hergeleitet unter übernommenen Eingängen)

Setze für einen binären linken/rechten Faktor a=(a₀,a₁), b=(ρ₀,ρ₁)∈X′², ℓ(z)=a₀+z a₁, ρ(z)=ρ₀+zρ₁:

```
W_G(z)=ℓ(z)×Gρ(z)    (homogene Schreibweise mit z₀,z₁ möglich),
W_i(z) ∈ V[z]_{≤2} für i=1,2,3   (die drei Außenkomponenten).
```

Die h−5=2 Zusatzrichtungen entsprechen nach MK §2.1–2.2 den zwei Syzygien. Der Rohschnitt Y ist die Familie mit ℓ=κp, κ=1,z,1+z. Es gelten zwei Präsentationen:

* **L:** zwei gemeinsame lineare Zeilen P,Q auf V_H, rational unabhängig, W_i∈⟨P,zP,Q,zQ⟩_F₂; auf Y W_i∈κ⟨P,Q⟩_F₂.
* **Q:** (nur u=3 nach j(U)≤1) eine quadratische Zeile P und eine lineare Zeile Q; W_i∈⟨P,Q,zQ⟩, auf Y W_i∈κ⟨Q⟩. Der Koeffizient von P ist die i-te Koordinate eines gemeinsamen k_t∈K₀, das auf Y null ist. Dies folgt aus der K₁-Präsentation mit z₀k,z₁k (MK §2.1, B23 §1.2). Wir erlauben im Q-Register auch nichtminimal präsentierte Kurven; kein negativer Schluss aus bloßer Nichtminimalität.

**Voraussetzungen des Transfers:** h=7, j(ℒ)=2, n=5 und (für Q) K₀=1 gemäß MK. W(V_H)⊂P₁K₁, sein generischer Kern H. An jeder nichtbinären Farbe ist der Auswertungsrang auf V_H zwei, da H dort Dimension fünf hat; P,Q können an ω also nicht abhängig sein. Konkret stimmen damit die K₁-Bedingungen aus B23 überein, aber **nicht** die dortige feste Achtbreiten-Normalform. Insbesondere gibt es keinen angenommenen binären H-Kern oder frei abspaltbaren Zweiermatrixraum in X′.

**Hergeleitet, endliche Vollständigkeit des Oberatlas:**

- L: Evaluation binärer linearer Zeilen bei ω ist die Bijektion F₂¹⁴→F₄⁷. N(ω) hat 15 Nichtnullvektoren, unabhängige Paare über F₄ geben genau 30 verschiedene binäre Zweierebenen. Die vorhandene GL₂(F₂)-Basisfreiheit erlaubt den aufsteigend normierten Satz P,Q. Bei Vertreter 8 wird nur Q gerechnet (L ist nach H7 §2.4 schon entfernt).
- Q: 15 mögliche lineare Q-Zeilen. Für P ist die F₄-Auswertung eine der 12 von Q unabhängigen Zeilen; jeder der sieben Labelkoeffizienten hat genau zwei quadratische Lifte (Addition von 1+z+z²). P→P+αQ+βzQ, α,β binär, ist eine zulässige Änderung der Ergänzung und lässt W_i und die Y-Bedingung unverändert. Damit 12·128/4=384 normierte P-Lifte je Q. Q ohne erreichbaren nichtnulligen Y-Wert wird entfernt: ε=1, der einzige Ausnahmeblock muss einen W-Kanal tragen (s_Y≥1 nach MK H+).

**Primitiver Relationspreis (übernommen/hergeleitet):** B23 §3.2, Rohrelationslift B: Der gestapelte Relationentensor R(z) liegt nach gemeinsamer Normierung im binären Koeffizientenspann von höchstens 2u festen Richtungen. Bei u=1 ist die primitive Relation höchstens linear und ξ konstant. Diese Aussage hängt nicht an der rechten Breite acht: Die Injektivität der festen Labelprojektionen auf der Relationstafel, T≤A*⊗V*, identifiziert den Koeffizientenraum des Tripels mit der primitiven Liste λ(z)∈F₂[z]⁶. Gemeinsame rationale Skalierung ändert dessen kleinsten binären Träger nicht. Die Zwischenprüfung an ω, zwei F₈- und zwei F₁₆-Werten nutzt lediglich notwendige Rang-/Trägerbedingungen; das endgültige Cofaktorprogramm bildet die Identität symbolisch, dividiert durch den ggT und prüft den Koeffizientenpreis exakt. Für u=1 wird außerdem im ersten Lauf eine nichtnullige Relation vom Grad≤1 durch Koeffizientenvergleich verlangt. Eine gemeinsame konstante N-Richtung wäre unzulässig, da V_H die kleinste binäre Koeffizientenhülle ist. Eine konstante Richtung, die in N an den geprüften Nichtbinärwerten liegt, liegt identisch in N: die relevanten 3×3-Minoren haben Grad≤3, schon die F₄- und eine F₈-Auswertung liefern fünf verschiedene Nullstellen im algebraischen Abschluss. Daher darf dieser Filter nichtpositive konstante N-Richtungen sicher abtragen.

**Volles Produktziel (hergeleitet):** Für jeden der 63 binären linken Typen wird der gesamte binäre Rechtskernel der drei W-Gleichungen gerechnet (30 Variablen). Der Brent-Zielraum Z=τ(A⊗X′) hat Dimension 45; sämtlichen Zielvektoren muss der Spann aller zulässigen Produkte enthalten. Es wird nicht bloß eine Flattening-Rangzahl geprüft. `curve.cpp` benutzt zuerst die gemeinsamen Spezialfarbbedingungen, dann diesen vollen Produktspann. Keine Kappe in dieser Stufe. **Zusatzprüfung gegen eine zu starke Spezialfarbenannahme:** Der Hauptlauf beschränkt beim frühen Sample auch den Relationsrang an F₈/F₁₆ auf drei. Das ist dort nicht aus theta §2.1 automatisch gerechtfertigt. Deshalb erzeugt ein separater vollständiger Delta-Modus genau die Kurven, bei denen mindestens eine dieser Zusatzfarben einen Relationsrang <3 hat, bei unveränderten Rang-14-, p-, Konstanten- und Koeffizienteneingängen. Bei F₄ bleibt die dort ausdrücklich geprüfte Rang-drei-Bedingung. Nach den Spezial-/Koeffizientenfiltern entstehen 0 zusätzliche L-Kurven und **219.936 Q-Kurven**. Alle 219.936 fallen beim vollständigen 45-dimensionalen Produktziel; `Ldelta.txt` und `Qdelta.txt` sind leer. Damit hängt das Restregister nicht von der stärkeren Rang-drei-Annahme an F₈/F₁₆ ab. Die Delta-Ausgaben werden separat verglichen. Die vorherige Spur-Diagonal-Obstruktion aus B23 ist hier nicht als pauschaler Ausschluss übernommen: Sie war ein Test im projizierten Diagonal-/Achtbreitenmodell. Hier nehmen wir stattdessen den direkten vollen-binären Test auf X′, ohne die dortige spezifische Diagonalstruktur vorauszusetzen.

### 4. Rohsignatur und tatsächliche Ausnahmefarben (hergeleitet/nachgerechnet)

**Exakte primitive Relation und ξ.** Für eine feste Kurve bilde die 6×6-Matrix der sechs Kontraktionszeilen T auf P,Q, wähle fünf bei ω unabhängige Zeilen (damit generisch unabhängig), bilde die sechs polynomialen 5×5-Minoren, kontrolliere auch die sechste Zeile und kürze den ggT. R_{i,j}(z)=Σ_t λ_t(z) T_{t,i,j}; setze H_i(z)=Σ_j R_{i,j}(z) G_j. Die drei H_i liegen in H(z). Für Ω, d.h. a vom Rang 2, gilt damit H_iρ parallel zu ℓ. Da ℓ primitiv ist, sind die Quotienten g_i=(H_iρ)_i/ℓ_i bei ℓ_i≠0 Polynome (bei ℓ_i=0 ist der Zähler null). Die Relation liefert

```
ξ = Σ_i (a₁)_i g_i.
```

Das ist die Rückgewinnung aus B (R3 §2.1, B23 §3.2); für Y ist ξ=0. Wo ℓ_i identisch null ist, tritt die Koordinate in der letzten Summe nicht auf. `coarse.cpp` / `blocks.cpp` prüfen die ganzzahligen binären Polynomdivisionen; bei u=1 werden alle nichtkonstanten ξ-Koeffizienten im lokalen Rechtskernel erzwungen null. Es wird nicht angenommen, auf Y mit κ=0 an einer binären Farbe dividieren zu dürfen. Auf Ω liegen alle Koeffizientenzeilen von ξ in einem gemeinsamen U_r; im Q-Zweig auch die drei k-Koordinaten. Letztere sind die eindeutigen P-Koeffizienten der drei W_i. Der Code rechnet k·a₀=k·a₁=0 nach und verlangt bei einem gefundenen Q-Signaturraum wenigstens einen nichtnulligen k-Kanal. Die k-Koordinaten sind allerdings schon lineare Funktionen der rohen E-Koordinaten, die auf Y verschwinden; ich zähle sie **nicht** als drei zusätzliche unabhängige Bedingungen. Kontrolllauf ohne k-Kanal ergibt dieselben Q-Restzeilen.

**Gemeinsamer Rohquotient (hergeleitet; R3 §2.2, B23 §3.1 nachgeprüfter Anschluss):**

```
E(a,b)=(a₀⊗ρ₀, a₀⊗ρ₁+a₁⊗ρ₀, a₁⊗ρ₁),
σ(a,b)=(E(a,b) mod E(Y_max), ξ(a,b), [k(a,b) nur Q]).
```

ker E=Z, und alle Zeilen sind im wirklichen Ausgabekern. Die σ-Zeilen verschwinden auf der tatsächlichen Y-Liste und gehören dadurch alle zu demselben U_r. Also muss die wirkliche Ω-Liste einen gemeinsamen Signaturraum dim≤u tragen, gleichgültig wie groß Y_max ist, sofern Y_act⊂Y_max. Der Prüfer berechnet sämtliche lokal erreichbaren Signaturen per binärem Kern, fasst nur für den Zielspanntest Nullsignaturvektoren zusammen und speichert die Differenzen gleicher Signaturen. Der Zielspanntest im augmentierten Produktraum verlangt alle 45 Zielrichtungen mit ξ=k=0. E der Zielrichtungen ist bereits null. Erst wird dieser Test mit **allen** möglichen Y-Produkten gelockert (Datei `*coarse-rest.txt`). Dies ist notwendig, aber keineswegs hinreichend.

Für jeden Signaturraum S werden alle Gruppen an den Nichtnullsignaturen von S und die gesamte Nullsignaturhülle zugelassen. Wenn ihre Summe das reduzierte Ziel nicht enthält, fällt S. Jede tatsächliche S wird von erreichbaren Signaturen erzeugt; eine nichtnullige ξ-Signatur muss vorhanden sein. Erzeuge erst eine solche Richtung, dann gegebenenfalls alle Erweiterungen durch eine oder zwei erreichbare unabhängige Richtungen. Aus der Summe der höchstens 2^u−1 größten Gruppendimensionen folgt zusätzlich ein billiger notwendiger Preis. Kappen (nicht als Ausschluss benutzt): mehr als 12 lokale Signaturgeneratoren, für u=2 mehr als 64, für u=3 mehr als 24 globale Signaturen (letzteres nur für die nachfolgenden Raumtests); 1000 bzw. 400 erzeugte Raumtests für u=2,3 (u=1 Grenze 20.000). Resultat 1 = ein exakter notwendiger S-Zeuge gefunden; 2 = gekappt; 3 = nur der gröbere Dimensions-/Maximallift-Test passiert, große S-Aufzählung ausgelassen. In keinem negativen Urteil tritt eine dieser Kappen als Grund auf.

### 4.1 Blocktest auf B*=25 in der ursprünglichen Breite 15

**Hergeleitet aus übernommenen Eingängen:** Für jeden p ist L_p=ker T(p)≤F₂⁷ die maximale reine Rechtsfaser p⊗L_p. P*=Σ_p p⊗(p⊗L_p), dim P*=25. Die tatsächlichen B=25 unabhängigen reinen Blockrichtungen spannen **den ganzen** P*, unabhängig von deren Farben. Der volle reine Produktoberraum Y₀ entsteht aus allen reinen Y-Rechtspaaren; dim Y₀=4B*=100, dim E(Y₀)=3B*=75. In allen elf festen Tafeln exakt kontrolliert. Für die Graphpaarfarben verwenden wir die inneren Produkte der verschiedenen κ, also die unabhängigen quadratischen Koeffizienten 2,3,6 in der üblichen Bitkodierung.

Im L-Zweig sind die beiden unabhängigen Syzygien modulo Q_R wie in B23 §2.1 auf sämtlichen drei Quotientenrichtungen abgestützt (ein Zweierraum erlaubt dort nur eine lineare Syzygie); im Q-Zweig muss wenigstens eine Y-Richtung benutzt werden. Da Q_R∈U und dim(ℒ/U)=ε=4−u, ergeben die normierten w-Werte der ε Ausnahmeblöcke ε unabhängige binäre Vektoren; dies ist genau der übernommene R3h-Blockanschluss in H7 §1.1. Die Präsentation L mit K₀=0 verwendet beide lineare Kanäle; die Präsentation Q mit K₀=1 erfasst auch eventuelle nichtminimal präsentierte Ergänzungen, so dass keine K₀=1-Faktorliste wegen einer alternativen L-Basis verloren geht.

Ein Einzelblock trägt eine Farbe; ein echter Dreier trägt alle drei. Seine drei Produkte summieren zu einem reinen Zielvektor in Y₀. Der w-Wert pro Ausnahme ist nach Division durch κ gleich, die drei Produkte unterscheiden sich in den reinen Richtungen am selben Punkt. Pro p werden im Code alle drei Rechtskerne der W-Gleichung auf den normierten w-Wert abgebildet; der Kern ist die reine Produktfaser. Wir wählen ε unabhängige `(p,w)` und für jeden genau eine der erreichbaren vier Markierungen (drei Einzelfarben bzw. der ganze Dreier; für diesen genügen modulo Y₀ die ersten zwei Vertreter, die Summe wird direkt geprüft). Daraus entsteht Y_max=Y₀+⟨gewählte Ausnahmeprodukte⟩. Die mögliche tatsächliche Y liegt darin. Dies ist der übertragbare Teil von B23 §2.2, ohne dessen projizierte Zweiverlustannahme. Hat bereits der volle augmentierte Ω-Produktraum plus dieses Y_max nicht den ganzen Zielraum, fällt die Wahl. Andernfalls läuft der gemeinsame σ-Test aus §4. `blocks.cpp` geht vollständig über diese Wahlmenge, bis entweder ein positiver notwendiger Oberraum oder eine explizite Kappe erreicht ist. Danach ist die Kurve nur retained, nicht alle ihre Markierungen positiv. Pro Kurve werden höchstens 5.000 tatsächliche Blockmarkierungen getestet (bei Erreichen wird sie als 2 weitergegeben). Kein numerischer Toleranztest.

**Warum dies stärker als ein Separattest ist:** Bei demselben W-Farbschnitt müssen ξ, k, beide Roh-Fehler und der Zielraum zusammen liegen. Ein positives Y-Wort mit einer anderen Ω-Signatur hilft nicht. Der freie Ω-Kontraktionsraum darf nicht durch unabhängige Punktmasken ersetzt werden.

### 4.2 Was vom freien Farbquotienten und EK′ tatsächlich übertragbar ist (hergeleitet, noch kein Volltest)

B23 §4–6 brauchte vier zusätzliche Voraussetzungen; sie sind hier einzeln zu unterscheiden:

1. **Reine Sättigung:** B*=B gilt hier genau, ohne Projektionsverlust. Die einzige globale Fano-Quadratrelation stammt aus dem gemeinsamen I=⋂L_p: für i∈I werden die sieben p⊗p⊗i summiert. Das folgt direkt aus der einzigen Relation der sieben Fano-Quadrate; es gilt auch bei dim I>1. Entsprechend wird in einer lokalen Darstellung an allen Punkten dieselbe I-Koordinate je Graphpaarfarbe addiert. Anders als bei B23 ist kein fester Achtbreitenkern mit zwei freien Labels vorausgesetzt. Für die gewöhnlichen lokalen Quotienten ist **L_p/I** der invariante Kernkoordinatenraum, und eine frei gewählte Sektion kann pro T benutzt werden.
2. **Lokale Farbbudgets:** An einem Punkt mit t_p Dreiern sei S_{p,c} das Bild des tatsächlichen Graphpaarfarbraums in L_p/I und d_p=dim(L_p/I). Weil der volle P*-Spann erreicht ist, erzeugt die tatsächliche reine Faser L′_p das ganze L_p/I. Die t_p Dreier können höchstens t_p unabhängige Richtungen liefern. Daher

```
Σ_c dim S_{p,c} ≤ dim L_p − t_p,
dim Σ_c S_{p,c} ≥ max(0,d_p−t_p).
```

Dies ist genau EK1/EK2 auf dem richtigen Quotienten; hier gibt es kein zusätzliches s_p-Budget durch einen projizierten Verlust. An sauberen Punkten t_p=0 gilt volle Quotientensättigung auch dann, wenn L′_p nicht die ganze L_p ist. Damit ist der geometrische Anschluss der freien Farbkanäle einfacher als im B23-Rand.

3. **Ausnahmesignatur:** Die W-Rangbedingung und die wirkliche Wahl einzelner oder dreier Farben gehören zusammen. Erst nach Festhalten des vollständigen konkreten W-Blockschnitts lässt sich die unabhängige Ausnahmehülle modulo E(Y₀) verwenden. Der entsprechende Test muss am selben Markierungsregister durchgeführt werden, nicht am bloßen Kurvenraum.
4. **Entscheidende noch offene Bedingung:** Im B23-Endtest war der gemeinsame gröbere Signaturraum stets genau u-dimensional, weshalb die Projektion des tatsächlichen Rohraums auf diesen Raum **injektiv modulo dem tatsächlichen Y-Rohraum** war. Der aktuelle Oberraumtest lässt ausdrücklich auch dim S<u und gekappte S-Wahlen zu. Für viele Kurven liegt noch nicht einmal die vollständige Liste positiver W-,S-Marken vor (Abbruch bei erster notwendiger positiver Wahl oder Kappe). Aus dieser Rechnung lässt sich daher **kein** EK′-Ausschluss für das aktuelle Register ableiten. Zuerst muss die Sättigung oder eine Erweiterung von EK′ um den noch möglichen Signaturkern erreicht werden. Erst dann darf `x_{p,c} mod S_{p,c}=Λ_{p,c}(σ,j_p)` mit der **einen** gemeinsamen linearen Liftabbildung (nur Ausnahmekoordinaten am eigenen Punkt) am selben Ω-Register geprüft werden. Der freie I-Kanal braucht dieselben Verschiebungsparameter an allen sieben Punkten. Das wäre ein nächster Rangmaskentest, nicht ein neuer Ansatz mit voneinander getrennten Farbtests.

### 5. Numerisches Ergebnis und genaues Restregister (nachgerechnet)

Alle Nummern beginnen bei null, genau wie `liftiso.jsonl`. Die F₄-Spalte enthält die 1.599 Bahnen **vor** der Kurven- und Rohsignaturprüfung. Die Spalten L1/L2/L3/Q3 zählen die verbliebenen Kurven–u-Zeilen nach den wirklichen Ausnahmemarken (Resultat 1,2,3 zusammen, stets Einschluss bei Kappe). Eine Null ist ein Ausschluss unter den angegebenen Eingängen, soweit der betreffende Typ zum Auftrag gehört; der L-Zweig an Vertreter 8 ist alt, nicht neu gerechnet.

| T-Vertreter | F₄-Bahnen | L1 Nr14 | L2 Nr20 | L3 Nr23 | Q3 Nr23 |
|---:|---:|---:|---:|---:|---:|
| 0 | 280 |114|81|138|624|
| 1 | 124 |99|81|36|540|
| 2 | 296 |204|159|42|336|
| 3 | 104 |66|0|54|48|
| 4 | 120 |0|0|12|0|
| 5 | 101 |36|0|0|0|
| 6 | 101 |66|0|18|48|
| 7 | 62 |84|0|18|192|
| 8 | 57 |alt 0|alt 0|alt 0|0|
| 9 | 149 |114|162|450|480|
| 10 | 205 |96|120|228|120|
| **Summe** | **1599** | **879** | **603** | **996** | **2388** |

Die Gesamtstufen (Hauptlauf; zusätzlich der leere Delta-Rest gemäß §3): L 46.260 angesetzte Kurven, davon 28.080 nach den Spezial-/Koeffizientenfiltern, 1.875 nach dem vollen Universaltest, daraus u-markiert 4.497 nach dem groben gemeinsamen Signaturtest und 2.478 nach der Blockprüfung (4.933.151 Markierungsprüfungen, davon 1.180.826 nach dem billigen Zieltest). Q 6.405.120 nach Y-Erreichbarkeit, 2.724.786 nach den Spezial-/Koeffizientenfiltern, 14.250 nach Universaltest, 7.686 nach grobem gemeinsamem Signaturtest, 2.388 nach der Blockprüfung (56.742 Marken, 6.378 volle Rohprüfungen). Ein Lauf ohne k-Koordinaten im Q-Fall reproduziert die letzte Q-Liste byteweise; der K₀-Kanal ist Rangkodierung, kein hier wirksamer unabhängiger Preis.

**Ganze Einpunkt-Tafel:** Vertreter 8 hat 6.912 F₄-Ebenen, 57 Bahnen und nach dem Universaltest 1.134 Q-Kurven. 378 gelangen durch den groben gemeinsamen Signaturtest, alle fallen beim tatsächlichen einzigen Einzel-/Dreier-Block (4.536 Marken, 756 volle Rohprüfungen). Kein CAP und keine Überspringung einer Q-Kurve auf dieser Tafel. H7 §3.2 identifiziert diese Tafel gerade mit dem echten Einpunkt-Singularfall. Mit dessen altem linearem Ausschluss ist damit der bisherige (1,2)-Einpunktrest entfernt. Es ist **nicht** der Ausschluss von π′-ähnlichen anderen Profilen oder von Nr.23 insgesamt.

**Kleinste konkrete Restliste durch weitere nachgewiesene Symmetrien:** `compress.py` wendet auf die beibehaltenen Kurven nur explizite invertierbare binäre Labelwechsel an, die T (dual) und den jeweiligen N(ω)-Raum erhalten. Jeder Endomorphismenraum wird über lineare Gleichungen gebildet, jede verwendete Einheit überprüft. Dazu kommt der innere Farbwechsel z↦1/(1+z) von Ordnung drei, der ω fixiert und bei homogenen Linear-/Quadrikzeilen exakt die entsprechenden Koeffizienten wechselt. Er ist ein zulässiger gemeinsamer innerer Basiswechsel (GL₂(F₂) erhält das zweidimensionale alternierende Brent-Ziel). L wird über GL₂ der beiden linearen Koeffizientenzeilen, Q modulo ⟨Q,zQ⟩ normiert. Die Orbits werden nur innerhalb der beibehaltenen Liste verfolgt, so dass selbst ungenutzte Isomorphismen keine fälschliche Löschung erzeugen. Jede Gruppe liefert die expliziten verwendeten Generatoren und einen Elternpfad zu jedem Mitglied. Das ist eine obere Zahl von Repräsentanten, nicht der Nachweis paarweiser Nichtisomorphie. Der Tabelle entspricht die maschinenlesbare vollständige Datei `ref/compressed.jsonl`.

| Typ / Zeile | verbleibende Kurven–u-Zeilen | davon positive notwendige S / CAP bzw. nur grob | Bahnen | nur CAP/grob in der ganzen Bahn |
|---|---:|---:|---:|---:|
| L Nr.14 |879|250 /629|279|198|
| L Nr.20 |603|321 /282|195|94|
| L Nr.23 |996|0 /996|332|332|
| Q Nr.23 |2388|28 /2360|474|468|
| **Gesamt** |4866|599 /4267|1280|1092|

**Restformat:** In `Lblocks-rest.txt`,`Qblocks-rest.txt` ist jede Zeile `r P Q u code marks raw [choiceIndex tagIndex ...]`. P,Q in 3-Bit-Polynomkoeffizienten je Label (niedrige Bits zuerst). `code` 1/2/3 wie §4. Die beiden Zähler sind die bis zur Entscheidung durchlaufenen Blockmarken bzw. Rohprüfungen. Nachfolgende Paare bezeichnen die Auswahl in `choices` der konkreten Kurve, nullbasiert. Fehlen sie bei code2, wurde bereits die Blockzahlgrenze erreicht. Das sind notwendige Kurvenmodelle, kein tatsächliches 74er-Faktormodell. Die noch unvollständige S-/Blockliste wird nicht als vollständiger Endatlas ausgegeben. `compressed.jsonl` enthält alle diese Zeilen in überprüfbaren Symmetriegruppen, einschließlich der lediglich gekappten Fälle. `ref/compress.log` gibt je `(mode,r,u)` die genaue Zeilenzahl, Bahnen und nur-gekappten/groben Bahnen an. Das ist eine Zwischenstufe; die kleinste Restdatei nach erneuter Fortsetzung folgt unten.

### 5.1 Fortsetzung auf den 1.092 zunächst rein gekappten Bahnen (nachgerechnet)

Statt sämtliche 4.267 gekappten Kurvenzeilen erneut zu rechnen, nimmt `continue.cpp` genau einen kanonischen Vertreter jeder der 1.092 Bahnen ohne bereits gefundenen notwendigen S-Zeugen. Der gleiche Block-/Rohquotiententest läuft mit größeren Grenzen (15.000 Blockmarken pro Kurve, globale Signaturen bei u=2/3 bis 256/128; 5.000/8.000 Signaturräume bei u=2/3, u=1 weiterhin 20.000). Statistisch erzeugte Isomorphismen werden nicht als Ausschluss benutzt: jeder weggefallene Bahnenvertreter hat einen vollständigen negativen Lauf und seine anderen Mitglieder sind über die dokumentierten invertierbaren Wechsel äquivalent. Die zuvor 188 Bahnen mit mindestens einem positiven notwendigen Zeugen bleiben unangetastet. 785 der 1.092 zunächst gekappten Bahnen fallen jetzt wirklich, 120 haben einen notwendigen Zeugen, 187 verbleiben nur mit Kappe. Keine code3-Zeile bleibt im Endregister.

| T | L1 Nr14 | L2 Nr20 | L3 Nr23 | Q3 Nr23 | davon nur CAP (alle L3) |
|---:|---:|---:|---:|---:|---:|
| 0 |19|27|12|16|12|
| 1 |21|21|12|63|9|
| 2 |57|53|14|28|14|
| 3 |0|0|2|0|2|
| 4 |0|0|0|0|0|
| 5 |0|0|0|0|0|
| 6 |0|0|2|0|2|
| 7 |0|0|0|0|0|
| 8 |alt 0|alt 0|alt 0|0|0|
| 9 |0|0|104|0|104|
| 10 |0|0|44|0|44|
| **Summe** | **97** | **101** | **190** | **107** | **187** |

**Endregister:** `ref/final-compressed.jsonl` (495 Kurven-Oberbahnen, mit 1.734 ursprünglichen Kurven–u-Zeilen: 309 L1,321 L2,570 L3,534 Q3), `ref/continue.txt` (jede der 1.092 fortgesetzten Bahnen und ihr Ergebnis) und `ref/continuation.log`. Die jetzt echten 308 Oberraum-Positiven sind 97 L1,101 L2,3 L3 und 107 Q3. Die letzten 187 gekappten Bahnen sind ausschließlich bei u=3 im L-Kanal; sie bleiben ausdrücklich offen. Alle Q-Bahnen wurden in dieser Fortsetzung tatsächlich entschieden, aber 107 sind positiv **nur** für die notwendige Bedingung, nicht für das gesamte Faktormodell. Das Ziel ist damit noch nicht vollständig erreicht, aber der eigentliche Kurvenatlas ist stark konzentriert.

**Hergeleitet aus den festen Tafeln:** Für beide kleinen u und die Q-Kurven von Nr.23 bleiben nur T0,T1,T2. Diese drei haben eine bemerkenswert gemeinsame Struktur: Die Zeile `65793` ist in allen dreien die Spurrelation auf den ersten drei Labels, während ihre jeweils anderen fünf T-Zeilen auf den letzten vier Labels liegen. Also zerfällt X′ binär direkt in den acht-dimensionalen Spurkern und einen sieben-dimensionalen Zusatzraum. Dieser gemeinsame feste Zerfall folgt schon aus den T-Zahlen und benutzt **keine** Aussage über die Lage der beweglichen H(z)-Generatoren. Er legt einen nächsten gemeinsamen Spur-/Farbquotiententest auf diesen drei Modellen nahe, anstelle getrennter Angriffe auf 97, 101 und 107 Kurven. Das ist eine strukturelle Vereinfachung des Restes, keine neue Konstanzannahme an H.

**Genaue Hängestelle:** Die Kopplung der wirklichen drei Graphpaarfarben auf P*=B=25 an den *gleichen* binären Ω-Faktorspann reicht in der aktuellen Relaxation noch nicht. Insbesondere fehlen eine vollständige S-Liste mit oder ohne Sättigung und die zugehörigen lokalen Graph-/Dreierfarbflächen. Es ist nicht sinnvoll, eine neue freie H-Aufzählung zu beginnen: T, P,Q, primitive λ, W_G, ξ und der ganze erlaubte rechte Kern stehen jetzt fest. Nächster Schritt ist der gemeinsame Quotientensatz aus §4.2, zuerst auf den 308 Bahnen mit mindestens einem expliziten positiven notwendigen S-Zeugen. Für die übrigen 187 L3-Bahnen kann die S-Aufzählung unabhängig von der schwierigeren Farbsättigung vervollständigt werden. Für Nr.23 ist besonders günstig, dass es nur einen Ausnahmeblock gibt, alle Q-Modelle ohne Kappung den Signaturtest bestanden oder nicht bestanden haben und der echte Einpunktfall bereits weg ist. Dieser Vorschlag ist **vermutet**, kein zusätzlicher Ausschluss.

### 6. Wiederholung, Gegenproben und Aufwand

Programmdateien (eigene Rechnung): `f4.cpp`, `aut.py`, `orbit.cpp`, `curve.cpp`, `coarse.cpp`, `blocks.cpp`, `compress.py`, `continue.cpp`, `finalize.py`, `probes.py`, dazu kleine exakte Bit-Elimination `lin.py`. `run.sh` ist POSIX-Shell, verwendet C++17 und Python 3; maximal zwei gleichzeitige rechenintensive Prozesse. Kein GitHub-Zugriff aus dem Runner, keine Kopien fremder Berichte, nur numerisches `liftiso.jsonl` (bytegleich zum gepinnten Eingang) und die extrahierten elf T-Tafeln; alle Dokumente über Git-Blob-Prüfsummen in `SOURCES.gitblob`. Die 1.441.536 F₄-Zeilen werden im Lauf erzeugt und vollständig per SHA-256 verglichen, nicht in das ZIP kopiert. Alle übrigen kleineren Referenzausgaben und die vollständigen Restregister sind beigelegt.

**Nachgerechnet, unabhängige Gegenproben:**

- Alle 46 expliziten binären T-Isomorphiewechsel (Außen- und Labelbasis) unabhängig wiederhergestellt; absichtlich eine Zeile eines invertierbaren Labelwechsels auf null gesetzt, der Invertibilitätstest schlägt an.
- 220 deterministisch gezogene F₄-Zeilen durch wirkliche Linearkombinationsmengen über F₄ statt des C++-Rangverfahrens nachgerechnet: Relation, Kontraktionsrang und eindeutige reine Achse; die 1.320 bewusst falschen Achsen jeder dieser Zeilen werden erkannt.
- Unabhängig im 63-dimensionalen Außen-/Labelraum alle elf reinen τ-Spannen mit Rang 25 rekonstruiert. Entfernen eines tatsächlich beitragenden Punktes senkt in jedem Fall den Rang. Kein vorweggenommenes leeres Register.

**Vollständiger Referenzlauf (nachgerechnet):** `PYTHONSAFEPATH=1 sh run.sh` am Stück, Rückgabecode 0, Wandzeit `12m38.122s`, alle Referenzvergleiche und Gegenproben OK. Protokoll `final-replay.log` im ZIP. Keine Kappe ist als negatives Ergebnis gezählt.
