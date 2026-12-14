Außerhalb der Stufen, ungeprüft, kein Status.

# 525 bei Länge 38: Sternprofile und Werkzeugzuordnung für die nächste Beweisstufe

**[hergeleitet] Ergebnis des Vorbereitungsauftrags.** Unter Yangs Gleichung (1), der Sternabschätzung mit Zusatz δ und den elementaren Dimensionsgrenzen gibt es genau 82 numerische Profile (ρ,l,h,δ). Davon haben 25 einen erzwungenen eindimensionalen gemeinsamen Kern D; die übrigen 57 haben D=0. Die 82 sind nur eine vollständige Liste der durch diese Abschätzungen nicht ausgeschlossenen Zahlenkombinationen, keine Behauptung ihrer Realisierbarkeit. Die Werkzeugzuordnung steht in §3. Entsprechend der Abbruchregel werden keine Profile ausgeschlossen, keine neuen Ausschlusssätze bewiesen und keine Verfahren gesucht.

**[übernommen] Lesestand.** `Justus42/matmul-rank-n2m`, `main`, fixiert auf Commit [`d9b2a42100481e975e87a0d57c6a2b60f4c16ca3`](https://github.com/Justus42/matmul-rank-n2m/commit/d9b2a42100481e975e87a0d57c6a2b60f4c16ca3), Abruf am 14.12.2026. Gelesen: [`erkundung/n2n/chatgpt-525-gemeinsamer-kern.md`](https://github.com/Justus42/matmul-rank-n2m/blob/d9b2a42100481e975e87a0d57c6a2b60f4c16ca3/erkundung/n2n/chatgpt-525-gemeinsamer-kern.md) (§2), [`erkundung/n2n/chatgpt-allgemeiner-gemeinsamer-kern.md`](https://github.com/Justus42/matmul-rank-n2m/blob/d9b2a42100481e975e87a0d57c6a2b60f4c16ca3/erkundung/n2n/chatgpt-allgemeiner-gemeinsamer-kern.md) (§§1–2), [`erkundung/n2n/chatgpt-rechteck-dreierkette.md`](https://github.com/Justus42/matmul-rank-n2m/blob/d9b2a42100481e975e87a0d57c6a2b60f4c16ca3/erkundung/n2n/chatgpt-rechteck-dreierkette.md) (§§1–3 und Schluss), [`erkundung/claude-425-teilsymmetrien.md`](https://github.com/Justus42/matmul-rank-n2m/blob/d9b2a42100481e975e87a0d57c6a2b60f4c16ca3/erkundung/claude-425-teilsymmetrien.md) (§§1–7, insbesondere Lemma 2.1, Satz Z und Schritte A1–A4, B1–B7, C1–C6). Yang, [arXiv:2609.14393v3](https://arxiv.org/html/2609.14393v3), Satz 2, §4, Lemma 10, Gleichungen (1) und (2), Lemma 11, Abruf 14.12.2026. Der Status der 38er-Untergrenze und der 425-Werkzeuge wird wie in der Aufgabenstellung übernommen, nicht neu formal geprüft.

## 1. Profilrechnung bei r=38

**[übernommen] Normalform.** Über F=K(z) seien X=Y=F^5 (verschiedene äußere Räume), p=(1,z), v=(-z,1)^T, a(x)_t=α_t(xp), b(y)_t=β_t(vy^T), W(c)=Σ_t c_t C_t und Ψ(x,y)=a(x)⊙b(y). Die starke Normalisierung (SN) gilt am generischen inneren Punkt, auch über dem algebraischen Abschluss. W ist surjektiv auf F^{5×5}; Ψ(X,Y) liegt in ker W. Wähle einen generischen Basispunkt x₀ mit allen a(x₀)_t≠0, setze U=Y, J=Ψ(x₀,Y), Q=ker W/J. Für eine Ergänzung x₁,…,x₄ zu einer Basis von X seien Fᵢ(y)=Ψ(xᵢ,y) mod J, L(u)=ΣᵢFᵢ(uᵢ) und H(C)ᵢ=ΣⱼFⱼ(cᵢⱼ) für alternierende C (Nulldiagonale auch in Charakteristik 2). Schreibe l=rk L, h=rk H und ρ=maxₓ rk Fₓ, mit Fₓ(y)=Ψ(x,y) mod J. Wähle F₁ von maximalem Rang, vorzugsweise in generischer Richtung, und setze N=ker F₁, D=∩ᵢ ker Fᵢ, δ=dim Σ_{j=2}^4 Fⱼ(N). Das δ wird in Q selbst gemessen, nicht modulo im F₁. Die Wahl der generischen Richtung ist für einen späteren Einsatz der Sätze A/B relevant: eine beliebige spezielle Richtung maximalen Rangs muss nicht denselben δ-Wert wie eine generische haben.

**[hergeleitet] Neue Dimensionen.** Bei r=38 gilt

$$
\dim\ker W=38-25=13,\qquad \dim J=5,\qquad \dim Q=8,
\qquad \dim P=5+l,
$$

mit P=span Ψ(X,Y). Aus der alten Rechnung (n=5, r=37) darf man also weder l≤7 noch h−l≤8 übernehmen. Yangs Gl. (1) gibt jetzt

$$
4\cdot5+h\le l+4\cdot8,\qquad \boxed{h-l\le12}.\tag{1}
$$

**[übernommen / hergeleitet] Stern.** Die Sternprojektion liefert wie in §1.3 der Quadrat-Datei exakt 3ρ+δ Dimensionen im Sternbild. Der alternierende Rest aus drei Komponenten hat nach Yang Lemma 11 Rang mindestens l−ρ. Damit

$$
\boxed{h-l\ge2\rho+\delta}.\tag{2}
$$

Die Nebenbedingungen sind 4≤ρ≤5 (Lemma 14 und dim U=5), ρ≤l≤8, δ≥0 und δ≤3 dim N=3(5−ρ), da drei Bilder von N summiert werden. Außerdem gelten h≤min(4l,30), h≥ceil(3l/2) (Lemma 11); diese verändern die folgende Liste nicht. Auch die grobe Bedingung δ≤l ist automatisch. Für jede Zeile wird nur arithmetische Zulässigkeit behauptet; keine Familie von Fᵢ wird konstruiert.

**[hergeleitet] Kerndimensionen.** Die verlangte Untergrenze dim D≥max(0,dim N−2δ) gilt hier unmittelbar: Für ρ=5 ist N=0; für ρ=4 ist dim N=1, und bei δ=0 ist D=N. Für δ>0 ist in diesem Fall sogar D=0, da wenigstens eine Einschränkung Fⱼ|N nichtnull ist. Die allgemeine elementare Schätzung aus drei Einschränkungen wäre dim D≥dim N−3δ (nicht automatisch −2δ wie bei drei Fᵢ im 425-Format); hier sind beide nichtnegativ abgeschnittenen Grenzen identisch. Wir übernehmen daher keinen unbewiesenen allgemeinen −2δ-Satz für vier Fᵢ. In allen Zeilen ist die verlangte Untergrenze bereits der exakte Wert von dim D.

**[hergeleitet] Vollständige Parametrisierung.** Aus (1)–(2) und den Nebenbedingungen folgt exakt die folgende Liste von Zahlenintervallen:

| Gruppe | ρ | l | δ | h (alle ganzen Zahlen im Intervall) | dim N | dim D | Anzahl |
|---|---:|---|---:|---|---:|---:|---:|
| Q | 4 | 4,…,8 | 0 | l+8,…,l+12 | 1 | 1 | 25 |
| T1 | 4 | 4,…,8 | 1 | l+9,…,l+12 | 1 | 0 | 20 |
| T2 | 4 | 4,…,8 | 2 | l+10,…,l+12 | 1 | 0 | 15 |
| T3 | 4 | 4,…,8 | 3 | l+11,…,l+12 | 1 | 0 | 10 |
| V | 5 | 5,…,8 | 0 | l+10,…,l+12 | 0 | 0 | 12 |
| Gesamt | | | | | | | 82 |

**[hergeleitet] Vollständigkeitskontrolle.** Für ρ=4 gibt das Budget allein δ≤4; δ=4 ist aber definitionsgemäß unmöglich, weil N eindimensional ist und nur drei Bilder beitragen. Ohne diese elementare Dimensionsbedingung gäbe es fünf zusätzliche formale Zahlentupel mit h=l+12, δ=4. Für ρ=5 ist N=0 und daher δ=0, obwohl (1)–(2) allein δ≤2 zuließen. Umgekehrt erfüllen alle 82 aufgelisteten Tupel die genannten numerischen Ungleichungen. Für ρ=4 ist h−l mindestens 8+δ, höchstens 12; 5·(5+4+3+2)=70 Zeilen. Für ρ=5 bleiben 4·3=12. Alle Grenzen sind ganzzahlige Dimensionsgrenzen und charakteristikunabhängig.

## 2. Vollständige Einzeltabelle

**[hergeleitet]** Jede Zeile benennt genau ein Tupel; die letzte Spalte verweist auf die Werkzeugzuordnung in §3. Die Spalte D_min ist max(0,dim N−2δ), die Spalte D der in §1 bestimmte exakte Wert. Keine Zeile wird als ausgeschlossen markiert. Die Nummern sind nur lokale Arbeits-IDs, keine Repo-Stufen.

| ID | ρ | l | h | δ | dim N | D_min | dim D | dim P | Werkzeuggruppe |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 525-38-01 | 4 | 4 | 12 | 0 | 1 | 1 | 1 | 9 | Q |
| 525-38-02 | 4 | 4 | 13 | 0 | 1 | 1 | 1 | 9 | Q |
| 525-38-03 | 4 | 4 | 14 | 0 | 1 | 1 | 1 | 9 | Q |
| 525-38-04 | 4 | 4 | 15 | 0 | 1 | 1 | 1 | 9 | Q |
| 525-38-05 | 4 | 4 | 16 | 0 | 1 | 1 | 1 | 9 | Q |
| 525-38-06 | 4 | 4 | 13 | 1 | 1 | 0 | 0 | 9 | T1 |
| 525-38-07 | 4 | 4 | 14 | 1 | 1 | 0 | 0 | 9 | T1 |
| 525-38-08 | 4 | 4 | 15 | 1 | 1 | 0 | 0 | 9 | T1 |
| 525-38-09 | 4 | 4 | 16 | 1 | 1 | 0 | 0 | 9 | T1 |
| 525-38-10 | 4 | 4 | 14 | 2 | 1 | 0 | 0 | 9 | T2 |
| 525-38-11 | 4 | 4 | 15 | 2 | 1 | 0 | 0 | 9 | T2 |
| 525-38-12 | 4 | 4 | 16 | 2 | 1 | 0 | 0 | 9 | T2 |
| 525-38-13 | 4 | 4 | 15 | 3 | 1 | 0 | 0 | 9 | T3 |
| 525-38-14 | 4 | 4 | 16 | 3 | 1 | 0 | 0 | 9 | T3 |
| 525-38-15 | 4 | 5 | 13 | 0 | 1 | 1 | 1 | 10 | Q |
| 525-38-16 | 4 | 5 | 14 | 0 | 1 | 1 | 1 | 10 | Q |
| 525-38-17 | 4 | 5 | 15 | 0 | 1 | 1 | 1 | 10 | Q |
| 525-38-18 | 4 | 5 | 16 | 0 | 1 | 1 | 1 | 10 | Q |
| 525-38-19 | 4 | 5 | 17 | 0 | 1 | 1 | 1 | 10 | Q |
| 525-38-20 | 4 | 5 | 14 | 1 | 1 | 0 | 0 | 10 | T1 |
| 525-38-21 | 4 | 5 | 15 | 1 | 1 | 0 | 0 | 10 | T1 |
| 525-38-22 | 4 | 5 | 16 | 1 | 1 | 0 | 0 | 10 | T1 |
| 525-38-23 | 4 | 5 | 17 | 1 | 1 | 0 | 0 | 10 | T1 |
| 525-38-24 | 4 | 5 | 15 | 2 | 1 | 0 | 0 | 10 | T2 |
| 525-38-25 | 4 | 5 | 16 | 2 | 1 | 0 | 0 | 10 | T2 |
| 525-38-26 | 4 | 5 | 17 | 2 | 1 | 0 | 0 | 10 | T2 |
| 525-38-27 | 4 | 5 | 16 | 3 | 1 | 0 | 0 | 10 | T3 |
| 525-38-28 | 4 | 5 | 17 | 3 | 1 | 0 | 0 | 10 | T3 |
| 525-38-29 | 4 | 6 | 14 | 0 | 1 | 1 | 1 | 11 | Q |
| 525-38-30 | 4 | 6 | 15 | 0 | 1 | 1 | 1 | 11 | Q |
| 525-38-31 | 4 | 6 | 16 | 0 | 1 | 1 | 1 | 11 | Q |
| 525-38-32 | 4 | 6 | 17 | 0 | 1 | 1 | 1 | 11 | Q |
| 525-38-33 | 4 | 6 | 18 | 0 | 1 | 1 | 1 | 11 | Q |
| 525-38-34 | 4 | 6 | 15 | 1 | 1 | 0 | 0 | 11 | T1 |
| 525-38-35 | 4 | 6 | 16 | 1 | 1 | 0 | 0 | 11 | T1 |
| 525-38-36 | 4 | 6 | 17 | 1 | 1 | 0 | 0 | 11 | T1 |
| 525-38-37 | 4 | 6 | 18 | 1 | 1 | 0 | 0 | 11 | T1 |
| 525-38-38 | 4 | 6 | 16 | 2 | 1 | 0 | 0 | 11 | T2 |
| 525-38-39 | 4 | 6 | 17 | 2 | 1 | 0 | 0 | 11 | T2 |
| 525-38-40 | 4 | 6 | 18 | 2 | 1 | 0 | 0 | 11 | T2 |
| 525-38-41 | 4 | 6 | 17 | 3 | 1 | 0 | 0 | 11 | T3 |
| 525-38-42 | 4 | 6 | 18 | 3 | 1 | 0 | 0 | 11 | T3 |
| 525-38-43 | 4 | 7 | 15 | 0 | 1 | 1 | 1 | 12 | Q |
| 525-38-44 | 4 | 7 | 16 | 0 | 1 | 1 | 1 | 12 | Q |
| 525-38-45 | 4 | 7 | 17 | 0 | 1 | 1 | 1 | 12 | Q |
| 525-38-46 | 4 | 7 | 18 | 0 | 1 | 1 | 1 | 12 | Q |
| 525-38-47 | 4 | 7 | 19 | 0 | 1 | 1 | 1 | 12 | Q |
| 525-38-48 | 4 | 7 | 16 | 1 | 1 | 0 | 0 | 12 | T1 |
| 525-38-49 | 4 | 7 | 17 | 1 | 1 | 0 | 0 | 12 | T1 |
| 525-38-50 | 4 | 7 | 18 | 1 | 1 | 0 | 0 | 12 | T1 |
| 525-38-51 | 4 | 7 | 19 | 1 | 1 | 0 | 0 | 12 | T1 |
| 525-38-52 | 4 | 7 | 17 | 2 | 1 | 0 | 0 | 12 | T2 |
| 525-38-53 | 4 | 7 | 18 | 2 | 1 | 0 | 0 | 12 | T2 |
| 525-38-54 | 4 | 7 | 19 | 2 | 1 | 0 | 0 | 12 | T2 |
| 525-38-55 | 4 | 7 | 18 | 3 | 1 | 0 | 0 | 12 | T3 |
| 525-38-56 | 4 | 7 | 19 | 3 | 1 | 0 | 0 | 12 | T3 |
| 525-38-57 | 4 | 8 | 16 | 0 | 1 | 1 | 1 | 13 | Q |
| 525-38-58 | 4 | 8 | 17 | 0 | 1 | 1 | 1 | 13 | Q |
| 525-38-59 | 4 | 8 | 18 | 0 | 1 | 1 | 1 | 13 | Q |
| 525-38-60 | 4 | 8 | 19 | 0 | 1 | 1 | 1 | 13 | Q |
| 525-38-61 | 4 | 8 | 20 | 0 | 1 | 1 | 1 | 13 | Q |
| 525-38-62 | 4 | 8 | 17 | 1 | 1 | 0 | 0 | 13 | T1 |
| 525-38-63 | 4 | 8 | 18 | 1 | 1 | 0 | 0 | 13 | T1 |
| 525-38-64 | 4 | 8 | 19 | 1 | 1 | 0 | 0 | 13 | T1 |
| 525-38-65 | 4 | 8 | 20 | 1 | 1 | 0 | 0 | 13 | T1 |
| 525-38-66 | 4 | 8 | 18 | 2 | 1 | 0 | 0 | 13 | T2 |
| 525-38-67 | 4 | 8 | 19 | 2 | 1 | 0 | 0 | 13 | T2 |
| 525-38-68 | 4 | 8 | 20 | 2 | 1 | 0 | 0 | 13 | T2 |
| 525-38-69 | 4 | 8 | 19 | 3 | 1 | 0 | 0 | 13 | T3 |
| 525-38-70 | 4 | 8 | 20 | 3 | 1 | 0 | 0 | 13 | T3 |
| 525-38-71 | 5 | 5 | 15 | 0 | 0 | 0 | 0 | 10 | V |
| 525-38-72 | 5 | 5 | 16 | 0 | 0 | 0 | 0 | 10 | V |
| 525-38-73 | 5 | 5 | 17 | 0 | 0 | 0 | 0 | 10 | V |
| 525-38-74 | 5 | 6 | 16 | 0 | 0 | 0 | 0 | 11 | V |
| 525-38-75 | 5 | 6 | 17 | 0 | 0 | 0 | 0 | 11 | V |
| 525-38-76 | 5 | 6 | 18 | 0 | 0 | 0 | 0 | 11 | V |
| 525-38-77 | 5 | 7 | 17 | 0 | 0 | 0 | 0 | 12 | V |
| 525-38-78 | 5 | 7 | 18 | 0 | 0 | 0 | 0 | 12 | V |
| 525-38-79 | 5 | 7 | 19 | 0 | 0 | 0 | 0 | 12 | V |
| 525-38-80 | 5 | 8 | 18 | 0 | 0 | 0 | 0 | 13 | V |
| 525-38-81 | 5 | 8 | 19 | 0 | 0 | 0 | 0 | 13 | V |
| 525-38-82 | 5 | 8 | 20 | 0 | 0 | 0 | 0 | 13 | V |

## 3. Werkzeugzuordnung (nur Vorbereitung, keine Ausführung der Ausschlüsse)

**[übernommen] Quadrikenschluss (QS).** Die Quadrat-Datei §2.2–2.4 und die Rechteck-Datei §3.1 liefern für einen nichtnull gemeinsamen Kernvektor y_D den Multiplikator μ=b(y_D)/a(x₀), die Einbettung E:X→Y und die polare Rückkehridentität. Satz QS in der 425-Datei §1 formuliert die Konsequenz als Injektivität der Abbildung Sym²X→P, xx'↦μ⊙a(x)⊙a(x'). Die Aussage ist nicht auf n=4 oder Charakteristik ≠2 beschränkt. Im Quadrat hat E bei Existenz vollen Rang und ist ein Isomorphismus; die Quadrikenrechnung benutzt die ursprünglichen konstanten Faktoren über K(z).

