Außerhalb der Stufen, ungeprüft, kein Status.

# A₁₀ – vollständige Chart-Landkarte, Ausschlussregister und offene Überdeckung

**Übergabe an Claude/Fable, 14.12.2026.** Ziel ist eine fortschreibbare Landkarte der mathematischen Beweiszweige, nicht die Behauptung, alle Zweige seien entschieden. Grundlage: Fables ursprünglicher Überdeckungsplan (a)–(i), seine späteren Gegenlesungen und die neueren Sondergeraden-Berichte. Die Chartfamilien überlappen in Fables Liste; unten steht zusätzlich ein disjunkter Entscheidungsbaum, damit kein Fall durch die Kombination von Ausnahmebedingungen verloren geht.

**Repo-Lesestand:** [`050952bb77309a7cadc6deeebc3a33e8a6fc241b`](https://github.com/Justus42/matmul-rank-n2m/tree/050952bb77309a7cadc6deeebc3a33e8a6fc241b), `main`, Merge PR #1108. Zusätzlich gelesen: die im selben Chat erzeugte Datei `chatgpt-a10-sonderchart-uebergabe.md` (im Folgenden **NEU**; noch nicht als Datei im gelesenen `main` nachgewiesen). Die vorliegende Landkarte und NEU sind getrennte Dokumente; NEU soll zusammen mit dieser Landkarte abgelegt werden. Keine Repo-Änderung, kein neuer Lean-Lauf, keine neue Enumeration. Eine vollständige Durchsicht aller historischen Versuchsdateien und aller anderen Branches wurde nicht vorgenommen. Der Stand ist aus den maßgeblichen Originalberichten, Gegenlesenotizen und den A₁₀-Einträgen des LOG rekonstruiert.

## 0. Kurzbilanz

- **A₁₀ ist in keiner Charakteristik insgesamt ausgeschlossen.** Der gesuchte Rang R(⟨3,2,10⟩)=50 ist offen (49 ≤ R ≤ 50).
- Bei 2≠0 ist die Reduktion auf (u_Ω,dim D)=(8,1) oder (9,0) gegengelesen. Keiner der beiden gesamten Haushalte ist geschlossen.
- Reguläre Dreipunktträger ohne Rohgerade durch P_* sind in beiden Haushalten ausgeschlossen (einschließlich K₀≠0); der zentrale Z7-Kern ist unabhängig gegengelesen und nachgerechnet.
- Bei genau einer einfachen Sondergerade liegt ein Prosaausschluss E vor, ausdrücklich für (9,0), K₀=0. Bei genau zwei einfachen Sondergeraden liegt der neue Ausschluss NEU vor, mit vollständigem endlichem Test, aber noch ohne unabhängige Gegenlesung. NEU formuliert zudem eine konditionale Verallgemeinerung auf beliebig viele einfache Sondergeraden.
- Die Übertragung E/NEU auf (8,1) ist keine neue große Enumeration: Das Dreipunkt-Lemma erzwingt bereits die Geradenlage, Z7 liefert auch dort einen zweidimensionalen gemeinsamen Relationsraum. Die konkrete Brücke steht in §5; sie ist als neue, ungeprüfte Zusammenführung und nicht als bereits gegengelesener Ausschluss gekennzeichnet.
- Wirklich offene Hauptfamilien bei 2≠0: größere Träger (auch reine), mehrfache Sondergeraden, K₀≠0 mit Sondergeraden, singuläre Y-Punkte einschließlich P_*, unreine Träger, Nichtinzidenz bei D≠0. Nichtprimitive κ sind ein Querschnittstyp, kein zusätzlicher disjunkter Fall.
- Bei 2=0: L=17 (reine Frobeniusrelation plus gemischte Relation) und L=18 (zwei gemischte Relationen) bleiben beide offen. Der zweite Zweig ist ein guter Kandidat für einen Transfer der ungeraden Dreipunktargumente; ein vollständiger solcher Transfer ist im gelesenen Bestand nicht belegt.

### Leseschlüssel (keine Projektstatuswörter)

| Kürzel | Bedeutung |
|---|---|
| XG | Ausschluss in der Erkundung mit dokumentierter unabhängiger Gegenlesung des entscheidenden Kerns; Rahmen-Eingänge können übernommen sein. |
| XP | Dokumentierter Ausschluss in Prosa bzw. Prosa plus Programm; keine vollständige unabhängige Gegenlesung des neuen Ausschlusses nachgewiesen. |
| XN | Ausschluss im neuen Chat-Bericht NEU, am Lesestand nicht im Repo nachgewiesen; noch gegenzulesen und unabhängig nachzubauen. |
| T | Transfer oder bedingter Teilausschluss; Voraussetzungen/Übertragung ausdrücklich nachzuweisen. Kein abgehakter Chart. |
| O | Offen; kein vollständiger Ausschluss gefunden. |
| — | Die Kombination ist unter den betreffenden Eingängen unmöglich bzw. logisch nicht einschlägig; Begründung angegeben. |

Keines dieser Kürzel bedeutet Projektstatus `geprüft`. XG bezeichnet nur die Gegenlese-Reichweite der Erkundungsarbeit, nicht einen neuen Lean-Satz. Insbesondere sind XN und T nicht zu einer öffentlichen Ranguntergrenze hochzustufen.

## 1. Gemeinsame Normalform und Wurzel der Fallunterscheidung

A₁₀ ist genau das Profil (v,g,d,e,h*,n,s)=(3,0,0,0,2,3,0) einer hypothetischen minimalen Zerlegung mit r=49; x=5r−24m=5. Hier steht n=dim H=3 im Profil, nicht für die Anzahl der Y-Punkte. B₁₀=(3,0,1,0,0,4,1) ist ein anderes Profil und bleibt bei 2=0 offen; bei 2≠0 ist B₁₀ nach den älteren Prosaausschlüssen nicht mehr auf der Restliste. C₁₀ ist laut RP charakteristikfrei ausgeschlossen. Diese Landkarte bezieht sich ausschließlich auf A₁₀.

In der gemeinsamen SC/FE-Normalform (RP, AF, U):

$$|\Omega|=11,\quad |Y|=38,\quad \dim H=3,\quad \dim J=10,\quad \dim HP_1=9,\quad \dim S=19,\quad \dim C=30.$$

$$J=HP_1\oplus G_0,\qquad \dim G_0=1.$$

Setze L=dim HP₂ (dieses L ist **keine Rohgerade**). In der geometrischen Unterteilung bezeichnet L_ω die Rohgerade der Ω-Stelle ω. Der 19-dimensionale Blockraum sei 𝒱=⊕_P X_P, d_P=dim X_P. Bezeichne n_Y die Zahl seiner verschiedenen Y-Punkte, S_ω den Träger von z_ω in diesen Blöcken und r_ω=|S_ω|. Der ursprüngliche Defekt d=0 im Profil ist **nicht** der Operatordefekt dim D, der 0 oder 1 sein kann.

### 1.1 Präsentationen und Defekthaushalte

| ID | Charakteristik | L | Quadratische Präsentation | (u_Ω,dim D) | Lage |
|---|---|---:|---|---|---|---|
| U9 | ≠2 | 18 | Zwei gemischte Relationen | (9,0) | O als Ganzes, Teilcharts §3 |
| U8 | ≠2 | 18 | Zwei gemischte Relationen | (8,1) | O als Ganzes, Teilcharts §3 |
| C18-9 | 2 | 18 | Zwei gemischte Relationen | (9,0) | O; Transferkandidat §6 |
| C18-8 | 2 | 18 | Zwei gemischte Relationen | (8,1) | O; Transferkandidat §6 |
| C17-9 | 2 | 17 | Eine reine Frobeniusrelation + eine gemischte | (9,0) | O; §6 |
| C17-8 | 2 | 17 | Eine reine Frobeniusrelation + eine gemischte | (8,1) | O; §6 |

Begründung: RP §2 und AF §§0–1 liefern L=18 bei 2≠0 und L∈{17,18} bei 2=0. U (9),(13)–(15) mit F Gegenlesung liefert bei 2≠0:

$$u_\Omega=9-\dim D,\qquad \sum_\beta\delta_\beta=20-u_\Omega,\qquad m_\beta\ge 3\delta_\beta.$$

Der Spektralschlupf ist 3u_Ω−22, also bei u=8 genau 2 und bei u=9 genau 5. Für 2=0 ist dies in FA §3 und GO §§1,3 charakteristikfrei unter den Präsentations-/Richtungsabschluss-Eingängen hergeleitet; C2 §1 übernimmt diese als Prosa-Eingänge. Daher die zwei char-2-Haushalte oben als konditionale vollständige Wurzel. Die Gegenlesung der ungeraden Herleitung F ersetzt nicht die separate Absicherung der charakteristikfreien Übertragung. Falls diese nicht trägt, muss die char-2-Wurzel neu geöffnet werden. Der Θ-Quotientenbasis-Ranghebel GO §1 liefert jedenfalls u≥8 unter seinen Eingängen.

### 1.2 Geometrie im gemischten L=18-Zweig

AF §4.1–4.2 (für 2≠0 formuliert): ℓ₁=X₁, ℓ₂=X₂, P_*=(1:0:0), κ=X₂F₁−X₁F₂≠0, κ(P_*)=0. Setze K₀=ker(h↦κ·h als Polynom). Auf L_ω gilt für die zugehörige Ergänzungslinearform G_ω die binäre Identität F_i·h_ω=ℓ_iG_ω. Deshalb ist L_ω Faktor von κ·h_ω, sofern dieses Polynom nicht identisch null ist. Am Basispunkt kommt die binäre Teilbarkeit als eigene Bedingung hinzu.

| Y-Punkt | lokale Raumdimension (Obergrenze für d_P) |
|---|---|
| regulär: P≠P_* und κ(P)≠0 | 2 |
| singulär: P≠P_* und κ(P)=0 | 3 |
| Basispunkt P=P_* | 4−rk(F₁(P_*),F₂(P_*)) ≤4 |

Ein regulärer Zweierblock ist voll. „Rein“ bedeutet, dass der Blockanteil einer Stelle ein Vielfaches der kanonischen Richtung ζ(P,h_ω) ist (und außerhalb der Rohgeraden null). Drei Trägerpunkte erzwingen Reinheit und starre Wurzelpaare nach P §1 und FP §1. Für r_ω≥4 gilt das nicht automatisch (siehe §4a,h).

### 1.3 Nichtinzidenz und Relationsraum

U (19),(20): A_{n_ω}z_ω∈D. Bei D=0 liegt jeder Träger auf seiner Rohgeraden. Bei D=Fk:

$$(n_\omega\cdot P)z_{\omega,P}=s_\omega k_P.$$

s_ω=0 ist die Geradenlage, s_ω≠0 eine mögliche Nichtinzidenz. Für einen Dreipunktträger gilt bereits ohne D=0 die Geradenlage und folglich s_ω=0 (FP §1). Daher ist ein Dreipunktchart mit Nichtinzidenz leer; nicht aus dieser Tatsache folgt aber die Leere der größeren Träger.

Z7 (K §1.7, FP §7.2, Opus-Gegenlesung): Für auf ihren Rohgeraden getragene Stellen existiert ein gemeinsamer mindestens zweidimensionaler Relationsraum. Bei reinen Stellen wird der blockweise Test zu

$$\sum_{\omega:P\in S_\omega}\mu_\omega c_{P,\omega}\zeta(P,h_\omega)=0,$$

mit c≠0, getrennt nach gemeinsamen Eigengruppen. Das ist der tragende globale Eingang für Z und NEU; lokale Relationen mit unabhängig gewählten μ reichen nicht.

## 2. Disjunkte Chart-Überdeckung (Arbeitsbaum)

Um Fables überlappende Familien nicht zu verwechseln, wird pro Wurzel aus §1.1 in folgender Reihenfolge verzweigt. Ein Zweig wird an der **ersten zutreffenden Ausnahme** eingeordnet; weitere Ausnahmen sind als Untermerkmale zu dokumentieren. Dadurch sind etwa singuläre Punkte mit gleichzeitig größerem Träger nicht aus der Übersicht verschwunden.

```text
A10
├── 2 != 0, L=18: U8 und U9
│   ├── F: mindestens ein s_omega != 0 (nur U8; mindestens ein r_omega >=4) → O
│   └── alle Träger auf den Geraden
│       ├── D: P_* ist Y-Punkt → O (weitere Untermerkmale behalten)
│       ├── C: P_* nicht Y, aber ein anderes singuläres Y-P → O
│       └── R: ausschließlich reguläre Y-Punkte
│           ├── A/H: mindestens ein r_omega >=4
│           │   ├── alle Stellen rein → O
│           │   └── mindestens eine unreine Stelle → O
│           └── R3: alle r_omega=3 (Reinheit automatisch)
│               ├── keine Rohgerade durch P_* → XG, beide Haushalte, jedes K0
│               └── mindestens eine Rohgerade durch P_*
│                   ├── K0 !=0 → O (K0=0 erzwungen für n_Y<=12)
│                   └── K0=0
│                       ├── mehrfach belegte Sondergerade → O
│                       └── sämtliche Sondergeraden einfach
│                           ├── genau 1 → XP in U9; T in U8
│                           ├── genau 2 → XN in U9; T in U8
│                           └── >=3 → T (Verallgemeinerung NEU §7), beide Haushalte
└── 2 = 0
    ├── L=18: C18-8 / C18-9, gemischter Zweig → O / Transferkandidat
    └── L=17: C17-8 / C17-9, Frobeniuszweig → O, eigene Geometrie
```

Zusatzachsen bei L=18 (nicht neue disjunkte Äste): K₀-Dimension, Primitivität von κ (gcd der drei Komponenten), Anzahl der verschiedenen Rohgeraden durch P_*, Zahl der darauf liegenden **Stellen**, Rohgruppenmultiplizitäten, n_Y und die Blockpartition, Reinheit bzw. lokale Eigenraumzerlegungen. Diese Achsen müssen in einem Einzelauftrag angegeben werden, auch wenn sie in einem bereits ausgeschlossenen Oberchart beliebig sein dürfen. Bei L=17 ist das geometrische Objekt anders; den obigen L=18-Basispunkt nicht stillschweigend übertragen.

## 3. Ausschlussregister: reguläre Dreipunktfamilie R3 bei 2≠0

Durchgehend gelten die übernommenen A₁₀-/SC/FE-Eingänge, alle Y-Punkte regulär, alle r_ω=3. Die Rohgeraden müssen nicht in allgemeiner Lage liegen. Sei b_* die Zahl **verschiedener** Sondergeraden (durch P_*), und e_* die Gesamtzahl der Ω-Stellen auf ihnen. Bei einfacher Belegung b_*=e_*; sonst nicht. Nach Z1 gilt e_*≤2(4−rk(F₁(P_*),F₂(P_*)))≤8. Das ist kein Verbot von drei oder mehr Sondergeraden. Die Fälle mit b_*≥3 sind daher explizit aufzunehmen.

| Chart-ID | Zusatzannahmen | U9 (9,0) | U8 (8,1) | Tragender Text / genaue Reichweite |
|---|---|---|---|---|
| R3-0-10 | b_*=0, n_Y=10 | XG | XG | P §§1–3; FP §§1–6; 98 Inzidenztypen, keine Steigungsblätter; auch Mehrfachgeraden ausgeschlossen. K₀=0 folgt. |
| R3-0-11/12 | b_*=0, n_Y=11,12 | XG | XG | Z §§1–2, Anhang A; K₀=0 durch G1a; ZG, KG. |
| R3-0-13/14 | b_*=0, n_Y=13,14, K₀=0 | XG | XG | Z §§1–2, Anhang A; ZG. Die früheren offenen Doppelgeradenfälle für n_Y=13 sind nicht mehr offen. |
| R3-0-K | b_*=0, K₀≠0 | XG | XG | Z §4.1–4.3: Quotientenfasern, Q1–Q2, n_Y=15-Randwiderspruch; ZG Kontrollpunkt 6. |
| R3-0-rest | b_*=0, K₀=0, n_Y außerhalb 10–14 | — | — | n_Y≥10 aus Σd_P=19; Z5 liefert n_Y≤14. |
| R3-1 | b_*=e_*=1, K₀=0, beliebige zulässige Partition | XP | T | E §§1–4: binäre Teilbarkeit, Doppelgeradenreduktion, alter Z-Kern und H=9-Randbeweis. E beansprucht ausdrücklich nur U9. NEU bietet außerdem eine alternative gemeinsame Obermengen-Enumeration. |
| R3-2 | b_*=e_*=2, K₀=0, beliebige zulässige Partition | XN | T | S: lokales Modell, kein Ausschluss. T12: T1/T2 und notwendige Inzidenzzählung. NEU §§3–6: globale Leere einschließlich H=9. Transfer §5. |
| R3-3+ | 3≤b_*=e_*≤8, K₀=0 | T | T | NEU §7: konditionale Verallgemeinerung; drei Sondergeraden derselben h-Klasse haben keine markierten Schnittpunkte. Noch keine unabhängige Gegenlesung dieser Verallgemeinerung. |
| R3-mult* | b_*≥1, e_*>b_*, K₀=0 | O | O | FP (e), AF §4.2; D1–D3 und der aktive Doppelpaarungsbeweis aus NEU setzen einfache Sondergeraden voraus. |
| R3-K* | b_*≥1, K₀≠0, n_Y≥13 | O | O | Z §4 nur ohne Sondergerade. Quotientenfaserzählung muss neu geführt werden; alte Klassenregel und Z6 nicht automatisch verfügbar. |
| R3-K*-klein | b_*≥1, K₀≠0, n_Y≤12 | — | — | FP G1a: mindestens sieben volle reguläre Zweierblöcke; nichtnullige Kernrichtung gäbe >6 unabhängige Lifts im binären/symmetrischen Quadratraum von Dimension 6. |

Bei R3-0 ist die Begründung tatsächlich vollständig über die regulären Blockpartitionen, nicht bloß ein Pilot. Die Tabelle verwendet bewusst keine Anzahl angeblich abgeschlossener vollständiger algebraischer Charts: Die Ausschlussbeweise treffen Familien auf einmal. R3-1 und R3-2 erfordern keine zusätzliche Annahme der Primitivität von κ; nur K₀=0 und die regulären **Y**-Punkte sind festgelegt. Eine nichtprimitive κ mit allen Y-Punkten regulär fällt deshalb in die entsprechende Zeile, sofern deren übrige Eingänge erfüllt sind.

### 3.1 Nachweis- und Gegenlesestatus der Ausschlüsse

| Text | Beweisinhalt | Unabhängige Kontrolle am Lesestand |
|---|---|---|
| U (ungerade Reduktion) | S^(1)=J, Paar-Rang, Spektralbudget, Geradenträgertest | F, PR #585: drei Hauptschritte und Filter bestätigt; kein Haushaltsabschluss |
| P (Pilot) | G1–G6, 98 Typen, 0 Steigungsblätter | FP, PR #604: eigener Nachbau ohne Symmetriereduktion; Dreipunkt-Lemma und Filter gelesen |
| K (Dreipunktkern) | Z1–Z7, vier abstrakte Blätter, Doppelgeradenreduktion | KG, PR #615: Z7, Lemma D, Z6 bestätigt; Peeling in nicht festgelegten Klassen korrigiert. Vier Blätter sind keine Brent-Verfahren. |
| Z (vollständiger Z7-Kern) | H=5…8, T1–T5, aktive Obermenge; K₀≠0 ohne Sondergeraden | ZG, PR #626: unabhängiger Code, gleiche Zähler in 21 Vergleichszeilen; K₀-Rand n=15 bestätigt. Übernimmt AF/U-Eingänge und gesonderten Pilot. |
| E (eine Sondergerade) | Prosa mit übernommenen endlichen Kernsätzen, H=9-Rand | LOG 6289: Ausschluss abgelegt; keine eigene vollständige unabhängige Gegenlesung dieses E-Ausschlusses im gelesenen LOG nachgewiesen. |
| S (zwei Sondergeraden) | Explizites lokales Modell über Q; Doppelpaarung lokal möglich | Kein globaler Ausschluss; ersetzt nicht die Z7-Gleichungen der restlichen Punkte. |
| T12 | T1, T2, mindestens zwei der fünf offenen Punkte benötigen 3 weitere aktive Stellen | N12, LOG 6422/6442; Gemini liest §§2–3 gegen (Klassengrenze und T1), nicht den späteren globalen Ausschluss NEU. |
| NEU | D1–D3, Ausschluss aktiver Doppelpaarung, T3, relaxed matching | Autorlauf: 50 vollständige Teilfälle, 18 direkte Rangwidersprüche, 208 Muster bis Matching, 0 Überlebende, kein Timeout im Schlusslauf. Kein unabhängiger Nachbau und keine Gegenlesung nachgewiesen. |

Nicht verwechseln: T12 erlaubte vorsorglich zwei gewöhnliche Doppelgruppen; NEU §3 reduziert die tatsächliche Zahl auf höchstens eine unter seinen Eingängen. Der alte Z-Code ohne Sondergeraden wird nicht unbesehen auf Sondergeraden übertragen. NEU benutzt eine schwächere notwendige Obermenge ohne freiwillige h-Gleichheiten oder Vierer-Komplementregeln im Schlusslauf; die Komplementregel bleibt aber im vorgeschalteten Doppelpaarungsausschluss erforderlich.

## 4. Fables Chartfamilien (a)–(i): vollständige Zuordnung zum aktuellen Stand

Quelle der Buchstaben ist FP §7.3. Diese Liste ist als Index gedacht; für disjunkte Fälle gilt §2. Alle folgenden Zeilen betreffen zunächst 2≠0, L=18.

| Fable-ID | Definition | Was inzwischen trägt | Was noch offen ist |
|---|---|---|---|
| (a) | Mindestens ein Träger r_ω≥4, sonst regulär/pilotartig | U (19); Z3 für dim U_L=1, r≤6−e; Z4/Z5 im reinen Fall ohne Sondergerade | Gesamter größere-Träger-Chart. Wurzelpaare nicht mehr starr; keine vollständige Enumeration mit freien Paarslots. |
| (b) | Andere Blockpartitionen, alle Dreipunktträger, regulär, keine Sondergerade | P + Z §§1–4 + ZG | **Geschlossen im Erkundungssinn**, einschließlich n_Y=13,14 und K₀≠0; beide Haushalte. |
| (c) | Y enthält κ(P)=0, P≠P_* | Z1 in allgemeiner Form ≤6; Z2; Dreipunkt-Lemma | Alle Sonderpunktcharts insgesamt offen. Auch d_P=1,2 an einem singulären Punkt ist nicht durch reguläre Kernsätze erfasst. d_P=3 braucht neue Eigenraumfälle. |
| (d) | P_* ist Y-Punkt | Dreipunkt-Lemma; Z1 mit (h,x), d_P≤4−rk(F₁(P_*),F₂(P_*)) | Offen; x dort nicht allein durch h bestimmt. Bei Geradenlage muss mindestens eine Sondergerade diesen Block tragen. |
| (e) | Rohgeraden durch P_* | E für eine, NEU für zwei einfache Sondergeraden, jeweils U9, K₀=0 und reguläre Dreipunkte | Transfer U8, allgemeiner einfache Sondergeraden (NEU §7), mehrfach belegte Sondergeraden, K₀≠0, alle Überlappungen mit (a),(c),(d),(f),(h). |
| (f) | Mindestens ein s_ω≠0 bei D=Fk | U (20); FP §7.3: alle nichtinzidenten Anteile durch k_P gekoppelt; Dreipunktträger können nicht nichtinzident sein | Der ganze Nichtinzidenzzweig mit mindestens einem größeren Träger bleibt offen. Z7 in der alten Form benötigt Geradenlage. |
| (g) | K₀≠0 | G1a bei ≥7 vollen regulären Zweierblöcken; Z §4 schließt R3-0-K | Mit Sondergeraden oder nichtregulären/größeren Trägern offen; der K₀≠0-Ausschluss ohne Sondergeraden darf nicht verallgemeinert werden. |
| (h) | Unreine Stelle trotz Geradenträger | Z3 gibt einen Teilbereich, in dem Reinheit automatisch folgt | Insbesondere dim U_L=2 mit r≥4 oder r>6−e; kein Ausschluss der wirklich unreinen Restfälle. |
| (i) | κ nicht primitiv | GO §3, Q12/Q13: schlechte Geraden = gemeinsame Linearfaktoren, höchstens drei verschiedene; exakter Syzygientest | Keine globale Primitivität hergeleitet. Positive-dimensionale singuläre Mengen möglich im Modell; bereits geschlossene R3-Fälle brauchen keine globale Primitivität. |

### 4.1 (a)/(h) – größere Träger explizit weiter unterteilen

Bei Geradenlage, regulären Y-Punkten, K₀=0, ohne Sondergeraden und **reinen** Stellen liefert Z5:

$$10\le n_Y\le14,\qquad \sum_\omega(r_\omega-3)\le29-2n_Y.$$

| n_Y | Anzahl Zweierblöcke | maximale Summe der Zusatzmarkierungen |
|---:|---:|---:|
| 10 | 9 | 9 |
| 11 | 8 | 7 |
| 12 | 7 | 5 |
| 13 | 6 | 3 |
| 14 | 5 | 1 |

Das sind notwendige Zahlengrenzen, keine Ausschlüsse aller dazu passenden Trägerprofile. FP §7.5 nennt für einfache Geraden in dieser Familie 58 grob gezählte Zahlentypen einschließlich der Dreipunktprofile (7,24,18,7,2 nach n_Y); diese Zählung nicht mit einer aktuellen vollständigen Inzidenzenumeration verwechseln.

Z3 (FP §7.2, K §1.3): Ist dim U_L=1 und e der gcd-Grad der zwei verbleibenden binären Kubiken auf L, so ist e≤2 und r≤6−e erzwingt Reinheit. Insbesondere ist r=4 dort rein. Die vier Auswertungen auf binären Quadriken haben genau eine Relation ρ; die Pfadquadriken sind w_i=w_i^0+ρ_i μ mit einer beliebigen binären Quadrik μ (drei Parameter). Die Eigenwertpaare dürfen also nicht mehr wie in P aus den anderen drei Rahmenpunkten abgelesen werden. Bei dim U_L=2 oder r>6−e ist eine neue Reinheits-/Unreinheitsprüfung notwendig.

Offene Untercharts mit Priorität: genau ein Viererträger (alle anderen Dreierträger), regulär, keine Sondergerade, dim U_L=1; danach mehrere Viererträger bzw. Fünferträger; erst danach unreine Träger und gemischte Sonderfälle. Man braucht einen neuen globalen Z7-Trägerfilter, der die zusätzliche Markierung pro Stelle mitrechnet. Die Zahlen M≥9 und die 2-/3-Masken aus NEU dürfen nicht unverändert benutzt werden.

### 4.2 (c)/(d)/(i) – singuläre Punkte und Primitivität

Ein singulärer Punkt mit d_P≤2 bleibt singulär: die Gleichung U_L=ker κ(P) aus dem regulären Doppellinienargument gilt dort nicht, und ein Zweierblock ist nicht automatisch voll. Bei d_P=3 gibt es gemeinsame Eigenraumdimensionen 3, 2+1 oder 1+1+1; am Basispunkt ist die Ergänzungskoordinate frei. Damit ist das alte aktive Inzidenzbudget nicht verfügbar.

Bei primitiver κ gibt es höchstens neun verschiedene gemeinsame Nullstellen über dem algebraischen Abschluss (P_* eingeschlossen), nach geeigneter Wahl zweier teilerfremder Kubiken im Spann. FP §7.3 nennt entsprechend höchstens acht weitere. Bei nichtprimitiver κ muss der gcd separat behandelt werden (Grad 1,2 oder 3); insbesondere reicht eine endliche Liste einzelner Sonderpunkte dann nicht. Primitivität ist nicht als allgemeines A₁₀-Lemma dokumentiert. GO Q12 unterscheidet für eine schlechte Gerade, ob ihre Gleichung in span(ℓ₁,ℓ₂) liegt (Syzygiedimension 2) oder nicht (Dimension 1). Das ist ein Hebel, aber kein Ausschluss. Eine gemeinsame quadratische Komponente ohne gemeinsamen Linearfaktor ist durch die Aussage über schlechte Geraden allein ebenfalls nicht ausgeschlossen.

### 4.3 (f) – Nichtinzidenz und Defektträger

Bei D=Fk sei K=supp(k) in den Y-Blöcken. Für jede Stelle mit s_ω≠0 gilt K⊆S_ω und K∩L_ω=∅. Die nichtinzidenten Komponenten sind s_ω k_P/(n_ω·P), also keine unabhängig variablen Richtungen. Aus π₀k=0 folgen weitere Kopplungen der H-Anteile. FP §7.3 und U (20) formulieren diese Eingänge; kein vollständiger Ausschluss dieses Zweigs ist belegt. Der Fall ist auch dann offen, wenn sämtliche Y-Punkte regulär sind.

## 5. Sondergeraden: genaue Transferlücke zwischen U9 und U8

**Neue Zusammenführung für Claude, kein unabhängiger Prüfvermerk.** NEU §0 grenzt seinen Ausschluss ausdrücklich auf (9,0) ein. Es wäre daher falsch, in einer Bestandsübersicht den U8-Sonderchart bereits mit XG/XP zu schließen. Andererseits ist die verbleibende Übertragung sehr konkret und lässt sich aus den gelesenen Texten plausibel herstellen; sie sollte der erste Gegenleseauftrag sein.

1. FP §1 (auch P §1) bestätigt das Dreipunkt-Lemma für beide Haushalte, unabhängig von D: Die drei quadratischen Pfadkoeffizienten liegen in der von a⊗a, a⊗b+b⊗a, b⊗b erzeugten Ebene der symmetrischen Quadrate (Vektordimension 3). Bei genau drei Trägerpunkten folgt, dass alle drei Punkte auf L_ω liegen. Bei D=Fk ist folglich s_ω=0. Die Lagrange-Quadriken geben die reinen Blockrichtungen und starren Wurzelpaare.
2. K §1.7 und FP §7.2 liefern den gemeinsamen Z7-Raum in beiden Haushalten. Der Koeffizientenkern der elf Ω-Paare hat Dimension 11−u_Ω. Die Liftabbildung auf diesem Kern landet in D. Ihr Kern hat deshalb Dimension mindestens 11−u_Ω−dim D=2. Wähle einen zweidimensionalen Unterraum. Für U8 ist dies 3−1=2, für U9 2−0=2. Die lokalen Gleichungen benutzen diesen gemeinsamen Raum und nicht den gesamten dreidimensionalen Paar-Kern.
3. Reinheit, Z1/Z2, Θ-Unabhängigkeit, die binäre Teilbarkeit, K₀=0 und Σd_P=19 liefern die übrigen Eingänge in NEU §2. Insbesondere hängen die gewöhnlichen Doppelvereinigungen in D1–D3 nur an diesen Eingängen, nicht am Verschwinden von D als Ganzem.
4. Die Doppelpaarungsrechnung NEU §4 sowie T3 und das Masken-/Matchingmodell §§5–6 benutzen nach ihrer Formulierung keine weitere D-spezifische Größe. Der Schlusslauf arbeitet mit 11 Stellen und 19 Blockdimensionen, die beide Haushalte gemeinsam haben.

**Folgerung (konditional hergeleitete Brücke):** Wenn der abstrakte Ausschlusssatz NEU in seiner in §2 und §7 formulierten Eingangsform gegengelesen wird, reicht er auch für den U8-Dreipunktchart mit K₀=0 und ausschließlich einfach belegten Sondergeraden. Dafür ist kein erneuter Rechnerlauf nötig. In dieser Landkarte bleibt die Zelle T, bis der Begleitchat die Brücke und NEU zusammen akzeptiert. Der bereits dokumentierte Ausschluss R3-0 braucht diese neue Brücke nicht.

### 5.1 Weitere einfache Sondergeraden

Die Verallgemeinerung in NEU §7 ist mathematisch plausibel und klar abgegrenzt, aber nicht mit einem unabhängigen Ausschlussbericht zu verwechseln. Prüfen:

- Jede nichtnullige κ·h ist eine Kubik. Enthält sie eine Sondergerade, hat sie am P_* Ordnung mindestens zwei, daher höchstens eine gewöhnliche Gerade als weiteren Faktor. Eine h-Dreierklasse enthält folglich entweder zwei Sondergeraden und eine gewöhnliche oder drei Sondergeraden.
- Drei Sondergeraden haben außerhalb P_* keine gemeinsamen Punkte. Bei unmarkiertem P_* kann eine Doppelpaarung daher nur die gewöhnliche Mitte mit zwei Sonderblättern sein. Eine beliebige weitere Sondergerade kann nicht in dieselbe h-Klasse hinzutreten (Grad 3).
- In D1–D3 sind alle Doppelgruppen gewöhnlich; zwei verschiedene einfache Sondergeraden können keinen gemeinsamen regulären Einerblock markieren. Diese Argumente brauchen nicht die genaue Anzahl zwei. Der neue kürzere M=11-Beweis über einen vierten Kubikfaktor ist hierfür geeigneter als die längere erste Fallanalyse, die die Eindeutigkeit der Dreierklasse nutzte.

Wenn diese Verallgemeinerung und §5 tragen, wird die ganze Zeile R3-einfach (beliebige Anzahl einfacher Sondergeraden, K₀=0) in beiden Haushalten mit einem einzigen abstrakten Satz erledigt. **Dies wäre ein wichtiger Konsolidierungsschritt, kein Abschluss aller regulären Dreipunktcharts**, denn R3-mult* und R3-K* bleiben.

## 6. Charakteristik 2 – eigene Wurzel und bisherige Teilergebnisse

### 6.1 L=18 (zwei gemischte Relationen), C18-8 und C18-9

AF §§1–3 liefern die gemeinsame Präsentation und binäre Relationsidentitäten charakteristikfrei. FA §3 und GO §§1,3 geben den entsprechenden Paar-Rang-/Quotientenrahmen als Prosaherleitung. Die Dreipunkt-Reinheit selbst ist laut FP §1 charakteristikfrei (a⊗b+b⊗a bleibt neben a⊗a und b⊗b unabhängig). Viele der späteren Z7-Argumente sind reine Inzidenz- und lineare Rangargumente, die nicht durch 2 teilen.

**Aber:** Die konkreten Ausschlussberichte P, Z, E, NEU sind für 2≠0 formuliert. Ein vollständiger Abgleich ihrer Eingänge (einschließlich des Piloten, G1/G5, der binären Rahmen- und Θ-Bedingungen, Z2, Z7, der K₀-Quotientenzählung und der lokalen Eigenraumgruppen) für 2=0,L=18 wurde in der gelesenen Dokumentation nicht gefunden. Daher wird kein char-2-Chart hier als geschlossen gezählt. Empfehlung: den Transfer des schwächeren NEU-Kerns direkt prüfen, statt eine separate große Steigungssuche zu starten. Bei R3-0,K₀≠0 bleibt Z §4 gesondert zu prüfen. Der Sonderpunkt- und größere-Trägerbereich bleibt auch bei erfolgreichem Transfer offen.

Zusatzbefund GO §4.4: Im char-2-L=18-Zweig hat span(Tz_Ω) Rang ≤10 (bei elf Ω-Stellen). Unter den Q0-Eingängen führt dies zur Alternative T singulär oder nichttrivialer vertikaler Paarraum W_vert; die generische Projektion q+tp ist genau bei W_vert=0 injektiv. Kein Ausschluss beider Alternativen. Dieser Hebel ist spezifisch für char 2 und sollte nicht mit dem ungeraden R3-Ausschluss vermengt werden.

### 6.2 L=17 (reine Frobeniusrelation plus eine gemischte Relation), C17-8 und C17-9

Hier ist F₀=(X₀²,X₁²,X₂²), ℓ₀=0; zusätzlich gibt es eine gemischte Relation mit einziger Ergänzungslinearform ℓ. Die L=18-Kubik mit zwei unabhängigen ℓ_i und ihrem einzelnen gemeinsamen Basispunkt ist nicht das richtige Objekt. Insbesondere ist die Ausnahmegeometrie der gemischten Relation an der Geraden ℓ=0 gesondert zu behandeln. Die allgemeine AF-Normalform (13),(21),(23),(26),(27) bleibt der exakte Prüfrahmen.

| Unterzweig / Bedingung | Vorliegender Text | Befund |
|---|---|---|
| Beide Haushalte, reine Relation | AF §§1.2,2,6.1 | h_ω=λ_ω n_ω^[2] an der Frobeniusrelation, mindestens zehn Ω-Stellen mit λ≠0 und zehn verschiedene Normalen; gewichtete zehnkubische Auswertung hat Rang zehn. Eine notwendige nichtnullige quadratfreie Quartik auf den aktiven Normalen. Kein Gesamtausschluss. |
| u=8, Spektralprofil | C2 §§1–2 | Filter E: 797→341; rein numerischer Filter P: 341→341. Zahlenprofile, keine geometrischen Realisierungen und keine getrennten 341 Charts je L. |
| u=9, Spektralprofil | FA §3 | Schlupf 5 und Korangsumme 11, kein dokumentierter entsprechender vollständiger Profilabschluss. |
| δ_H=0 (invarianter reiner Ergänzungskern) | AF §7.1, Brücke (38) | Reduktion auf Verfahren für m=9 mit Länge ≤44. Ausschluss nur unter vollständigem A₉-Endsatz im betreffenden Körper. Hier kein eigenständiger A₁₀-Abschluss. |
| u=8 und Paar-Rangverlust bei H-Projektion | GO §4.2, A10-Q | Unter abgesichertem A₉-Endsatz und Quotientenrahmen: U′∩G²=0, H-Paar-Rang 8. Sonst kein unbedingter Ausschluss. |
| u=8, dim D=1, Defektträger ≤2 Blöcke | GO §4.3 | Unter A₉-Endsatz ausgeschlossen; |supp k|≥3. Größere Träger offen. |
| Geradenträger / Schnittbudget | GO §3, Q12/Q13 | Für L=17 keine schlechte Gerade unter den übernommenen Eingängen; jeder Block mit Dimension >dim D_P braucht ≥2 verschiedene inzidente Rohgeraden. Kein vollständiger Chartabschluss. |

AFs lokaler GF(16)-Datensatz (Anhang B) erfüllt nur die Ω-Teilsysteme, kein vollständiges Brent-System; er darf nicht als 49er-Verfahren oder als Gegenbeweis gegen einen späteren globalen Ausschluss gewertet werden. Der analoge GF(7)-Datensatz aus AF §4.3 (L=18) fällt nach U am Paar-Rang-Test. Die Brücke (38) ist bei L=18 schwächer: ≤45+δ_H statt ≤44+δ_H (BR); der gewünschte Zwang δ_H≥1 folgt dort nicht aus R(⟨3,2,9⟩)=45.

Der A₉-Endsatz wird in dieser Übersicht bewusst nur als Bedingung verwendet, nicht aus früheren Erkundungsbeweisen oder einem möglichen Fortschritt in einer anderen Sitzung als bereits geprüft übernommen. Bei späterer Absicherung müssen die T-Zellen mit diesem Eingang gezielt aktualisiert werden.

## 7. Priorität und konkrete nächste Aufträge (für die Koordination, kein Startauftrag)

### P0 – Konsolidierung vor neuen Rechnungen

1. NEU §§2–5 unabhängig gegenlesen (insbesondere D1–D3, aktiver Doppelpaarungsausschluss M=9,10,11, und die schwächere Modellprojektion). Den relaxed matching-Lauf unabhängig nachbauen und die vier nichtleeren Parameterprofile kontrollieren. Die eigentliche Leere ist wichtiger als identische Symmetriezähler.
2. Die Eingangsbrücke aus §5 dieser Landkarte und die Verallgemeinerung auf ≥3 einfache Sondergeraden aus §5.1 prüfen. Wenn beides trägt, zusammen in einem Satz formulieren: R3, regulär, K₀=0, alle Sondergeraden einfach, beide Defekthaushalte. Diese eine Aussage ersetzt die fragmentierten R3-1/R3-2/R3-3+-Berichte als zukünftige Referenz.
3. Denselben abstrakten Satz im char-2-L=18-Rahmen auf Eingangsdeckung prüfen. Kein neuer endlicher Lauf, wenn die Eingänge vollständig charakteristikfrei sind. Falls ein Eingang nicht trägt, die erste konkrete Stelle und ihren Gegenchart nennen.

### P1 – die zwei verbliebenen regulären Dreipunktfamilien

- **R3-mult***: Bestimme mit der tatsächlichen 6×5-Binärmatrix aus AF (13) die zulässigen Kern- und Belegungsdimensionen einer Sondergerade. Prüfe, ob Mehrfachbelegung durch reguläre Markierungen, Θ-Rang und Basiswertordnung überhaupt möglich ist. Kein pauschales Z6 für diese Geraden. Danach gegebenenfalls D1–D3 verallgemeinern.
- **R3-K***: Z §4 über den Quotienten F³/K₀ mit Sondergeraden neu führen. Kernklasse und Nichtkernfasern getrennt. G1a erledigt n_Y≤12; ohne Sondergeraden ist K₀ bereits ausgeschlossen. Nicht die alte Fasergröße zwei ungeprüft auf eine Faser mit Sondergeraden anwenden.

Diese beiden Ziele sind eng und schließen bei Erfolg den gesamten regulären Dreipunktbereich des ungeraden A₁₀. Der günstige Fall wäre, dass eines der Lemmata auch größere reine Träger mitnimmt; dies nicht vorab behaupten.

### P2 – genau ein Viererträger

Regulär, zunächst b_*=0, K₀=0, alle übrigen Träger dreipunktig, dim U_L=1 auf der Vierergeraden. Z3 gibt Reinheit und drei freie Pfadparameter. Entwickle ein Z7-/Rangbudget mit insgesamt 34 statt 33 Markierungen; erst danach freie Paarslots und exakte Restpolynome. Das ist der natürliche Übergang zu Fables (a). Kein Rückgriff auf das unveränderte T3/Matchingmodell für reine Dreipunkte.

### P3 – singuläre Punkte und Nichtinzidenz

(c),(d),(i) mit GO Q12/Q13 koppeln, zuerst eine singuläre Gerade bzw. ein einzelner nichtregulärer Block. Für (f) die gemeinsame k_P-Kopplung statt unabhängiger nichtinzidenter Richtungen nutzen. Der char-2-Frobeniuszweig L=17 sollte getrennt auf den globalen A₉-Starrheits-/Restriktionshebel aufbauen, sobald die benötigte A₉-Aussage abgesichert ist.

### Fortschreibungsregel

Neue Berichte bekommen zuerst eine Chart-ID aus §2/§3, dann alle zusätzlichen Annahmen (Charakteristik, L, u, dim D, s_ω, n_Y, Trägergrößen, P_*-Belegung, b_*,e_*, K₀, regulär/singulär, gcd κ, Reinheit). Notiere die **genaue Ausschlussaussage**, Beweisdatei/Commit, unabhängige Gegenlesung und ggf. vollständigen Rechnerlauf. Ein lokales Modell, eine Liste notwendiger Zahlen oder ein Timeout ist kein Ausschluss. Ein T-Zweig darf nur nach nachgewiesenen Eingängen auf XP/XG/XN wechseln. Fables ursprüngliche Größenordnung 10⁵–10⁶ Zahlentypen (FP §7.5) ist eine grobe Planungsschätzung, keine aktuelle Zahl offener Charts. Kein globaler Prozentwert der Überdeckung ohne vollständige disjunkte Enumeration.

## 8. Quellenregister (commitfixiert)

Alle Repo-Pfade und Links beziehen sich auf `050952bb77309a7cadc6deeebc3a33e8a6fc241b`; NEU ist die separat übergebene Chat-Datei. Abschnittsangaben oben sind für die Navigation gedacht, nicht als Ersatz für Gegenlesung.

| Kürzel | Datei | Maßgeblicher Inhalt |
|---|---|---|
| RP | [erkundung/char2-allgemein/chatgpt-restprofile-9-11.md](https://github.com/Justus42/matmul-rank-n2m/blob/050952bb77309a7cadc6deeebc3a33e8a6fc241b/erkundung/char2-allgemein/chatgpt-restprofile-9-11.md) | §§1–2, §10: Restliste und L-Werte |
| AF | [erkundung/char2-allgemein/chatgpt-a-familie-9-11.md](https://github.com/Justus42/matmul-rank-n2m/blob/050952bb77309a7cadc6deeebc3a33e8a6fc241b/erkundung/char2-allgemein/chatgpt-a-familie-9-11.md) | §§0–4, 6–8: gemeinsame Präsentation und exaktes Blocksystem |
| U | [erkundung/char2-allgemein/chatgpt-a10-ungerade.md](https://github.com/Justus42/matmul-rank-n2m/blob/050952bb77309a7cadc6deeebc3a33e8a6fc241b/erkundung/char2-allgemein/chatgpt-a10-ungerade.md) | §§1–4, (4),(9),(13)–(20): ungerade Reduktion |
| F | [erkundung/char2-allgemein/claude/fable-gegenlesung-a10.md](https://github.com/Justus42/matmul-rank-n2m/blob/050952bb77309a7cadc6deeebc3a33e8a6fc241b/erkundung/char2-allgemein/claude/fable-gegenlesung-a10.md) | PR #585: Gegenlesung U |
| P | [erkundung/char2-allgemein/chatgpt-a10-pilot.md](https://github.com/Justus42/matmul-rank-n2m/blob/050952bb77309a7cadc6deeebc3a33e8a6fc241b/erkundung/char2-allgemein/chatgpt-a10-pilot.md) | §§1–3: Pilot und Dreipunkt-Lemma |
| FP | [erkundung/char2-allgemein/claude/fable-gegenlesung-a10-pilot.md](https://github.com/Justus42/matmul-rank-n2m/blob/050952bb77309a7cadc6deeebc3a33e8a6fc241b/erkundung/char2-allgemein/claude/fable-gegenlesung-a10-pilot.md) | PR #604, §§1–6, §7.1–7.6: ursprüngliche Charts (a)–(i) |
| K | [erkundung/char2-allgemein/chatgpt-a10-dreipunkt-kern.md](https://github.com/Justus42/matmul-rank-n2m/blob/050952bb77309a7cadc6deeebc3a33e8a6fc241b/erkundung/char2-allgemein/chatgpt-a10-dreipunkt-kern.md) | §1 Z1–Z7, §2–3: kombinatorischer Kern |
| KG | [erkundung/char2-allgemein/claude/pruefung-opus-gegenlesung-a10-kern.md](https://github.com/Justus42/matmul-rank-n2m/blob/050952bb77309a7cadc6deeebc3a33e8a6fc241b/erkundung/char2-allgemein/claude/pruefung-opus-gegenlesung-a10-kern.md) | PR #615: Gegenlesung, Peeling-Korrektur |
| Z | [erkundung/char2-allgemein/chatgpt-a10-z7-kern.md](https://github.com/Justus42/matmul-rank-n2m/blob/050952bb77309a7cadc6deeebc3a33e8a6fc241b/erkundung/char2-allgemein/chatgpt-a10-z7-kern.md) | §§1–4, Anhang A/B: regulärer Dreipunktabschluss ohne Sondergeraden |
| ZG | [erkundung/char2-allgemein/claude/pruefung-opus-gegenlesung-a10-z7.md](https://github.com/Justus42/matmul-rank-n2m/blob/050952bb77309a7cadc6deeebc3a33e8a6fc241b/erkundung/char2-allgemein/claude/pruefung-opus-gegenlesung-a10-z7.md) | PR #626: unabhängige Gegenlesung und Nachbau |
| E | [erkundung/char2-allgemein/chatgpt-a10-eine-rohgerade-pstern.md](https://github.com/Justus42/matmul-rank-n2m/blob/050952bb77309a7cadc6deeebc3a33e8a6fc241b/erkundung/char2-allgemein/chatgpt-a10-eine-rohgerade-pstern.md) | §§1–4: genau eine einfache Sondergerade |
| S | [erkundung/char2-allgemein/chatgpt-a10-zwei-rohgeraden-pstern.md](https://github.com/Justus42/matmul-rank-n2m/blob/050952bb77309a7cadc6deeebc3a33e8a6fc241b/erkundung/char2-allgemein/chatgpt-a10-zwei-rohgeraden-pstern.md) | §§1–4: lokales positives Modell, globale Fortsetzung offen |
| T12 | [erkundung/char2-allgemein/chatgpt-a10-z7-t1-t2-zwei-sondergeraden.md](https://github.com/Justus42/matmul-rank-n2m/blob/050952bb77309a7cadc6deeebc3a33e8a6fc241b/erkundung/char2-allgemein/chatgpt-a10-z7-t1-t2-zwei-sondergeraden.md) | §§2–5: T1/T2, offene Punkte |
| N12 | [erkundung/char2-allgemein/begleitchat-lesenotiz-a10-zwei-sondergeraden.md](https://github.com/Justus42/matmul-rank-n2m/blob/050952bb77309a7cadc6deeebc3a33e8a6fc241b/erkundung/char2-allgemein/begleitchat-lesenotiz-a10-zwei-sondergeraden.md) | Gegenleseumfang Gemini: §§2–3 von T12 |
| FA | [erkundung/chatgpt-forschungsanalyse-m9-11.md](https://github.com/Justus42/matmul-rank-n2m/blob/050952bb77309a7cadc6deeebc3a33e8a6fc241b/erkundung/chatgpt-forschungsanalyse-m9-11.md) | §3, §6: charakteristikfreies Spektralbudget, A₁₀ |
| C2 | [erkundung/char2-allgemein/claude/chatgpt-a10-a11-profile.md](https://github.com/Justus42/matmul-rank-n2m/blob/050952bb77309a7cadc6deeebc3a33e8a6fc241b/erkundung/char2-allgemein/claude/chatgpt-a10-a11-profile.md) | Charakteristik 2, u=8: 797→341 |
| GO | [erkundung/char2-allgemein/claude/chatgpt-globale-operatorstarrheit.md](https://github.com/Justus42/matmul-rank-n2m/blob/050952bb77309a7cadc6deeebc3a33e8a6fc241b/erkundung/char2-allgemein/claude/chatgpt-globale-operatorstarrheit.md) | §§1,3,4.2–4.4: Q0, Q12/Q13, A10-Q |
| BR | [erkundung/chatgpt-a10-bruecke.md](https://github.com/Justus42/matmul-rank-n2m/blob/050952bb77309a7cadc6deeebc3a33e8a6fc241b/erkundung/chatgpt-a10-bruecke.md) | Grenze der Brücke (38) bei L=18 |
| LOG | [LOG.md](https://github.com/Justus42/matmul-rank-n2m/blob/050952bb77309a7cadc6deeebc3a33e8a6fc241b/LOG.md) | A₁₀-Einträge u.a. L3260ff., L3323ff., L3379ff., L3472ff., L3571ff., L3636ff., L5075ff., L5848ff., L6279ff., L6418ff., L6440ff. |
| NEU | `chatgpt-a10-sonderchart-uebergabe.md` (separate Chat-Datei, 346 Zeilen laut Übergabe) | §§2–7 und Anhänge A/B; globaler Sonderchart-Ausschluss; nicht als Repo-Datei am Lesestand nachgewiesen |

**Abschluss:** Diese Übersicht hat keine neuen Ausschlüsse als unabhängig geprüft gewertet. Sie macht den möglichen Transfer auf U8 und die größere Klasse einfacher Sondergeraden explizit sichtbar, ohne ihn vor der Gegenlesung als erledigt abzuhaken. Keine neue Rechnung und kein Statuswechsel. A₁₀ bleibt offen.
