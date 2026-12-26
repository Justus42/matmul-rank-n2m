Außerhalb der Stufen, ungeprüft, kein Status.

# Nachtangriff 14.3 H5: auch die ungesättigten Reste bei θ=2

Dot (OpenAI ChatGPT; genaue Modellversion nicht verifiziert), 26.12.2026.

**Grundlage (übernommen):** mein Bericht `chatgpt-14-3-h5-saettigung.md` (Lesestand [1e14f065d5466536f0eee2078507badc312e3a66](https://github.com/Justus42/matmul-rank-n2m/commit/1e14f065d5466536f0eee2078507badc312e3a66), Merge #2116), dessen Endregister `ref/final-u0-1.jsonl` und `ref/final-u0-0.jsonl` sowie die dortigen Eingänge. Beim späteren Repo-Abgleich war main auf [9462b41bf4c34f2a1fffdee74243e9a324503883](https://github.com/Justus42/matmul-rank-n2m/commit/9462b41bf4c34f2a1fffdee74243e9a324503883), #2117 (anderer Auftrag bei m=15). Der Nachtauftrag erfolgte hier im Chat, nicht über eine neue Auftragsdatei. Benutzt werden die **gerade übergebenen**, noch nicht gegengelesenen Sättigungs-Endregister, nicht eine angenommene neue Repo-Abnahme. Repo nur gelesen. Keine Lean-Ausführung.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Alle 1 040 ungesättigten Auswahlzweige verworfen; Restregister leer** | hergeleitet, nachgerechnet | die 280 Masken aus H5-Sättigung, θ=2, h=5, u=0, k≤1; unter den Eingängen |
| Die Ränge κ₀=10: 936 → 0 Zweige | hergeleitet, nachgerechnet | Rang neun des Gruppenraums: skalarer Cliquenpreis; Rang zehn: Farb-Koeffizientenpreis und vollständige Inaktivabdeckung |
| Die Ränge κ₀=9: 96 → 0 Zweige | hergeleitet, nachgerechnet | Relationsträger neun: zwei fehlende Gruppenrelationen und Slotcode; unabhängige Inaktive: roher Farbpreis |
| Die Ränge κ₀=8: 8 → 0 Zweige | hergeleitet, nachgerechnet | k=0: gemeinsamer Roh-Lift; k=1: zwei Schlüsselorbittypen, 70 normierte U, zuletzt sechs, alle unverträglich |
| Universelles Slotlemma und Farb-Koeffizientenpreis | hergeleitet | für direkte reine Punkttensorgruppen mit W=X, nicht auf m=14 beschränkt; konkreter Brent-Scalarfilter aus den H5-Schlüsseln |
| **H5 θ=2: das zuletzt offene nichtbinäre Register ist leer** | hergeleitet aus obigen und früheren Berichten | setzt deren Reduktionen einschließlich IH₁₄ voraus; keine neue Gesamtbehauptung zu m=14 |

**Hergeleitet.** Zwei neue Hebel ersetzen den breiten Längen-DFS. Erstens: Die fehlenden reinen Rechten bilden im Quotienten einen kleinen binären Code, dessen Gewicht-eins-, -zwei- und -drei-Wörter mit ganz konkreten Breite-eins-Brent-Modellen kompatibel sein müssen. Im ganzen Register ist **kein einziger Gewicht-eins-Schnitt** möglich. Gewicht zwei gibt einen Graphen mit maximaler Clique drei (bei κ₀=8 sogar leer). Damit werden die fast gesättigten Modelle in wenigen exakten Schritten sehr starr. Zweitens: Zu jedem reinen Recht gehört neben der Auswertung ein Farb-Koeffizientenwert. Auf dem Inaktivgruppenraum verschwindet dessen Relationsabbildung. Dies erzwingt einen gemeinsamen Farbpreis im Rohraum und macht die Auswahl der aktiven Ω erheblich schärfer. Bei den vier letzten κ₀=8-Zweigen muss tatsächlich der gemeinsame H-Bildraum bis auf Symmetrie vollständig festgelegt werden; die gemeinsame rohe Wahl der neun aktiven Ω ist dann leer.

## 1. Eingänge, Symmetrie und Bezeichnungen

**Übernommen.** CA=`erkundung/char2-allgemein/`. H5=`CA/chatgpt-14-3-h5.md` §§1,3; H5NB=`CA/chatgpt-14-3-h5-nichtbinaer.md` §§1–4 (KV, KM, binärer Koeffizientenspann N, affine Labelkarten); H5R=`CA/chatgpt-14-3-h5-nichtbinaer-rest.md` §§1–3,5–6 (Roh-Lift, UC1–3, Normale und Brent-Bildtest); SAT=`chatgpt-14-3-h5-saettigung.md` §§1–5 (Gruppenraum, formale Orientierung, Rohkernel, echter Brent-Quotient). Satz D (Mindestgewicht neun), K4 (Unabhängigkeit der inaktiven Kreuzklassen), Lemma S mit f_j≤2j−1 bis j=11, f₁₂≤22, f₁₃≤24 sowie (IH₁₄) werden wie dort benutzt. Aus SAT §3 auch die Klassenformeln für ein Paket plus Einzel-Y bei u=0. Die Sätze A–H, K, L werden nur in der Form der bestehenden H5-Kette übernommen. Weder R₂(14) noch ein unbedingter 70er-Rang ist Eingang. Die Vorberichte sind nur übernommen, nicht hier vollständig gegengelesen.

**Übernommen.** A=F₂³, X=F₂¹⁴. Reine Punkttensorgruppen p⊗W_{c,p} sind in E=A⊗X direkt über alle Farben; G=⊕_{c,p} W_{c,p} äußerlich direkt, dim G=β=24. Summenabbildung s:G→X ist surjektiv (W=X); J=ker s, dim J=10. Die Farbdimensionen β_c=Σ_p dim W_{c,p}, w_c=dim Σ_p W_{c,p}. Die Eingangszeilen haben Gesamtüberschuss höchstens eins; für κ₀=8,9 immer genau eins und eine Zehnerfarbe, (β,w)=(7,10,7),(7,9,7) bzw. Tausch der ersten beiden Farben. ℰ:X→A⊗N, dim₂N=h=5, k=dim kerℰ∈{0,1}, U=ℰ(X), dim U=14−k. Bei jedem Inaktiv-Ω mit (p,q,p+q) gilt ℰ(x)=p⊗ν, ℰ(y)=q⊗ν, ℰ(x+y)=(p+q)⊗ν; die Koeffizienten ν sind nicht null, auch für k=1 (sonst lägen x,y beide in höchstens einer Kerndimension und ein Endpunkt wäre null, gegen K4). Bei Aktiven gilt KV mit den tatsächlichen Fehlerwerten des Schlüssels. N besitzt C=⟨γ,z'γ⟩ binärer Dimension zwei, gewichtete Keilkoeffizientenrang n=1 (H5NB/H5R), drei Skalen γ₀,γ₁,γ₂=γ₀+γ₁.

**Nachgerechnet.** Das Eingangsregister umfasst 432 gleichpunktige Zweige, alle κ₀=10,k=0; 608 verschiedenpunktige Zweige (504 bei κ₀=10, 96 bei κ₀=9, acht bei κ₀=8). Die Zweige werden bei den aufwendigen Rechnungen nur unter den GL₃-Karten identifiziert, die P,Q festlassen und die gewichteten Keilvektoren kontragradient mittransformieren, mit geordneten β,w,ts und allen wirklichen aktiven Schlüsseln. Es gibt 206 solche Orbittypen. `final_night.py` prüft auf **allen 1 040** Zweigen, dass die geerbte Liste W der vorgeschriebenen Defekträume genau die aus den übergebenen Schlüsseln neu berechneten Δ_f für die Ebenen durch P,Q ist. Also wird keine zusätzliche unterschiedliche Modellbedingung unter einem Schlüsselorbit versteckt. Die Eingangsdateien sind die Original-Endregister von SAT; deren SHA256 steht im Prüfer.

## 2. Gemeinsames Fast-Sättigungslemma: der Slotcode

**Hergeleitet.** Für κ=κ₀ inaktive Ω sei g die Dimension ihres **rohen** Gruppentupelspanns in J. Bezeichne G_in=⊕ W^in_{c,p} die äußere Summe der tatsächlich von ihnen erzeugten Punktgruppen, X_in=s(G_in), b=dim G_in, j=dim X_in, t=b−j=dim ker(s|G_in). Dann g≤t≤10. D gibt für κ≤10 höchstens eine nichtnullige Gruppenrelation (zwei unabhängige Worte würden Griesmer 14 erfordern); für κ≤8 keine. Kandidaten:

| κ | g möglich | δ=10−g |
|---:|---|---|
|10|9,10|1,0|
|9|8,9|2,1|
|8|8|2|

**Hergeleitet.** Ergänze die beobachteten reinen Gruppenspannen zur gesamten reinen Basis. Es fehlen genau s_*=24−b Basisrichtungen, mit ihren jeweiligen festen Farben und linken Punkten; nenne sie Slots. Ihre Bilder im rohen Rechtsquotienten Z=X/X_in erzeugen Z, dim Z=q_*=14−j. Der einzige relevante Relationsraum der Slots in Z ist

    R_* = ker(F₂^{s_*} → Z),   dim R_* = s_*−q_* = 10−t.        (S)

Dies ist unabhängig von der Auswertungsabbildung, also auch bei k=1 exakt. Die noch fehlenden ursprünglichen pure-Basisrichtungen sind im Rohraum zwar gruppenweise unabhängig, im Quotienten Z dürfen sie null oder abhängig sein. Man darf sie erst bei R_*=0 alle als unabhängige Quotientenrichtungen behandeln.

**Hergeleitet.** Jede binäre skalare Linearform auf Z liefert ein Wort in R_*^⊥, und umgekehrt. Unter der zugehörigen Projektion auf Breite eins verschwinden die gesamten Inaktivwerte und alle reinen beobachteten Pfade; von den Slots wird genau der Wortträger als reine Farb-Punkt-Pfade sichtbar. Das liefert einen äußerst billigen notwendigen Brent-Test. Ist ein Gewicht-eins-Wort in der tatsächlichen Schlüsselmaske auch mit maximaler Produktspanne nicht möglich, darf die Spalte der Relationsmatrix von R_* zu diesem Slot nicht null sein. Ist Gewicht zwei bei zwei Slottypen nicht möglich, dürfen ihre Relationsmatrixspalten nicht gleich sein. Für drei verschiedene Nichtnullspalten, deren Summe null ist, erzwingt derselbe Schluss den entsprechenden Gewicht-drei-Test.

**Hergeleitet (verallgemeinerbarer Satz).** Diese Form gilt auch bei anderer Breite m und anderer β, sofern der reine Rechtsspann ganz X ist und reine Punktgruppen extern direkt in G stehen: Statt 10 tritt β−m. Verbietet der skalare Klassen-/Brent-Test jedes Einzelwort und hat sein zulässiger Zweiergraph Cliquezahl ω (ohne Schleifen), dann

    s_* ≤ (2^{dim R_*}−1)·max(1,ω),
    q_*=s_*−dim R_*.

Denn alle Relationsmatrixspalten sind nichtnullig; die Slots gleicher Spalte bilden eine Clique (ein einzelner Slot ist zulässig für diese arithmetische Obergrenze). Bei dim R_*=0 muss s_*=0 gelten. Bei dim R_*=2 müssen darüber hinaus alle Dreier der drei verschiedenen Spaltentypen den skalaren Dreiertest bestehen. Dieses Lemma ist kein eigener allgemeiner Rangabschluss; die skalare Öffnung hängt von der konkreten Schlüsselmaske ab. Seine spätere Übertragung auf m=15 verlangt also nicht eine erneute Aufzählung aller Inaktiven, sondern zunächst den jeweiligen winzigen Scalarfilter und die dortige β−m-Bilanz.

### 2.1 Der unabhängige Scalarfilter

**Hergeleitet.** Für u=0 sind im rohen Breite-eins-Quotienten zwei linke Vektoren p,q, rechte Bits x,y und Produktvektor [p x,p y,q x,q y]. Die τ-Zielvektoren sind [0,t,t,0], t∈A. Die nativen Bits sind r₀,r₁,r₂ am Paketpunkt P und z₀,z₁ am Einzel-Y-Punkt Q (z₂=0). Wie in SAT §3 kann man die Y-Repräsentanten durch reine Paarprodukte auf gemeinsame native Rechten bringen, da Unterschiede im gleichen Farb-Punkt-Raum liegen. Für einen aktiven Schlüssel (p,q,p+q;t) ist daher je Farbe c die notwendige Gleichung

    l_c v_c + [t_c & 1] P r_c + [t_c & 2] Q z_c ∈ B_c^scalar,
    v=(x,y,x+y),
    B_c^scalar=span der skalaren reinen Slotpunkte in Farbe c.             (S1)

Alle native Bits und aktiven Rechtspaare erfüllen ein gemeinsames homogenes binäres lineares System. Ein maximal großzügiger zulässiger Produktspann entsteht, indem man (a) alle verbleibenden Paarprodukte der sichtbaren reinen Slots einsetzt, (b) **für jede einzelne gegebene linke Lage** das Bild des gesamten Lösungsraums von (S1) unter der linearen Produktvektorabbildung hinzufügt. Dieselbe Konstruktion gilt für die vier Y. Fehlt im so erzeugten Oberraum ein τ-Ziel, kann kein wirklicher Lösungsvektor den Brent-Spann erzeugen. Das ist nur eine notwendige Bedingung; ein positiver Test erlaubt unterschiedliche Lösungen bei verschiedenen Produkten. Wir benutzen positive Tests nie als Existenz einer Faktorliste. Der Test verlangt noch nicht die Länge oder Rangobergrenze der projizierten Multiplikation.

**Nachgerechnet.** `scalar.py` (gemeinsamer binärer Lösungsraum) und vollkommen getrennt `scalar_control.cpp` (direkte Enumeration der 32 nativen Bitmuster, aller vier aktiven skalaren Paare pro Schlüssel, direkte äußere Matrixmultiplikation und unabhängige low-pivot Spannrechnung) ergeben **dieselben Mengen** auf allen 206 Schlüsselorbiten:

| Scalarfilter | Ergebnis |
|---|---:|
| erlaubte Einzel-Slot-Typen, Summe über alle Orbittypen | **0** |
| erlaubte Zweier-Slot-Multimengen, aufsummiert | 3 258 |
| maximale Cliquezahl des Zweiergraphs | **3** (kein Loop) |
| bei allen κ₀=8-Orbiten | kein Zweierwort |
| erlaubte Dreier, aufsummiert auf κ₀=8/9-Orbiten | 34 124 |

Die Mengen (nicht bloß ihre Zahl) werden in `scalar-control.in` verglichen. Das absichtlich verfälschte Programm, welches die Labelbedingungen in (S1) weglässt, liefert bereits beim ersten Orbit 21 fälschlich zulässige Einzelslots. Es wird vom unabhängigen Kontrolllauf mit Code 1 erkannt. Das illustriert, warum der neue Hebel nicht die triviale Unmöglichkeit einer breitenunabhängigen Paarbelegung ist, sondern die tatsächliche aktive Schlüsselmaske verwendet. Bei den κ₀=8/9-Orbiten wird ebenfalls die komplette Dreiermenge unabhängig verglichen. Keine Zufallsprüfung.

## 3. Relationsträger bei κ₀=10 bzw. 9

**Hergeleitet.** Ist g=κ−1, hat die einzige Gruppenrelation Gewicht m≥9. Die formale Orientierungsauswertung aus SAT §2 gilt unverändert bis auf die Gesamtzahl κ. Auf ihrem Träger werden alle linken Fano-Linienmultimengen (mindestens sechs Linien nach D) und alle überlebenden sechs Farborientierungen gesammelt; der formale Rohkreuzrang modulo den reinen Endpunkten muss volle Trägergröße sein. Alle außerhalb des Trägers liegenden orientierten Ω werden ergänzt (bei κ=10 m=9 genau eine; bei m=10 und bei κ=9 keine). Quotientiere die formalen Koeffizientensymbole nach den Gruppenrelationsgleichungen, alle linearen Kernteilräume des Koeffizientenquotienten. Der Rohraumlift wird wie in SAT vollständig durch Funktionale auf dem Kern der formalen Bildabbildung erfasst; k=1 geht ausdrücklich mit allen solchen Funktionalen ein, nicht als k=0. Invariant geprüft werden Gruppentupelrang κ−1, b−j∈[κ−1,10], rohe f_j-Bilanz, f₁, direkte Punkttensoren, K4. Der Paar-Rang liegt zwischen g−Σ(b_c−v_c) und g (außerdem ≤10−Σ(b_c−v_c)); **es wird nicht mehr die Sättigungsgleichheit (2) aus SAT verlangt**. Die farbweisen beobachteten Überschüsse können den gesamten Überschuss nicht übersteigen, also ≤1 insgesamt im Register.

**Nachgerechnet.** Erste Orientierungsauswertung wie SAT (`relations.cpp`: 1 698 bzw. 20 082 orientierte Trägerfälle; 6 bzw. 36 volle Rohkreuzränge). Bis auf gemeinsame GL₃- und Farbpermutation: bei κ=10 insgesamt 14 erweiterte Orientierungsmodelle; bei κ=9 eines. `relation10.py`, `relation9.py` ergeben:

| κ | k | j | sortierte b_c | d=dim N_in | Anzahl |
|---:|---:|---:|---|---:|---:|
|10|0|11|(6,7,7)|4|12|
|10|1|11|(6,7,7)|4|12|
|10|1|10|(5,7,7)|3|6|
|10|1|10|(6,6,7)|3|22|
|9|0|9|(5,6,6)|3|1|
|9|1|9|(5,6,6)|3|1|

Alle diese 54 Modelle sind rohe notwendige Datensätze, keine 69er. In allen ist **b−j=g=κ−1 und der beobachtete Farbüberschuss null**; die unabhängige Kontrolle `relation_control.py` zählt jede tatsächliche 2^κ-Gruppenrelation direkt, prüft die Endpunkt- und Kreuzränge und nachgerechnet den verschwindenden Farb-Koeffizientenpreis auf dem beobachteten Raum (siehe §4). Diese Aufzählung benutzt keine unbekannten aktiven Koeffizienten.

**Hergeleitet: κ=10, g=9 fällt.** In den 52 Modellen ist t=9, dim R_*=1, und s_*=24−b=4 oder 5. Wegen des fehlenden Einzelslotworts hat die einzige Relation in R_* vollen Slotträger. Alle Paare der Slots müssen also ein Gewicht-zwei-Wort ergeben. Dazu wäre eine Clique von mindestens vier nötig, ausgeschlossen in §2.1. Dies fällt in **jeder** der 936 κ=10-Registerzweige unabhängig von deren Farbe, einschließlich k=1. Als zusätzlicher unabhängiger Rechenweg kann man sämtliche kleinen Breite-drei/-vier-Quotienten mit einer Slotrelation und allen aktiven Schlüsseln direkt durch ein lineares System in einem gemeinsamen Quotienten testen (`qrel.cpp`, 918 Register-/Farbgrößenorbitfälle). Alle 918 maximalen Produktspannen verfehlen den Brent-Zielspann. Dieser zweite Weg ist nicht erforderlich für das Cliquenargument.

**Hergeleitet: κ=9, g=8 fällt.** In den zwei Modellen ist t=8, b=17, j=9, also s_*=7, q_*=5, dim R_*=2. Der tatsächliche Gesamtfarbüberschuss ist eins, der beobachtete null. Somit enthält J einen nichtnulligen internen Relationsvektor ausschließlich in der Zehnerfarbe, der nicht in G_in liegt. Im Slotrelationsraum R_* ist also mindestens ein nichtnulliges Wort ausschließlich auf Slots dieser Farbe unterstützt. Nach Wahl der Zeilenbasis des zweidimensionalen Relationsraums bedeutet dies, dass zwei der drei nichtnulligen Spaltentypen ausschließlich dieser Farbe angehören; die dritte Spaltenklasse trägt alle anderen Farben. Jede der drei Klassen bildet eine Clique (maximal drei Slots), jede Wahl von je einem Slot aus den drei Klassen einen zulässigen Dreierschnitt. `slots.py` sammelt die exakten Cliquen aller Größen 0–3, die drei geordneten Farbgrößen des beobachteten Typs (5,6,6), die vorgegebenen β und die Dreierschnittbedingung. Die 108 Kombinationen (36 Schlüsselorbittypen × 3 Lagevarianten der beobachteten Fünferfarbe) sind sämtlich unverträglich. Kein Quotientenrepräsentant fehlt, weil die Wahl der Relationsmatrixbasis genau die drei Nichtnull-Spaltentypen permutiert. Damit sind alle 96 κ=9-Zweige in dieser Relationslage ausgeschlossen.

## 4. Der neue Farb-Koeffizientenpreis

**Hergeleitet.** Identifiziere die Farbtypen mit d₀=(1,0), d₁=(0,1), d₂=(1,1)∈F₂². Definiere auf G die lineare Abbildung

    D((x_{c,p})) = Σ_{c,p} d_c⊗ν_{c,p} ∈ F₂²⊗N,
    ℰ(x_{c,p})=p⊗ν_{c,p}.                                    (D1)

Der Koeffizient ist eindeutig zu einem reinen Recht bestimmt, auch wenn dieses im Auswertungskern liegt (dann null). Für jedes inaktive Gruppentupel ist D(g_i)=0, weil alle drei ν gleich sind und d₀+d₁+d₂=0. Also

    dim D(J) ≤ dim J−g = 10−g = δ.                             (D2)

Insbesondere bei g=10 faktorisiert D durch die Summenabbildung nach X. Das ist eine gemeinsame lineare Bedingung über alle Farben, viel stärker als drei isolierte Rangpreise. In der projizierten Rechnung auf ℰ(X) kann die Rangdifferenz der erweiterten Abbildung (x,D(x)) gegenüber x = ℰ(s(g)) um höchstens k ansteigen: Der zusätzliche Kern gegenüber J hat Dimension k (und der lokale Projektionskern vernichtet D). Deshalb verlangt man im Bild δ+k statt δ. Für eine beobachtete Menge reiner Punkt-Rechts-Paare (p,x) wird die Bedingung durch den Rang des Kerns der gemeinsamen Abbildung x↦d_c⊗ν geprüft.

**Hergeleitet.** In allen weiterhin zu prüfenden unabhängigen Lagen wird **t=g** folgen. Dann ist ker(s|G_in) exakt der von den Inaktiven erzeugte Gruppenraum. D verschwindet auf diesem Kern; daher faktorisiert D auf dem beobachteten Inaktivrechtsspann durch die Summe. Haben wir eine zulässige Menge von fehlenden Slots E_*, so sind alle beobachteten reinen Gruppen **außerhalb** ihrer Farb-Punkt-Gruppen vollständig im Inaktivteil enthalten. Der Farbdefekt auf diesen übrigen Gruppen muss roh null sein (im Bild höchstens k). Innerhalb einer in E_* auftretenden Gruppe können wir sie großzügig ganz weglassen; das ist eine notwendige Bedingung, die keine Festlegung der konkreten neuen Rechten verlangt. Ein und dieselbe Slotbelegung muss für alle Farben passen. Auch diese lokalisierte Version (D3) ist von der Breite unabhängig und kann mit dem Scalar-Slotlemma aus §2 kombiniert werden.

**Nachgerechnet (Kontrolle).** In den 54 Modellen von §3 verschwindet D auf dem gesamten beobachteten Relationskern, mit dem unabhängigen Niederbit-Eliminator geprüft. Ein wirklicher gleichpunktiger Lokalgraph (Originalzeile 695, Schlüssel 6,21,22,148,169,213,222) hat ohne den neuen Farbpreis lokale aktive Wertkapazitäten (31,30,31,31,31,31,31). Mit (D2) bei g=10 werden daraus (30,30,0,0,0,0,31). `map-control.json` enthält das tatsächliche untere Graphmodell, `map_control.py` vergleicht den alten und neuen notwendigen aktiven Test. Dies demonstriert die Wirksamkeit des neuen Preises an einer wirklichen Zwischenlage.

## 5. κ=10, g=10: alle reinen Gruppen bereits inaktiv

**Hergeleitet.** Sättigung g=10 liefert t=10. Damit sind nach (S) alle fehlenden reinen Slotbilder voneinander unabhängig. Da kein Einzelslot-Brent-Schnitt möglich ist, muss s_*=0 sein. Also **G_in=G, X_in=X**; die zehn Inaktiven müssen sämtliche 24 reinen Punktgruppenbasiswerte erzeugen. Dies ist der neue Schluss gegenüber SAT: Dort war κ=11 entscheidend, hier ist κ=10 ohne Gruppenrelation sogar in der Gesamtabdeckung straffer.

**Hergeleitet.** Es gibt bei diesem Schluss keine getrennte freie Ergänzung von reinen Pfaden. Wir dürfen daher nicht nur den Preis (D2) auf die bereits von aktiven Labels erzwungenen unteren reinen Gruppen anwenden, sondern auch verlangen, dass jeder solcher beobachteter Wert aus den tatsächlich möglichen inaktiven Gruppenspannen kommen kann. Der maximal verfügbare Inaktivraum (alle mit U, den unteren Labelkarten und dem gemeinsamen Farbpreis einzeln kompatiblen Kandidaten in derselben Koordinate) muss

- alle bereits erzwungenen reinen Gruppewerte gruppenweise enthalten,
- pro Farbe mindestens β_c−k projected Gruppendimension, insgesamt mindestens 24−k Gruppendimension liefern,
- rechte Bildbreite 14−k erreichen,
- Gruppentupelrang mindestens 10−k erreichen.

Der Verlust auf den äußeren Gruppenspannen ist höchstens k, denn k≤1 und f₁ schließt den gleichen nichtnulligen rohen Kernelwert in zwei Farb-Punkt-Gruppen aus. Dies ist ein kräftigeres Budget als ein beliebiger Verlust 3k bei Kreuzklassen; letzterer wird weiterhin dort benutzt, wo es um Kreuztensoren modulo B^E geht. Falls k=0, muss sogar jeder beobachtete rohe Gruppenrelationsvektor im Spann der inaktiven Gruppentupel liegen (J ist ganz von ihnen erzeugt). Alle Bedingungen sind monotone Oberraumtests; man muss die zehn Kandidaten nicht wirklich auswählen, wenn bereits ihr maximaler Spann zu klein ist.

**Hergeleitet.** Der Prüfer übernimmt aus H5R §§2–3 die tatsächlichen siebenpunktigen affinen Bildkarten pro Labelrelation und Farbgruppe. Es gilt dieselbe U-Signaturanpassung. Für jeden tatsächlichen aktiven Schlüssel werden alle 32 ν in N geprüft, seine drei Bildwerte eingesetzt und die Labelkerne **am jeweiligen Punkt und gemeinsam** nachgezogen. Die dadurch erzwungenen reinen Gruppen müssen (D2) mit δ=0 erfüllen, neben den vorherigen Gruppendimensions-/Punktdirektheitsbedingungen. Ein Schlüssel ohne möglichen Wert ist bereits ein Widerspruch, selbst vor der gemeinsamen U-Wahl. Für übrige Graphen werden die möglichen gemeinsamen U-Signaturen und aktiven Werte festgehalten; in `length10.py` folgt dann die vollständige Inaktivabdeckung. Bei k=1 handelt es sich in dieser Stufe ausdrücklich um die gelockerte gemeinsame **Bild**prüfung, die den einen Rohkernel korrekt mitführt bzw. budgetiert; ein Negativresultat daraus ist zulässig. Keine k=0-Rohinjektivität für k=1 vorausgesetzt.

**Nachgerechnet.**

| κ=10, g=10 | Zweige | durch Farbpreis an unteren Graphen verworfen | durch aktiven Werttest/Abdeckung verworfen |
|---|---:|---:|---:|
| P=Q, k=0 |432|48|384|
| P≠Q, k=0 |260|260|0|
| P≠Q, k=1 |244|0|244|
| Summe |936|308|628|

`defect_direct.py` (94 Orbitfälle), `rank10.py` (16 + 72 Orbitfälle). Bei den 16 gleichpunktigen verbleibenden k=0-Orbiten gibt es pro unterem Modell bereits einen aktiven Schlüssel ohne möglichen Wert. Bei k=1 sind neben 2 000 Verwerfungen an diesem aktiven Preis und 64 am unteren Gruppenbild, 1 024 Fälle konkret zum Inaktiv-Oberraum gekommen: 48 versagen an der gruppenweisen vollständigen Abdeckung, 976 an der geforderten gesamten Bildbreite. Kein Fall hat ein Suchlimit erreicht, das zu einem Ausschluss gezählt wurde. Die expliziten Statusregister `defect-direct.jsonl`, `rank10-1-0.jsonl`, `rank10-0-1.jsonl` enthalten alle diese Zweige.

**Nachgerechnet.** Zusammen mit §3 fällt damit κ=10 vollständig, **ohne irgendeine Annahme über κ=9 oder 8**.

## 6. κ=9 und 8 bei unabhängigen Inaktiven: lokalisierter Farbpreis

**Hergeleitet.** Für κ=9,g=9 gilt s_*≥1, weil die Zehnerfarbe mehr reine Basiswerte als inaktive Ω hat. Wäre t=10, so wäre R_*=0, q_*=s_*>0; ein Einzelslotwort wäre unvermeidlich. Also t=9, dim R_*=1. Der einzige Relationsvektor hat alle Slotstellen als Träger, damit bilden die Slottypen bei s_*≥2 eine Clique im erlaubten Zweiergraphen. Folglich s_*≤3 und j=15−s_*≥12. Ist der Zweiergraph leer, ist sogar s_*=1 und j=14 notwendig. Jeder erlaubte Slottypensatz (Länge eins bis drei, genügend Slots in der Zehnerfarbe) wird explizit gesammelt. Wieder gilt t=g, also exakt die lokalisierte Version (D3).

**Hergeleitet.** Für κ=8,g=8 ist s_*≥2 (Zehnerfarbe). Der Zweiergraph ist hier leer. Aus demselben Einzelslotargument folgt dim R_*≠0; bei dim R_*=1 hätten wegen s_*≥2 mindestens zwei Slots gleiche Relationsspalten, also ein verbotenes Zweierwort. Damit t=8, dim R_*=2. Da alle Relationsspalten nichtnullig und paarweise verschieden sein müssen, ist s_*≤3, j=16−s_*≥13. Zwei Fälle:

| s_* | q_* | j | notwendige Slotmuster |
|---:|---:|---:|---|
|2|0|14|zwei Slots in der Zehnerfarbe (Wiederholung des Punktes möglich)|
|3|1|13|alle drei Nichtnullspalten des 2-Raums, also das skalare Dreierwort; mindestens zwei Slots in der Zehnerfarbe|

**Hergeleitet.** In beiden Fällen wird kein bestimmter Slotpunkt erfunden. `extra.py` sammelt alle solchen Muster, für s_*=3 mittels des tatsächlichen skalaren Dreiertests. Der gemeinsame Farbpreis (D2) ist δ=1 bzw. 2, und außerhalb der **gleichen** erlaubten Slotgruppen ist der schärfere Preis (D3) null roh bzw. k im Bild zwingend. Für jede erzwungene reine Untergruppe wird geprüft, ob wenigstens ein erlaubtes Slotmuster existiert, das sämtliche Relationsdefekte außerhalb seiner Gruppen ausschließt. Innerhalb der Slotgruppen lassen wir alle beobachteten Unterwerte vorerst weg (sicher großzügig). Dieser Test wird nach Hinzufügen der aktiven Werte erneut auf demselben gemeinsamen Gruppenraum ausgeführt, nicht nur getrennt einmal für jede Farbe.

**Nachgerechnet.** κ=9, k=0: Alle 48 Zweige werden im Bildtest mit dieser Lokalisierung ausgeschlossen (`ranklo_fast.py`); das war bei den entsprechenden k=1-Zweigen im Bild alleine nicht möglich. Deshalb wird der Roh-Lift erneut ausgeführt und diesmal verlangt, dass der Farbdefektrang **im rohen Rechtsspann** δ nicht überschreitet und auf allen Untergruppen außerhalb eines zulässigen gemeinsamen Slotmusters null ist.

**Hergeleitet. Rohe affine Hebung.** Die unteren Labelrelationen werden auf einem festen U modulo einem gemeinsamen eindimensionalen Auswertungskern modelliert. Wie in H5R §2 hat jede Basisrelation 16 affine Kernelkarten auf den sieben Punkten. Bei jedem ersten neuen unabhängigen Bildvektor wird sein Kernelbit in derselben globalen Sektion auf null normiert. Dies kann gleichzeitig über alle Farben und alle Basisrelationen geschehen (eine lineare Scherung entlang kerℰ). Bei aktiven Werten werden alle ν und alle vier rohen Kernelbitpaare (x_bit,y_bit) erlaubt, sofern ihre Beschränkung auf den gemeinsamen U anpassbar ist. Für jedes Kandidatenpaar werden im rohen Rechtsraum dieselben lokalen Labelkerne, die volle Reindirektheit, die F1-/Schnittbedingungen und der neue rohe lokalisierte Preis geprüft. Für einen Ausschluss genügt ein Schlüssel, bei dem **kein** möglicher roher Kandidat passt. Ein positives Ergebnis hier erlaubt weiterhin getrennte aktive Wahlen; es wird nicht als vollständiger Lift behauptet.

**Nachgerechnet.** `rawlofast.py` zeigt, dass alle 48 κ=9-,k=1-Zweige bereits an diesem rohen notwendigen Einzelwerttest scheitern, gleichwohl bleiben vier κ=8-,k=1-Zweige zunächst zulässig. Die einzige Gruppenrelation bei κ=9 war in §3 unabhängig hiervon ausgeschlossen. Somit κ=9 vollständig leer. Bei κ=8, k=0 bleiben nach der schnellen Bildprüfung vier Zweige; `rawlo.py` testet die gesamte gemeinsame rohe Aktivwahl (bei k=0 gibt es keine Kernelbits), beide Orbittypen fallen ohne Limit (84 Rekursionsknoten). Ergebnis nach allen bisherigen Ansätzen: genau vier noch mögliche κ=8-,k=1-Zweige.

## 7. Nur vier Zweige, schließlich sechs U-Modelle

**Nachgerechnet.** Die vier übrigen Zweige aus `rawlofast-1.jsonl`:

| Originalzeile | Schlüssel |
|---:|---|
|390|3,10,16,23,34,41,52,148,190|
|407|3,10,20,27,30,37,52,246,288|
|1564|45,87,94,128,147,170,189,216,258|
|1581|45,87,94,132,174,212,245,254,287|

Jeweils die erste und zweite Zeile, bzw. dritte und vierte Zeile, bilden unter der in §1 festgehaltenen simultanen Symmetrie einen Orbit. Die beiden gewählten Vertreter haben B=(7,10,7) bzw. (10,7,7), w in der Zehnerfarbe neun, P=1,Q=2, k=1, κ₀=8. Alle neun tatsächlichen aktiven Schlüssel bleiben erhalten. Die Bilder allein sind anfangs mit dem Farbpreis verträglich; die Herkunft des letzten rohen Kernelbits ist daher entscheidend.

### 7.1 Normierung des ganzen gemeinsamen Fünferbilds

**Hergeleitet.** In den letzten Zweigen wird nicht nur ein lokales U je Rechtskarte gewählt. Mit H5R §3 sei C=⟨γ,z'γ⟩ von Dimension zwei im Koeffizientenraum N=F₂⁵, N=C⊕N₀. U projiziert voll nach A⊗N₀; U_C=U∩(A⊗C) hat Dimension 13−9=4. Für den gewählten U_C sind die drei Lift-Signaturen je äußerer Koeffizientenrichtung ein Element des gemeinsamen linearen Lösungsraums S_L, der durch alle UC2-/KM-Gleichungen beschrieben wird. UC1 und UC3 sowie der F-Rangpreis bleiben wie H5R in Kraft. Eine Änderung der äußeren Koeffizientenbasis η↦η+c, c∈C, ändert die Signatur um p↦[p⊗c] (die Scherungsbasis). Modulo dieses Scherungsraums ist ein U durch eine lineare Abbildung des dreidimensionalen N/C in den Signaturquotienten bestimmt. GL(N/C) identifiziert je zwei Abbildungen mit demselben Bild (Basiswahl von Kern und einem Komplement). Damit genügt es, sämtliche Bildteilräume des Signaturquotienten der Dimension 0 bis 3 aufzulisten und je eine Basis in die ersten äußeren Koordinaten zu setzen; Scherungsanteile können auf allen drei äußeren Basisrichtungen zugleich abgezogen werden. Die so gewählten U sind global kanonische Vertreter **vor** der Aufzählung der lokalen Rechte. C und alle aktiven Fehlerwerte bleiben fest. Dies ist ein legitimer gleichzeitiger Basiswechsel auf dem gesamten N, nicht ein je Farbe neu gewählter U.

**Hergeleitet.** Der Code `u8.py` erzeugt diese Vertreter mit der aus H5R/`plane.py` übernommenen Signaturbasis, prüft zusätzlich die notwendige Inaktivbildbreite ≥12 (j≥13,k=1) und den bisherigen maximalen gemeinsamen Normalen-/Bild-Brent-Test. Die lokale Labelgraphaufzählung nach Fixierung von U erfolgt anschließend *ohne* die sonst verwendete zusätzliche Außenbasisnormierung einer Farbe; das würde nach der globalen U-Wahl nicht mehr ohne Stabilisatorbeweis zulässig sein. Jetzt müssen alle Bildwerte tatsächlich im selben fixierten U liegen.

**Nachgerechnet.** Je Orbit werden 35 988 U-Signaturmodelle überprüft. Die Inaktivbreite verwirft 15 083, der maximal gelockerte gemeinsame Test unter anderem 5 554 am jeweiligen Y-Lift, 10 416 an aktiven Paarwerten, 2 943 am Bild-Brent-Spann und 1 711 an der Normalenabdeckung; dazu 246 am reinen Rechtsspann. Übrig 35 U-Modelle je Orbit (70 insgesamt; `u8-models.jsonl`). Alle Quotientensignaturformen mit Rang 0–3 werden behandelt, kein Freiheitslimit. Prüfung der U nach H5R §3 in beiden Fano-Punktlagen, mit den tatsächlichen neun aktiven Schlüsseln. Die kleine Zahl 35 meint die nach allen genannten notwendigen Bildbedingungen erhaltenen Vertreter.

### 7.2 Tatsächlicher gemeinsamer Roh-Lift auf diesen U

**Hergeleitet.** Zu jedem der 70 U werden zunächst die lokalen affinen Bildkarten unter der Bedingung v_p∈U direkt erzeugt; auch die Summen aller Basisrelationen müssen im betreffenden U liegen. Keine Außenkoordinaten einer Farbe werden hier weiter normiert. Anschließend wie in §6 alle affinen 16-Kernelkarten pro Basisrelation, mit nur einer gemeinsamen Rohsektion. Für die aktiven Schlüssel wird die wirkliche KV-Form eingesetzt, nur Kandidaten x,y mit Bild in diesem U zugelassen, und alle möglichen rohen Kernelbits wie zuvor. Der lokalisierte Farbpreis (D3) gilt weiterhin für dieselbe Slotbelegung und dieselbe rohe Gruppenwahl.

**Hergeleitet.** Eine zusätzliche, großzügige Inaktiv-Oberraumkontrolle wurde mitgeführt (`inact8.py`): Nach einer beobachteten reinen Gruppenspanne Q_g und einer möglichen Slotbelegung mit s_g fehlenden reinen Dimensionen gibt es im tatsächlich beobachteten Raum eine Untergruppe Q'_g⊂Q_g von Kodimension höchstens s_g, die zu den Inaktiven gehört. Alle solche Unterräume werden enumeriert. Auf ihren Rechtswerten muss D exakt faktorisieren (t=g=8). Für jeden potentiellen inaktiven Ω mit tatsächlichen binären Bildkoeffizienten ν und den vier Rohkernelbits wird notwendigerweise verlangt, dass seine zwei rechten Werte zu diesem selben partiellen linearen D passen und die reinen Gruppenpreise/F1 nicht verletzen. Der maximal verfügbare Spann muss dann Q'_g gruppenweise, die unteren b_c≥β_c−s_c, den rohen Rechtsspann j≥14−(s_*−2) sowie den Gruppentupelrang acht decken. Diese Bedingung ist nur ein sicherer Oberraumtest, keine vollständige Auswahl der acht Inaktiven; jedes LIMIT bleibt als Kandidat behandelt. Sie führt hier nicht den letzten Ausschluss, sondern wird beim verbleibenden lokalen Test zur Kontrolle eingesetzt.

**Nachgerechnet.** `u8raw.py` prüft alle 70 U einzeln. Bei 64 ist kein gemeinsamer notwendiger lokaler Graph mit aktiven Einzelwerten übrig (in der Tat ist dort die lokale Bildgraphkombination schon leer); genau drei U je Orbit bestehen den gelockerten Test. Die sechs Modelle sind in `u8raw.jsonl` und alle 70 Prüfentscheidungen in `u8raw-tested.jsonl` enthalten. Keine Limitzeile.

**Hergeleitet.** Bei den sechs verbliebenen U wird **nicht** mehr nur je Schlüssel separat ein möglicher roher Wert verlangt. In `u8joint.py` werden die neun tatsächlichen Ω nacheinander in einen gemeinsamen rohen Punkt-Label-Graphen eingefügt. Nach jeder Einfügung gelten sämtliche Rohgruppen-, Punkt-, Labelkern- und Farb-Defekt-/Slotbedingungen auf dem so gewachsenen Modell. Die neue gemeinsame Rohsektion wird beim ersten unabhängigen Bildvektor auch in der aktiven Suche auf null normiert: Nach bisherigen Bildwerten kann eine lineare Scherung U→kerℰ, die alle bisherigen Bilder festlässt, das Kernelbit des neuen Basisvektors frei wählen, ohne irgendeine bereits geprüfte rohe Relation zu ändern. Taucht beim selben aktiven Ω ein zweiter neuer unabhängiger Bildvektor auf, kann auch sein Bit auf null gesetzt werden; bei abhängigen Werten werden beide Bits behalten. Dies ist eine erneute **global gültige** Eichung, kein unabhängiger Farb- oder Schlüsselwechsel. Zu jedem Zustand wird der Schlüssel mit den wenigsten noch erlaubten Werten als nächster gewählt; alle erlaubten Wahlen werden verfolgt, außer bei ausdrücklich offenem LIMIT. Die Inaktiv-Oberraumprüfung ist ebenfalls verfügbar, jedoch liegt der letzte Widerspruch bereits im gemeinsamen aktiven Roh-Lift.

**Nachgerechnet.** Bei den sechs U ergibt die gesamte rohe gemeinsame Aktivsuche keine Wahl; nach 326 Rekursionsknoten, 1 054 Verwerfungen an der gemeinsamen reinen Tensor-Direktheit, 1 460 am rohen Preis und 128 solchen Zuständen ohne einen aktiven Folgewert ist der Rest leer. Kein Suchlimit. `u8joint-tested.jsonl` führt **alle sechs** U auf, jeweils `out`. Damit fallen die vier letzten Schlüsselzweige (390, 407, 1564, 1581). Solange die Gegenlesung nicht erfolgt ist, ist dies eine Herleitung unter den übernommenen Eingängen, kein neuer Lean-Eintrag.

## 8. Endabgleich, Übertragbarkeit und Prüfer

**Nachgerechnet.** Der Endabgleich `final_night.py` kontrolliert die Originalzweige gegen sämtliche expliziten Ergebnisregister, jede offengebliebene Symbolrelation W ist aus tatsächlichen Schlüsseln neu berechnet. Insbesondere vergleicht er die vollständige Menge der 70 U gegen das erste Prüfregister, die sechs daraus verbleibenden gegen die zweite gemeinsame Prüfung. Es werden keine Zeilen über eine bloße Anzahl oder infolge einer nicht durchlaufenen Schleife entfernt. Endtafel:

| Eingang | κ₀=10 | κ₀=9 | κ₀=8 | Rest |
|---|---:|---:|---:|---:|
| u=0, P=Q, k=0 |432|0|0|0|
| u=0, P≠Q, k=0 |260|48|4|0|
| u=0, P≠Q, k=1 |244|48|4|0|
| Gesamt |936|96|8|**0**|

`ref/final-night.jsonl` ist leer. Unter den bezeichneten Eingängen ist daher das gesamte Endregister aus SAT (280 Masken, 1 040 Zweige) leer. Zusammengenommen mit SAT und H5R: Von den 1 265 ursprünglichen nichtbinären H5-Masken bei θ=2 wurden in H5R 298, in SAT weitere 687 und jetzt die letzten 280 verworfen. Keine Aussage über die übrigen H5-, H4-, H6-Zweige oder die vollständige R₂(14)-Kette ohne Prüfung der entsprechenden Vorberichte. Die Gegenlesung muss insbesondere die neuen Slotgleichheiten, den D-Farbpreis im rohen und projizierten Raum, die normierten U-Signaturen und den rohen Kernel-Lift kontrollieren.

**Vermutet (Übertrag zu m=15, kein neuer Angriff).** In Varianten, in denen eine reine Gruppenbasis B der Dimension β und W=X vorliegen, ersetzt β−m die 10 in sämtlichen Sättigungs- und Farbpreisformeln. Der entscheidende erste Test sollte je Schlüsselregister die Menge der skalaren Slotträger der Gewichte eins, zwei und gegebenenfalls drei bestimmen. Wenn auch dort der Einzelslot ausgeschlossen wird, bringt eine volle Inaktivrelation unmittelbar die ganze reine Basis in den Inaktivspan; wenn der Zweiergraph klein ist, kann schon der Slotcode die Restbreiten stark verkleinern. Der Farbpreis D|J ≤ β−m−g und seine lokalisierte Version machen dann die aktive Wertwahl in den verschiedenen m einheitlich. Insbesondere bei κ nahe β−m ist kein erneuter vollständiger Suchlauf über alle 42 linken Matrizen notwendig, bevor diese günstigeren Tests ausgeführt sind. Für m=15 müssen die Paket-/Labelgleichungen des dortigen Profils jeweils neu bestimmt werden. Ein solcher Transfer ist hier nicht als Rangabschluss beansprucht.

**Nachgerechnet. Prüfer.** ZIP mit POSIX-`run.sh`, allen benutzten Programmen und Referenzen. Frischer temporärer Arbeitsordner, kein Netz, kein Lean, nur Python 3/C++17, cmp und sha256sum. Geerbte Hilfsprogramme aus den vorherigen Dot-Berichten, keine fremden Berichtstexte. Sämtliche Eingangsdateien sind durch SHA256 festgehalten. Der Lauf erzeugt sämtliche entscheidenden Zwischen- und Endregister neu und vergleicht diese am Ende mit den Referenzen. Vollständiges Replay bei `PYTHONSAFEPATH=1 sh run.sh`; **386,62 Sekunden (6 min 27 s), Rückgabecode 0**, sämtliche Referenzen bytegleich, einschließlich des unabhängigen 918er-Quotientenlaufs (`ref/replay.time`, `ref/replay.out`).

**Nachgerechnet. Gegenproben und unabhängige Rechnung.** (1) unabhängige Scalaraufzählung (alle nativen Bitmuster statt Lösungsraum-Elimination; Produktblock-Einträge direkt multipliziert), alle 206 Orbiten mit exakter Gleichheit der Einzel-, Zweier- und Dreiermengen. (2) Absichtliche Wegnahme der Labelgleichungen wird erkannt und liefert Fehlercode 1; der Gesamtlauf verlangt diesen Fehlercode und den Referenzmarker. (3) Explizite zweite rohe Rechnung zu allen 54 erhaltenen Relationsmodellen, sämtliche 2^κ gruppierten Teilmengen geprüft, voller Kreuzrang und D-Faktorisierung. (4) Tatsächlicher unterer Graph #695: alte aktive Kapazität gegen neuen Farbpreis, vier Schlüssel verlieren alle Werte. (5) Zusätzlicher unabhängiger gemeinsamer Breite-drei/-vier-Quotiententest für die 918 κ=10-Relationsträgerfälle; alle scheitern bereits am maximalen Brent-Spann. Die Hauptkette hängt nicht davon ab (Scalar-Cliquenpreis genügt). Keine Faktorliste eines 69ers gefunden; sämtliche Ausschlüsse stehen unter den konkreten Eingängen.

**Abschluss des Nachtauftrags.** Nicht nur neue lokale Bedingungen, sondern alle 1 040 beauftragten Restzweige entfernt. Kein weiteres Profil angegriffen. Eine Gegenlesung der kombinierten H5-Kette und insbesondere des neuen gemeinsamen Farbpreises hat Vorrang vor einer Gesamt-Statusbehauptung für m=14.