**[hergeleitet] Gruppe Q (25 Profile).** Primärwerkzeug: (QS) bzw. der Quadrikenschluss der Quadrat-Datei, weil dim D=1. Die Eingangsbedingungen für diesen Weg sind in der Gruppe vorhanden; die für die spätere Prüfung relevanten Zahlen sind dim Sym²X=15, dim P=5+l∈{9,10,11,12,13} und dim ker W=13. Hier wird der Ausschluss nicht ausgeführt. Satz C kann für diese Gruppe nicht als 425-Satz zitiert werden: dort ist dim X=4, dim Sym²X=10, dim Y=5 und dim P=11; es gibt genau eine zusätzliche Y-Richtung außerhalb EX. Bei n=m=5 und einem E von Rang 5 gilt EX=Y, sodass Schritt C2 (Wahl von y' außerhalb EX) keine Voraussetzung mehr hat. Die Identifikation Q≅Sym²(X/Fx₀) und die C4–C6-Koszul-Rechnung mit drei Variablen sind daher nicht unverändert übertragbar. Auch l=6 allein stellt die alten Voraussetzungen nicht wieder her.

**[übernommen / hergeleitet] Dreierkette: genaue Schwelle.** Die Rechteck-Datei §3.2 beginnt ausdrücklich mit m>n und s=dim D=m−n+1≥2 (dort D=N). Die Verkürzung wählt s−2=m−n−1 unabhängige Produktkoordinaten, lässt einen zweidimensionalen Unterraum D' übrig und beschränkt b(Y) auf Dimension n+1. Erst dann wählt §3.2 die unabhängigen y₀,y₁ und bildet M=diag(b(y₁)/b(y₀)); §3.3 verwendet diese Nichtproportionalität zum Ausschluss von Eigenvektoren. Bei m=n=5 ist s=1, s−2=−1, und es gibt keine Basis aus zwei unabhängigen Kernvektoren. Die Formulierung »dim D≥m−n+1« reicht im Quadrat deshalb **nicht** für diesen Dreierkettenbeweis. Die allgemein verwendbare Voraussetzung für diese konkrete Verkürzung ist dim D≥max(2,m−n+1), nicht bloß dim D≥m−n+1 (durch die Wahl eines Kernteilraums mit der geforderten Dimension und geeignete Verkürzung; im Quadrat lässt sich ein Zweierkern nicht aus einem Einerkern gewinnen). Die Quelle selbst sagt im Schluss ausdrücklich, dass bei m=n der Zweierkern entfällt und stattdessen der Quadrat-Quadrikenschluss gilt. Keine der 82 Zeilen liefert dim D≥2. Die ältere 425-Dreierkette setzt zwei unabhängige Kernrichtungen voraus; auch diese Voraussetzung darf im Quadrat nicht durch die bloße Schwelle 1 ersetzt werden.

**[übernommen] Transporter und Satz Z.** Schreibe ℳ(P₂)={μ: μ⊙a(P₂)⊆b(Y)} für eine generische Ebene P₂⊆X. Lemma 2.1 der 425-Datei gibt dim ℳ(P₂)=m−ρ und dim ℳ(X)=dim D. Der Satz Z setzt n≥3 und (in der hier relevanten nichttrivialen Anwendung) m≥n−1 voraus; bei (5,5) ist diese Bereichsbedingung erfüllt. Er liefert für einen Multiplikatorraum M̂ mit M̂⊙a(X)⊆b(Y)+Fθ die Schranke dim M̂≤m−n+2=2, bzw. ≤1 ohne Zusatzrichtung. Er ist in seinem Wortlaut über dem algebraischen Abschluss anzuwenden. Die Normalisierung (SN) gilt dort. Die Schranken betreffen Multiplikatorräume, nicht einfach den Rang h oder l.

**[hergeleitet] Gruppe T1 (20 Profile): δ=1, ρ=4, D=0.** Naheliegendes Werkzeug ist Satz Z nach einer neuen Konstruktion eines ausreichend großen Raums von Teilsymmetrien. Die Satz-A-Methode ist dafür der nähere Ausgangspunkt, aber kein anwendbarer fertiger Ausschlusssatz. In A1 ist bei (4,5) die Paarung (X/P₂)×ℳ(P₂)→F eine 2×2-Form, mit rechtem Kern null. Genau diese Dimensionen werden benutzt, um eine nichtausgeartete Paarung zu erhalten und auf der projektiven Geraden P(P₂^⊥) einen projektiven Isomorphismus ξ↦ℳ(ker ξ) zu konstruieren. Jetzt hat X/P₂ Dimension 3 und ℳ(P₂) Dimension 1. Bei δ=1 liegt weiterhin eine Paarung mit rechtem Kern null vor, aber sie ist 3×1 statt 2×2. Insbesondere hat sie einen zweidimensionalen linken Kern, und P(P₂^⊥) ist eine projektive Ebene statt einer Geraden. Der A1-Schritt, der für jede Hyperebene durch P₂ einen eindimensionalen Transporter erzeugt, ist so nicht verfügbar: Der Quotient ker ξ/P₂ hat Dimension 2, nicht 1. A2 (rationale Abbildung mit generischen Geradenisomorphismen) ist deshalb nicht aus A1 gerechtfertigt. Als mögliche neue Route ist die Geometrie der ausgezeichneten Hyperebenen/Transporter zu untersuchen; erforderlich wäre ein neuer Linearitäts- oder Inzidenzsatz, der eine gemeinsame Zusatzrichtung θ und einen Raum M̂ von mindestens drei Multiplikatoren liefert. Satz Z direkt auf ℳ(P₂) mit Dimension 1 gibt lediglich 1≤2 und ist nicht ausreichend. Satz B hat zwar eine Geometrie ausgezeichneten Hyperebenen, setzt aber im Ausgangspunkt D=1 und dim ℳ(P₂)=2 voraus. Beide fehlen hier. Die B1–B2-Inzidenz könnte als Analogie für eine neue Untersuchung dienen, nicht als übernommener Beweis. Keine solche Untersuchung wird hier ausgeführt.

**[hergeleitet] Gruppen T2 und T3 (15 bzw. 10 Profile): δ=2 bzw. 3, ρ=4, D=0.** Multiplikatorraum einer generischen Ebene ist wieder eindimensional, sein Fehlerraum modulo b(Y) hat jetzt jedoch Dimension 2 oder 3. Schon die erste Voraussetzung von Satz Z (eine einzige Zusatzrichtung für alle Produkte) ist nicht gesichert. Die Schritte A1 und B1 setzen δ=1 voraus und reduzieren auf eine skalare Paarung; genau dieser Übergang scheitert. Satz B setzt zusätzlich D=1 voraus; QS, Dreierkette und Satz C brauchen ebenfalls einen nichtnull gemeinsamen Kern, den diese Gruppen nicht liefern. Mögliches Werkzeug: zunächst Fehlerraumreduktion auf eine gemeinsame Zusatzrichtung, eine neue Version von Z für mehrere Zusatzrichtungen oder eine neue gemeinsame Teilsymmetrie. Ob eines davon erreichbar ist, bleibt offen; der Wortlaut von Z trägt keine 2- oder 3-dimensionalen Fehlerräume. Für δ=3 ist der gesamte dreidimensionale Quotient X/P₂ an der Fehlerabbildung beteiligt; dies ist ein besonders von A1/B1 entfernter Fall. Keine neue Schranke für solche Fehlerabbildungen wird hier hergeleitet.

**[hergeleitet] Gruppe V (12 Profile): ρ=5, δ=0, D=0.** Hier hat ℳ(P₂) für generische P₂ Dimension m−ρ=0. Die Stern-Nullheit δ=0 ist leer, da N=0. Es gibt keinen durch diese Daten gelieferten Multiplikator für eine generische Ebene. Die A- und B-Eingänge (zweidimensionaler generischer Transporter, δ=1) sind nicht erfüllt, C und QS haben keinen gemeinsamen Kern, und die Dreierkette hat keine zwei Kernrichtungen. Satz Z bleibt als Satz gültig, erhält aber aus diesen Daten keinen nichttrivialen Multiplikatorraum. Nötig wäre ein neuer Eingang, etwa nachweisbare spezielle Ebenen mit Rangabfall oder eine andere strukturelle Bedingung aus der Schärfe bzw. dem Spielraum der Sternprojektion. Keine dieser Möglichkeiten ist bereits durch die Zahlenprofile nachgewiesen. Hier ist innerhalb der beauftragten Werkzeugliste die deutlichste offene Anschlussstelle.

## 4. Übersicht der Transferhindernisse

**[hergeleitet]** Die folgende Übersicht trennt die Gültigkeit des Werkzeugs von der Erfüllung seiner Eingänge. Alle 82 Zeilen sind über ihre Werkzeuggruppe abgedeckt.

| Werkzeug / erster relevanter Schritt | Voraussetzung in der 425- bzw. Rechteck-Vorlage | Situation 525 | Zuordnung |
|---|---|---|---|
| Quadrat-QS | D≠0; Rückkehridentität über K(z); injektives E | D=1 nur in Q; 15 Quadrikendimensionen, P höchstens 13 | Q, unmittelbar prüfbarer Ansatz, nicht ausgeführt |
| Rechteck-Dreierkette §3.2 | s≥2; s−2 Verkürzungskoordinaten; zwei unabhängige y | dim D≤1 in allen Profilen; s−2<0 bei s=1 | keine Gruppe |
| Z (Z0 bzw. Z1) | alle Produkte des betreffenden Multiplikatorraums in b(Y) bzw. b(Y)+Fθ | Schranke 1 bzw. 2; ein ausreichend großer Raum fehlt | T1 als Hilfssatz nach neuer Konstruktion; T2/T3 erst nach Fehlerraumreduktion; V ohne Eingang |
| A1 | ρ=3, δ=1, D=0; 2×2-Paarung | T1: ρ=4, δ=1, D=0; 3×1-Paarung | T1 als Analogie, A1 nicht unverändert |
| B1 | ρ=3, δ=1, D=1; Quotient ℳ(P₂)/ℳ(X) von Dimension 1, X/P₂ von Dimension 2 | D=1 und δ=1 kommen nicht gemeinsam vor; X/P₂ hat Dimension 3 | kein direkter Einsatz; T1 allenfalls geometrische Analogie |
| B2–B3 | P(X*)=P³; ausgezeichnete Hyperebenen auf einer Ebene Π, generische Geraden in Π | P(X*)=P⁴; P(P₂^⊥)=P²; kein entsprechender Nachweis der Hyperebenenmenge | weiterer Transferbedarf, nicht ausgeführt |
| C1–C2 | D≠0, l=6; 10 quadratische Produkte; EX von Kodimension 1 in Y | D≠0 nur in Q; E wäre surjektiv, keine fünfte Zusatzrichtung | Quadrat-QS statt C |
| C3–C5 | Quotient Sym²(F³); Koszul-Rang 8; drei kubische Minoren | X/Fx₀ hat Dimension 4; alte Quotientenidentifikation und Rangzahlen nicht verfügbar | nicht unverändert anwendbar |

**[offen] Priorisierung für eine spätere Beweisrunde, ohne Ausschluss jetzt.** Q zuerst mit dem bereits vorhandenen Quadrat-QS prüfen; dann T1 als engster neue Transporterfall mit δ=1. T2/T3 erfordern einen erweiterten Fehlerraumhebel; V besitzt noch keine generische Teilsymmetrie. Bei einer späteren Gegenlese ist zuerst zu prüfen, ob der gewählte δ-Wert tatsächlich der generischen Richtung entspricht, falls ein geometrischer Satz über generische Ebenen benutzt wird. Eine vollständige Klassifikation abstrakter linearer Fᵢ, zusätzliche Stern-Gleichheitsanalysen, neue Ausschlussbeweise und die Transpositionssicht liegen außerhalb dieses Auftrags. Kein Statuswechsel, kein Lean, keine Repo-Änderung.

## Anhang: reproduzierbare Integer-Enumeration der Tabelle

**[hergeleitet]** Die einzige Programmauswertung war die Enumeration der ganzzahligen Ungleichungen (kein Verfahrenstest). Das folgende Minimalprogramm reproduziert die Zeilen der Tabelle und die Gruppenzahlen; es nimmt keine Existenz einer Zerlegung an.

```python
from collections import Counter
rows = []
for rho in (4,5):
    for l in range(rho,9):
        for delta in range(3*(5-rho)+1):
            for h in range(l+2*rho+delta,l+13):
                N = 5-rho
                Dmin = max(0,N-2*delta)
                D = N if delta == 0 else 0
                group = 'V' if rho == 5 else ('Q' if delta == 0 else f'T{delta}')
                assert h <= min(4*l,30) and 2*h >= 3*l
                rows.append((rho,l,h,delta,N,Dmin,D,5+l,group))
print(len(rows))
print(sorted(Counter(r[-1] for r in rows).items()))
```

**[hergeleitet] Unveränderte Rohausgabe (Gruppenkontrolle):**

```text
82
[('Q', 25), ('T1', 20), ('T2', 15), ('T3', 10), ('V', 12)]
```
