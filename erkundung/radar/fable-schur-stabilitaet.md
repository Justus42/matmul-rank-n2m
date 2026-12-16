Außerhalb der Stufen, ungeprüft, kein Status.

# Fable · Methodenradar „Schur-Produkte und lineare Stabilitätssätze“

Auftrag: `erkundung/radar/auftrag-fable-schur-stabilitaet.md`. Gelesen auf `main`, Commit `969e374` (Merge #1375). Am Repo wurde nichts geändert.

Markierungen wie im Auftrag verlangt: **hergeleitet** (von mir, ungeprüft), **übernommen** (mit Quelle), **vermutet**, **offen**. Bei Literatur steht zusätzlich, ob ich die Aussage **an der Quelle gelesen** habe oder nur **aus dem Gedächtnis** wiedergebe. Alles in diesem Bericht ist ungeprüft und relativ zu den genannten, ebenfalls ungeprüften Eingängen.

## 0. Kurzfassung

1. **Das Urteil fällt anders aus als im Pappus-Strang, aber nicht wegen der Secret-Sharing-Literatur.** Auf der Primärseite ($A\cdot B'$, $A^jb$) ist die passende Theorie „jenseits von Kneser“ die Hilbertfunktion der Punktmenge von $A$: Kneser gibt die untere Schranke, Macaulay die obere, Vosper/Castelnuovo den Gleichheitsfall (Reed–Solomon, verdrehte Kubik). Auf der Dualseite ($D^\vee$, $T$, BLOCK, K-DG) hilft nichts davon, weil dort SN fehlt.
2. **Zwei konkrete Lemma-Vorschläge** (§6), beide für Engpass 1, Teilgruppe „Kette ohne K7-Ende“:
   - **Lemma A (MAC-K):** Macaulay-Schranke am Kettenende, $m+l\le h_2^{\langle 2\rangle}+4(m+1-h_2)$. Sie widerspricht den Ketten $[7,4,2]$ (m = 6) und $[8,4,2]$ (m = 7).
   - **Lemma B (VOS-W):** Ist W auf einem Zweiraum $B_2\subset B$ scharf, so ist $A$ auf dem Träger ein Reed–Solomon-Code. Das widerspricht der Kette $[8,5,3]$ (m = 7).
   
   Betroffen sind 15 Zustandszeilen der Vorsortierung, davon 6 nur im Zweig $c'=1$.
3. **Die drei offenen Kurzketten sind genau die Kneser-scharfen Ketten** (§7.1, Lemma K∞). Das erklärt, warum sie den bisherigen Regeln entgehen und warum hier ein Stabilitätssatz der richtige Hebel ist.
4. **Astras Rechtecklemma ist im Kern der Vosper-Satz von Mirandola–Zémor plus B4-Ableitung** (§7.3). In der B4-Welt bleiben als Vosper-kritische Rechtecke nur $2\times b$ und $p\times 2$ mit wirklich bewegten Auswertungspunkten.
5. **Ehrliche Fehlanzeigen:** Engpass 1 bei $\Delta\ge3$ ohne Sättigung, Engpass 2 (71, 75), Engpass 3 und Engpass 4. Für 82/$\kappa=2$ ist das passende Werkzeug kein Schur-Satz, sondern die Klassifikation linearer Räume von Matrizen vom Rang $\le 2$ (§5.2).
6. **Eine Korrektur an mir selbst:** Die naheliegende Aussage „SN erzwingt Unzerlegbarkeit kleiner Produkte“ ist falsch (§7.2). Richtig ist sie nur mit Zusatz ($\dim E_0/B=1$ oder B4).

## 1. Lesestand

**Im Repo gelesen** (ganz oder in den genannten Abschnitten):

- `erkundung/werkzeugregister.md` (ganz).
- `erkundung/n2n/chatgpt-4212-rest.md` §§0–2, §4 (Normalform, SAT, KL, R3, Kette $E_i$, KQ, W, W2, K7 mit Beweis, SL).
- `erkundung/n2n/chatgpt-familie-4m-einheitlich.md` §3 (SB, BLOCK, Lemma 2, ENV).
- `erkundung/n2n/opus-vorsortierung-4m-m6-m7.md` §§0–2, §4, dazu Programm `chain(m, P, kappa)` und `opus-vorsortierung-4m-m6-m7/ausgabe.txt`.
- `erkundung/n2n/opus-gegenlesung-4m-m6-m7.md` §7, `erkundung/n2n/antigravity-rest-4m-m6-m7.md` §6.
- `erkundung/n2n/codex-astra-werkzeug-s0.md` §§1–4, `erkundung/n2n/antigravity-gegenlesung-astra-s0.md` §3.
- `erkundung/format-npm/antigravity-stapleton-potential.md` §§0–2, `erkundung/format-npm/opus-gegenlesung-stapleton-kdg.md` §3, §6.
- `erkundung/opus-gegenlesung-codex-drei-schnitte.md` §§0–2, §5.
- `erkundung/steigung-fuenf/pappus/claude/fable-dichte-bloecke-codes.md` §0, §6.
- `erkundung/n2n/opus-4m-m6-m7-sat2.md` §6, `erkundung/n2n/chatgpt-4m-paket-a8-3.md` §6.2.

**Nicht gelesen:** die Beweise von SAT, KL, R3, KQ, W2 im Einzelnen; die ⟨5,2,5⟩-Dateien T und V selbst; die Neon-Arbeit an 71, 75, 82; `PROTOKOLL.md` über die Überschriften hinaus. Diese Eingänge übernehme ich als Aussagen, nicht als gegeben.

**Literatur:** arXiv-Quelltexte heruntergeladen und die Sätze an der Quelle gelesen für 1501.06419, 1501.00602, 1510.01354, 1709.00087, 2408.00183, 2609.06822, 1109.0134, 1312.0022. Nur heruntergeladen, nicht im Einzelnen gelesen: 0802.3523, 1504.02287, 1407.0848. Nur Abstract: math/0604517. Alles Übrige ist als „aus dem Gedächtnis“ gekennzeichnet.

## 2. Wörterbuch Projekt ↔ Codes

Alles **hergeleitet**, elementar.

- Für ein Rechteck $U\subseteq X$, $V\subseteq Y$ mit Codes $\mathcal A_U=a(U)$, $\mathcal B_V=b(V)\subseteq F^r$ ist $\operatorname{rk}N_{U,V}=\dim(\mathcal A_U\cdot\mathcal B_V)$. Der Rang auf Rechtecken ist die Dimension eines Schur-Produkts.
- SN heißt: Die beiden Codes haben keine Nullteiler miteinander. Das ist die Voraussetzung von Hopfs Lemma (über dem algebraischen Abschluss) und gibt $\dim\ge p+b-1$. Das Projekt hat SN „auch über Erweiterungen“, daher ist der Übergang zu $\bar F$ zulässig.
- Für $0\ne b\in B$ mit Träger $S$ ist $j\mapsto\dim A^jb=\dim (A|_S)^j=:h_b(j)$ die **Hilbertfunktion** der Punktmenge $\Gamma_b=\{[q(i)]:i\in S\}\subset\mathbb P^{3}$, also der Standard-graduierten Algebra $F[x_0,\dots,x_3]/I(\Gamma_b)$. Wegen SN ist $h_b(1)=4$.
- Reed–Solomon in dieser Sprache: $\Gamma_b$ liegt auf einer verdrehten Kubik, $h_b(j)=\min(3j+1,N)$.
- MDS auf der Codeseite ist „allgemeine Lage“ auf der Punktseite. Der Vosper-Satz für MDS-Codes und Castelnuovos Lemma sind dieselbe Aussage in zwei Sprachen (für Quadrate).
- Die Kneser-Anwendungen des Projekts (BLOCK, K-DG) liegen auf der **Dualseite** ($D^\vee$, $T=AD^\vee$). Dort gibt es kein SN, Stabilisatoren sind echt nichttrivial. K7, W und das Rechtecklemma liegen auf der **Primärseite**. Diese Trennung trägt alle Urteile in §5.

## 3. Satzsammlung mit Voraussetzungen

### 3.1 Codes in $K^n$ (direkt anwendbar, da $F^r$ Nullteiler hat)

| Nr. | Aussage | Voraussetzungen | Quelle, Stand |
|---|---|---|---|
| S1 | **Kneser linear:** $\dim ST\ge\dim S+\dim T-\dim\operatorname{St}(ST)$, $\operatorname{St}(V)=\{x:xV\subseteq V\}$ | $S,T\subseteq K^n$ ungleich null, **beliebiger Körper** | Mirandola–Zémor, arXiv:1501.06419, Thm 3.3. An der Quelle gelesen. |
| S1a | Jede Unteralgebra von $K^n$ hat eine Basis aus disjunkten Projektoren; $\operatorname{St}(V\otimes K')=\operatorname{St}(V)\otimes K'$; Code mit vollem Träger zerfällt längs $\operatorname{St}$ | beliebiger Körper | ebd., Lemma 2.7, Lemma zur Körpererweiterung, Lemma 2.10. Gelesen. |
| S2 | $\dim CD\ge\min(n,\dim C+\dim D-1)$ | voller Träger, **einer der Codes MDS** | ebd. (aus Randriambololona §3.5). Gelesen. |
| S3 | **Vosper für MDS-Codes:** $\dim CD=\dim C+\dim D-1$ ⇒ $C,D$ Reed–Solomon mit gemeinsamer Auswertungsfolge | **beide MDS**, $\dim\ge2$, $\dim CD\le n-2$; formuliert für endliches $F$ | ebd., §4 (Hauptsatz des Abschnitts). Gelesen. |
| S3a | MDS-Code $C$ mit $\dim C\le(n-1)/2$ ist RS genau dann, wenn $\dim C^2=2\dim C-1$ | wie S3 | ebd., Korollar. Gelesen. |
| S4 | Kemperman-artige Beschreibung der kritischen Paare **ohne MDS** | — | ebd., Schlussbemerkungen: ausdrücklich **offen**. Bekannte Beispiele: RS, RS mit doppelten Koordinaten, amalgamierte Summen selbstdualer Codes. |
| S5 | $d^\perp(C_1{*}C_2)\ge\min(n+1,d_1^\perp+d_2^\perp-2)$; $\dim C^{\langle t\rangle}\ge\min(n,1+(d^\perp-2)t)$ | beliebiger Körper | Randriambololona, arXiv:1312.0022, §3. Gelesen. |
| S6 | Linearer Plünnecke; Kneser-Varianten in Algebren | Lecouvey: Divisionsringe/Körper; in kommutativen Algebren nur für **Einheiten** | Lecouvey, arXiv:1109.0134. Gelesen. Beck–Lecouvey 1504.02287, Eliahou–Lecouvey 0802.3523: nicht im Einzelnen gelesen. |

Anmerkungen.

- **Algebraisch abgeschlossen?** Für S1–S3 nicht nötig. **Separabilität?** Spielt in $K^n$ keine Rolle, weil Stabilisatoren von Projektoren über $K$ aufgespannt werden (S1a). Das ist der Grund, warum die Kneser-Anwendungen des Projekts in jeder Charakteristik laufen.
- **S3 über unendlichem Körper.** Der Satz ist für endliche Körper formuliert. Den Beweis (dualer zweidimensionaler Code auf $k^*+2$ Koordinaten, zwei Hilfslemmata) habe ich als reine lineare Algebra gelesen. **Vermutet:** Er gilt wörtlich über $F=k(z)$. Das sollte eine Gegenlesung an der Quelle bestätigen. Lemma B unten braucht S3 nicht, es hat einen eigenen direkten Beweis.
- Die Quadrate zufälliger Codes (Cascudo–Cramer–Mirandola–Zémor, arXiv:1407.0848) betreffen den generischen Fall und sind für kleine Produkte ohne Belang.

### 3.2 Körpererweiterungen und Funktionenkörper (nur mittelbar anwendbar)

| Nr. | Aussage | Voraussetzungen | Quelle, Stand |
|---|---|---|---|
| S7 | Kneser für Körpererweiterungen | Hou–Leung–Xiang: **separabel**; Bachoc–Serra–Zémor: alle Erweiterungen | BSZ, arXiv:1510.01354. Gelesen. |
| S8 | Lineares Cauchy–Davenport $\dim ST\ge\min(\dim L,\dim S+\dim T-1)$; **Vosper:** Gleichheit ⇒ Basen in geometrischer Progression | Cauchy–Davenport: keine echten endlichen Zwischenkörper. Vosper: $F$ endlich und $[L:F]$ prim, oder **$F$ algebraisch abgeschlossen**, oder $F=\mathbb F_q$ und $L$ ohne algebraische Elemente | BSZ, arXiv:1501.00602. Gelesen. |
| S9 | $\dim S^2\ge(d+1)\dim S-d(d+1)/2$ bei Transzendenzgrad $d$; $\dim S^2=2\dim S-1$ ⇒ geometrische Progression; $\dim S^2=2\dim S$ ⇒ Geschlecht 0 oder 1 | $K$ algebraisch abgeschlossen (Varianten: $K$ perfekt und algebraisch abgeschlossen in $F$) | Bachoc–Couvreur–Zémor, arXiv:1709.00087. Gelesen. |
| S10 | **Freiman $3k-4$:** $\dim S^2=2\dim S-1+\gamma$, $0\le\gamma\le\dim S-3$ ⇒ Transzendenzgrad 1, Geschlecht $g\le\gamma$, $S\subseteq L(D)$ mit $\dim L(D)-\dim S\le\gamma-g$ | $K$ perfekt, algebraisch abgeschlossen in $F$, $K\subseteq S$, $F=K(S)$ | Couvreur–Zémor, arXiv:2408.00183. Gelesen. |
| S11 | Vermutung: $\dim S^2\le3\dim S-4$ ⇒ $S^2$ enthält einen Riemann–Roch-Raum der Dimension $\ge2\dim S-1+g$; gezeigt für $S\subseteq L(D)$, $\dim L(D)\le\tfrac32\dim S+1$ | wie S10 | Tanısalı–Wessel, arXiv:2609.06822. Gelesen. |

Anmerkung. S7–S11 brauchen einen **Körper** (keine Nullteiler). Für das Projekt greifen sie nur, wenn $\Gamma_b$ auf einer irreduziblen Kurve liegt und man im Funktionenkörper rechnet. Für endliche Punktmengen ist die richtige Fassung die klassische (§3.3). Bei $\dim A=4$ erlaubt S10 nur $\gamma\le1$: Das ist die ganze Reichweite der Freiman-Theorie für einen vierdimensionalen Faktor.

### 3.3 Hilbertfunktionen und Matrizenräume (alles aus dem Gedächtnis, nicht nachgelesen)

| Nr. | Aussage | Voraussetzungen | Quelle |
|---|---|---|---|
| S12 | **Macaulay:** $h(d+1)\le h(d)^{\langle d\rangle}$ | jede Standard-graduierte Algebra über **jedem Körper** | z. B. Bruns–Herzog, Cohen–Macaulay Rings, §4.2 |
| S13 | **Gotzmann-Persistenz:** maximales Wachstum in einem Grad ⇒ maximales Wachstum in allen höheren, wenn das Ideal bis dahin erzeugt ist | jeder Körper | ebd. |
| S14 | **Castelnuovo:** $\ge2r+3$ Punkte in allgemeiner Lage in $\mathbb P^r$ mit nur $2r+1$ Bedingungen an Quadriken liegen auf einer rationalen Normalkurve | allgemeine Lage; üblicherweise algebraisch abgeschlossen | klassisch; Griffiths–Harris |
| S15 | Fano / Eisenbud–Harris: $2r+2$ Bedingungen, $\ge2r+5$ Punkte in uniformer Lage ⇒ elliptische Normalkurve; nächster Fall Petrakiev | uniforme Lage, algebraisch abgeschlossen | Harris, Curves in projective space; Petrakiev, arXiv:math/0604517 (nur Abstract gesehen) |
| S16 | **Hopf / 1-generisch:** bilineare Abbildung ohne Nullteiler $U\times V\to W$ hat Bildspann $\ge p+b-1$ | **algebraisch abgeschlossen** | Eisenbud, Linear sections of determinantal varieties |
| S17 | **Räume beschränkten Rangs:** Ein linearer Raum von Matrizen vom Rang $\le2$ ist ein Kompressionsraum oder äquivalent zu den schiefsymmetrischen $3\times3$-Matrizen (mit Nullen aufgefüllt) | Körper mit genügend vielen Elementen | Atkinson–Lloyd 1981, Atkinson 1983, Eisenbud–Harris 1988 |

Die Zahlenwerte von S12 habe ich nachgerechnet (Anhang): $7^{\langle2\rangle}=11$, $8^{\langle2\rangle}=13$, $9^{\langle2\rangle}=16$, $10^{\langle2\rangle}=20$.

## 4. Abgrenzung zum früheren Urteil

Das frühere Urteil (`fable-dichte-bloecke-codes.md` §6) lautete: Die Schur-Literatur aus dem Secret Sharing hilft im Pappus-Strang nicht, weil dort $N_c\cap u\cdot N_c=0$ der generische Fall ist. **Das bleibt richtig, und zwar auch hier:** Die Secret-Sharing-Literatur (Quadrate zufälliger Codes, Multiplikationsfreundlichkeit) behandelt große Produkte.

Für den Unterschrankenstrang fällt das Urteil trotzdem anders aus, aus drei Gründen (**hergeleitet** als Einschätzung):

1. Hier sind die Produkte **klein** und man sucht Starrheit. Dafür gibt es Sätze (S1, S3, S12–S14), im Konstruktionsstrang nicht.
2. $A$ ist **klein und fest** (Dimension 4), und das Projekt bildet Potenzen $A^jb$. Das ist genau die Lage der Hilbertfunktions-Theorie. Macaulay (S12) gilt ohne jede Lagevoraussetzung und über jedem Körper. Deshalb ist er, nicht Vosper, der robusteste neue Baustein.
3. Die Sätze mit Strukturaussage (S3, S14, S15) brauchen MDS beziehungsweise allgemeine Lage. Die liefert SN allein nicht. Ersatz gibt es auf der Primärseite an zwei Stellen: $\dim E_0/B=1$ (wie im K7-Beweis) und die B4-Ableitung (wie bei Astra). Auf der Dualseite gibt es keinen Ersatz.

## 5. Urteile je Engpass

### 5.1 Engpass 1 · ⟨4,2,6⟩ und ⟨4,2,7⟩

**(a) Ketten ohne K7-Ende: Hier beißt es.** Die Ketten $[7,4,2]$, $[8,4,2]$, $[8,5,3]$ erfüllen K∞ (§7.1) mit Gleichheit oder mit Abstand eins. Ein Satz über den Gleichheitsfall ist also das passende Werkzeug. Lemma A und Lemma B (§6) führen alle drei Ketten zum Widerspruch, relativ zu den Eingängen der Vorsortierung. Was sie benutzen und die Kettenregeln bisher nicht: die Dimension $m+l$ von $P$.

Betroffene Zeilen laut `ausgabe.txt` (**übernommen**):

| m | Profil $(\rho,l,h,\delta,s)$ | Kette | Zeilen | Reichweite |
|---|---|---|---|---|
| 6 | (4,6,10,1,0) | [7,4,2] | 3 | ganz (KL) |
| 6 | (4,6,10,1,1) | [7,4,2] | 3 | nur Zweig $c'=1$ |
| 7 | (4,6,10,1,1) | [8,5,3] | 3 | ganz (KL) |
| 7 | (5,9,13,1,0) | [8,4,2] | 3 | ganz (KL) |
| 7 | (5,9,13,1,1) | [8,4,2] | 3 | nur Zweig $c'=1$ |

Bei den beiden Profilen mit $j=1$ bleiben die Zweige $c'=2,3$ offen („stacked rank not maximal or P5 unavailable“). Dazu sagen die Lemmata nichts.

Hinweis am Rand: Die Prosa der Vorsortierung (Zeile 256) führt bei m = 6 auch (4,7,11,1,1) unter „Kette ohne K7-Ende“. Laut Programmausgabe hat dieses Profil $\kappa=1$, und sein Zweig $c'=1$ fällt schon durch KQ gegen W2. Offen ist dort nur $c'=2$. Lemma A betrifft dieses Profil nicht.

**(b) Großer Schlupf ($\Delta\ge3$), fehlende Sättigung, Ersatz für Lemma 2: Das hilft hier nicht direkt.** Begründung:

- Lemma 2 scheitert an einer Bedingungszählung für eine Ebene in $k^4$. Das ist ein Grassmann-Argument, kein Produktargument. Kein Satz aus §3 ändert diese Zählung.
- Die Größen $\Delta,\gamma,\varepsilon$ leben auf der Dualseite. Dort ist Kneser schon an seiner natürlichen Stelle eingesetzt (BLOCK). Eine Vosper-Verschärfung von BLOCK würde nur scharfe Blöcke beschreiben und bräuchte MDS auf dem Block. Das steht nicht zur Verfügung (S4 ist offen).
- Ohne Sättigung ist $\dim E_0/B=c$ unbekannt. Lemma A, Lemma B und K∞ benutzen $c=1$ wesentlich. Für allgemeines $c$ gilt nur noch: Blöcke mit $\dim A_I\le3$ haben $\dim T_I\le c$. Das ist zu schwach. **Offen.**

**(c) Gruppen K0, K1-breit, S1, D1-c.** Dort werden Fasern von $R_{v,x}$ gezählt. Das einschlägige Werkzeug ist S17 (Matrizenräume beschränkten Rangs), kein Schur-Satz. Siehe §5.2.

### 5.2 Engpass 2 · ⟨5,2,5⟩, Zustände 71, 75, 82/$\kappa=2$

Nur Werkzeugblick, keine Fallarbeit.

- **71 und 75 bei $\gamma=0$: Das hilft hier nicht.** BLOCK lautet dort $0\le0$. Astras §3.2 hat die Blockstruktur schon ausgeschöpft ($\dim R^+\le14$ gegen CONE $\ge13$). Der verbleibende Spielraum sind die $\Delta-\gamma$ Ergänzungszeilen. Die sind keine Produktstruktur.
- **82 bei $\kappa=2$: anderes Werkzeug.** Astras §3.1 beruht für $\kappa=1$ auf der Klassifikation linearer Räume von Rang-eins-Abbildungen. Für $\kappa=2$ ist das Gegenstück S17. Die Auswertungen $ev_w:R_{v,x}\to Y^*$ bilden einen Raum von Abbildungen $F^3\to F^5$ vom Rang $\le2$, gemeinsam injektiv. **Vermutet** (aus S17, nicht nachgelesen) gilt dann genau einer von drei Fällen:
  1. $(0,2)$-Kompression: $R_{v,x}\subseteq X^*\otimes\Pi$ für eine Ebene $\Pi\subset Y^*$.
  2. $(1,1)$-Kompression: Ein Zweiraum $R'\subset R_{v,x}$ liegt in $X^*\otimes F\beta$. Das ist die Lage von Astras Lemma mit $d=2$.
  3. Schiefer Fall: Bild in einem Dreiraum, Struktur der schiefsymmetrischen $3\times3$-Matrizen.
  
  Der vierte Fall (gemeinsamer Kern) entfällt wegen der gemeinsamen Injektivität. Zu prüfen wäre, ob Fall 1 wie bei Astra fällt. Die nötige Ungleichung: Einschränkung rechts auf $\ker\Pi$ gibt ein $5\times3$-Rechteck mit Rang $\le13-\dim(R_z\cap X^*\otimes\Pi)$ gegen 8 aus dem Rechtecklemma. Fall 1 fällt also, sobald $\dim(R_z\cap X^*\otimes\Pi)\ge6$. Ob das gilt, ist **offen** und Sache des laufenden Angriffs.

### 5.3 Engpass 3 · Stapleton bei $p=3$, $n\le6$

**Das hilft hier kaum.**

- Für $l\ge ad$ blockiert das Gegenmodell der Gegenlesung ($\Delta=0$, $d_\nu=1$, stabilisator-gesättigt). Ein Modell, das Kneser mit Gleichheit und vollem Stabilisator erfüllt, ist gegen jede Verschärfung vom Kneser-Typ immun.
- Für die Restprofile mit $l<ad$ und $\sigma_w\in\{1,2\}$ ist (K-DG) bei $\Delta\le\sigma_w$ zu schwach. Eine Gleichheitsanalyse müsste liefern: Kneser-Gleichheit in (K-DG) ⇒ blockweise $\dim T_I=\dim A_I+\dim D_I-1$ ⇒ Struktur der Blockcodes. Den zweiten Schritt gibt es nur für MDS-Blöcke der Länge $\ge\dim T_I+2$ (S3). Auf der Dualseite ist MDS nicht begründbar. **Offen**, ob die Primärseite ($p=3$: Rechtecke $3\times b$) über das Rechtecklemma mehr hergibt. Das wäre der Weg, den ich versuchen würde, nicht Kneser.

### 5.4 Engpass 4 · Steigung über 6

**Das hilft hier nicht, und man kann sagen, warum.**

- Im Gegenbeispielbereich ($s\ge\tfrac{37}{54}m-O(e)$) gilt $A\cdot b(D)\subseteq B$, also $p_*=\dim Ab(D)-s\le m-s\le0{,}46\,s$. Nötig wäre eine untere Schranke für $p_*$, die **linear** in $m$ wächst.
- Kneser gibt $p_*\ge3$ minus Stabilisator. Vosper beschreibt $p_*=3$ (Reed–Solomon), Freiman (S10) beschreibt $p_*=4$ (Geschlecht $\le1$). Das ist bei $\dim A=4$ die ganze Reichweite. P5 liegt mit $p_*\ge5$ schon dahinter.
- Reed–Solomon-Codes zeigen, dass die Schur-Ebene $p_*=3$ für beliebig großes $s$ zulässt. Jede lineare Schranke muss also B4 benutzen.
- Die Extremalobjekte der Freiman-Sätze (Riemann–Roch-Räume, Auswertungscodes auf Kurven) sind genau das lokale Auswertungsmodell aus Register C. Dieses erfüllt alle Schur-artigen Bedingungen und scheitert erst an der vierten Brent-Gleichung. Ein Struktursatz würde bestätigen, dass ein Gegenbeispiel wie das Modell aussieht. Ausschließen kann er es nicht.
- Linearer Plünnecke (§7.5) gilt in $F^r$, gibt aber nur $\dim(S'T^j)\le K'^j\dim S'$ und damit nichts Entscheidendes.

Das einzige Muster, das trägt, ist „Normalform durch Struktursatz, dann B4-Ableitung gegen die Normalform“ (§7.3). Für Engpass 4 fehlt der Struktursatz in der nötigen Reichweite. **Offen.**

## 6. Lemma-Vorschläge

Bezeichnungen wie in `chatgpt-4212-rest.md`: $n=4$, $A=q_X\ni1$, $B=b(Y)$, $P=AB$ mit $\dim P=m+l$, $E_0=(P:A)$, $E_{i+1}=(E_i:A)$. Durchweg wird SN und $\dim E_0/B=1$ vorausgesetzt.

### 6.1 Lemma A (MAC-K) · Macaulay am Kettenende

**Aussage (hergeleitet).** Sei $0\ne b\in B$ mit $A^2b\subseteq E_0$ (zum Beispiel $b\in E_2\cap B$). Setze $h_2=\dim A^2b$. Dann gilt

$$7\le h_2\le m+1,\qquad m+l\ \le\ \beta(h_2)+4\,(m+1-h_2),$$

mit $\beta(h_2)=h_2^{\langle2\rangle}$, also $\beta(7)=11$, $\beta(8)=13$, $\beta(9)=16$, $\beta(10)=20$. Verschärft gilt $\beta(7)=10$ und $\beta(8)=12$. Insgesamt folgt $l\le3m-13$, verschärft $l\le3m-14$.

**Beweisskizze.**

1. $h_2\ge7$ ist K7 (**übernommen**). $h_2\le m+1$ wegen $A^2b\subseteq E_0$.
2. $B'=B\cap A^2b$ hat in $B$ Kodimension höchstens $m+1-h_2$, weil beide Räume in $E_0$ liegen. Also $P=AB\subseteq A^3b+A\cdot(\text{Komplement})$ und $\dim P\le h_b(3)+4(m+1-h_2)$.
3. $h_b$ ist eine Hilbertfunktion (§2). Macaulay (S12) gibt $h_b(3)\le h_2^{\langle2\rangle}$.
4. Verschärfung für $h_2=8$: Wäre $h_b(3)=13$, hätten die zwei Quadriken durch $\Gamma_b$ eine lineare Syzygie, also einen gemeinsamen Linearfaktor $\ell$. Dann liegt $\Gamma_b$ in Ebene $\cup$ Gerade. Auf dem Geradenteil spannt $A$ höchstens zwei, $A^2b$ höchstens drei Dimensionen. Wegen $\dim B'\ge7$ gibt es $0\ne b''\in B$ mit Träger im Ebenenteil. Dort verschwindet $\ell\in A$. Also $\ell b''=0$ gegen SN.
5. Verschärfung für $h_2=7$: Wäre $h_b(3)=11$, so hätte nach Gotzmann (S13) das von den drei Quadriken erzeugte Ideal das Hilbertpolynom von Ebene $\cup$ Punkt, die Quadriken also einen gemeinsamen Linearfaktor. Auf dem Punktteil ist jedes Element von $A$ konstant (wegen $1\in A$), $A^2b$ dort eindimensional. Wegen $\dim B'\ge6$ gibt es wieder $0\ne b''\in B$ mit Träger im Ebenenteil, gegen SN.

**Anwendung (hergeleitet, relativ zu KL/SL-Gerade, R3 scharf, $c=1$, $\kappa=2$).**

- Kette $[7,4,2]$, m = 6, $l=6$: $\dim E_2=2$, also $E_2\cap B\ne0$. K7 gibt $h_2=7=\dim E_0$, also $A^2b=E_0\supseteq B$ und $P=A^3b$. Dann $12=m+l\le11$. Widerspruch. Die Verschärfung wird nicht gebraucht.
- Kette $[8,4,2]$, m = 7, $l=9$: $h_2\in\{7,8\}$, also $16=m+l\le\max(11+4,\,13)=15$. Widerspruch. Die Verschärfung wird nicht gebraucht.

**Reichweite.** Die Schranke $l\le3m-13$ beißt nur bei $m=6$ ($l\le5$) und $m=7$ ($l\le8$). Für größere $m$ ist sie leer. Sie setzt $\dim E_0/B=1$ voraus.

### 6.2 Lemma B (VOS-W) · Vosper für W

**Aussage (hergeleitet).** Sei $B_2=\langle b,b'\rangle\subseteq B$ zweidimensional mit $\dim(AB_2)=5$ (W ist scharf). Sei $S$ der Träger von $B_2$, ohne Einschränkung $\operatorname{supp}b=S$, und $\tau=b'/b\in F^S$. Dann gibt es ein Polynom $p$ vom Grad $\le3$ ohne Nullstelle unter den $\tau_i$ mit

$$A|_S=\frac{\mathrm{Pol}_{\le3}(\tau)}{p(\tau)},\qquad A^jB_2=b\cdot\frac{\mathrm{Pol}_{\le3j+1}(\tau)}{p(\tau)^j},\qquad \dim A^jB_2=\min(3j+2,\,N_\tau),$$

wobei $N_\tau$ die Zahl der verschiedenen Werte von $\tau$ auf $S$ ist. Doppelte Spalten sind erlaubt. Für allgemeines $n$ gilt dasselbe mit $\dim(AB_2)=n+1$ und $\mathrm{Pol}_{\le n-1}$.

**Beweisskizze.** Setze $A_S=A|_S$ (Dimension 4 wegen SN).

1. $AB_2=b\,(A_S+\tau A_S)$ und $\dim\tau A_S=\dim Ab'=4$. Also hat $C_0=\{c\in A_S:\tau c\in A_S\}$ Dimension 3. Multiplikation mit $\tau$ ist auf $A_S$ injektiv (SN mit $b'$).
2. $C_1=\{c\in C_0:\tau c\in C_0\}$ hat Dimension $\ge2$, $C_2=\{c\in C_1:\tau c\in C_1\}$ Dimension $\ge1$. Es gibt also $c_0\ne0$ mit $c_0,\tau c_0,\tau^2c_0,\tau^3c_0\in A_S$.
3. Wären diese vier abhängig, nähme $\tau$ auf $\operatorname{supp}c_0$ höchstens drei Werte $\tau_1,\tau_2,\tau_3$ an. Dann liegt $a_1=(\tau-\tau_2)(\tau-\tau_3)c_0$ in $A_S$, ist ungleich null und hat Träger in der Niveaumenge von $\tau_1$. Das Element $b''=b'-\tau_1b\in B$ ist ungleich null und verschwindet dort. Also $a_1b''=0$ gegen SN.
4. Also $A_S=c_0\cdot\mathrm{Pol}_{\le3}(\tau)$. Wegen $1\in A$ ist $c_0=1/p(\tau)$.

**Anwendung auf $[8,5,3]$ (hergeleitet, relativ zu KL, R3 scharf, $c=1$, $\kappa=2$, W).** m = 7, $l=6$.

1. $\dim E_2=3$, also $\dim(E_2\cap B)\ge2$. Wäre sie 3, gäbe W $\dim A(E_2\cap B)\ge6>5=\dim E_1$. Also $B_2:=E_2\cap B$ zweidimensional und $AB_2=E_1$: W ist scharf.
2. Lemma B: $E_1=b\,\mathrm{Pol}_{\le4}(\tau)/p$ und $AE_1=b\,\mathrm{Pol}_{\le7}(\tau)/p^2\subseteq E_0$, Dimension $\min(8,N_\tau)$.
3. Fall $N_\tau\le8$: Dann ist $AE_1=b\cdot\mathbb A$ mit der Algebra $\mathbb A$ der niveaukonstanten Funktionen. $B$ schneidet $b\mathbb A$ in Kodimension $\le1$, enthält also ein $b''\ne0$ mit Träger in zwei Niveaus. Ein $a\in A$ ungleich null verschwindet auf diesen zwei Niveaus. $ab''=0$ gegen SN.
4. Fall $N_\tau\ge9$: $AE_1=E_0\supseteq B$, also $P\subseteq b\,\mathrm{Pol}_{\le10}(\tau)/p^3$ und $13=m+l\le11$. Widerspruch.

**Allgemeiner (hergeleitet).** Enthält $E_k\cap B$ ein W-scharfes Paar, so ist $\dim E_{k-j}\ge3j+2$, und $l\le3m-9k+1$. Bei voll scharfer Kette ($3k+2=m+1$) folgt $l\le4$.

**Gegenprobe.** Für Ketten mit Ende $(\dots,7,5,3)$ liefert Lemma B denselben Widerspruch wie das bekannte K7-Ende (Schritt 3 mit $N_\tau\le7$). Das Lemma ist dort also mit dem Bestand verträglich.

### 6.3 Was beide Lemmata nicht leisten

Sie schließen nur Kettenzweige mit $c=1$. Sie sagen nichts zu $c'=2,3$, nichts zu $\Delta\ge3$ ohne Sättigung und nichts zu den Gruppen K0, K1-breit, S1, D1-c.

## 7. Nebenresultate

### 7.1 (K∞) Kneser-Kettenlemma

**Aussage (hergeleitet).** Sei $0\ne B'\subseteq B$ und $A^jB'\subseteq E_0$, $\dim E_0/B=1$. Dann

$$\dim A^jB'\ \ge\ 3j+\dim B'.$$

Folge: Aus $E_i\cap B\ne0$ folgt $\dim E_{i-j}\ge3j+\dim(E_i\cap B)$ für $j\le i$.

**Beweisskizze.** Es genügt $\dim A^jB'\ge\dim A^{j-1}B'+3$. Zerlege $T=A^jB'$ nach S1a längs $\operatorname{St}(T)$ in Blöcke $T_I$. Ein Block mit $\dim A_I\le3$ hat $\dim T_I=1$ (sonst $T_I\cap B\ne0$ und ein $a\in A$ verschwindet auf $I$, gegen SN), und dann ist $A_I$ eindimensional. Zwei solche Blöcke kann es nicht geben (gleiches Argument mit $T_I\oplus T_{I'}$). Kneser blockweise mit trivialem Stabilisator gibt $\dim T\ge\sum_I(\dim A_I-1)+\dim A^{j-1}B'$, und mindestens ein Block hat $\dim A_I=4$.

**Einordnung.** $j=1$ ist W (für $AB'\subseteq E_0$), $(j,\dim B')=(2,1)$ ist K7, $j=2$ allgemein ist das K7-Ende der Kettenregel. Die drei offenen Ketten:

| Kette | K∞ für $E_0$ | tatsächlich | Abstand |
|---|---|---|---|
| [7,4,2] | $6+1=7$ | 7 | 0 |
| [8,5,3] | $6+2=8$ | 8 | 0 |
| [8,4,2] | $6+1=7$ | 8 | 1 |

RS-Codes erfüllen K∞ mit Gleichheit ($3j+2$). Die Schranke ist also scharf.

### 7.2 Kneser unter SN, mit Korrektur

**Falsch** (von mir zunächst angenommen): „Unter SN ist ein Produkt der Dimension $p+b-1$ unzerlegbar.“ **Gegenbeispiel (hergeleitet):** zwei generische MDS-Codes der Dimensionen $p,b$ auf $N=p+b-1$ Koordinaten. Träger zweier Codewörter können nicht disjunkt sein, also gilt SN, auch über Erweiterungen. Das Produkt ist der ganze Raum $F^N$, der Stabilisator ist voll.

**Richtig (hergeleitet):** Unzerlegbarkeit kritischer Produkte folgt mit einem der beiden Zusätze:

- $\dim E_0/B=1$: höchstens ein entarteter Block (§7.1).
- B4: Astras §2.1 gibt mindestens $pb$ verschiedene Produktpunkte. Dann greift §7.3.

Für zwei Blöcke und $p,b\ge2$ gilt unter SN immerhin $\dim\ge p+b$.

### 7.3 (V-B4) Astras Rechtecklemma als Vosper-Satz plus Ableitung

**Aussage (hergeleitet, relativ zu Astras §2.1 und zu S3 über $F$).** Sei $U\times V$ ein $F$-rationales Rechteck mit $p,b\ge2$ und $\operatorname{rk}N=p+b-1$. Dann sind nach Basiswechsel über $F$ beide Codes Reed–Solomon mit gemeinsamen Auswertungspunkten: $a'_i(e_j)=g_it_i^j$, $b'_i(e_k)=g'_it_i^k$.

**Skizze.** Kontraktion mit $x\ne0$ bildet den Spann der Produktpunkte surjektiv auf $V^*$ ab (SN). Also spannen die Produktpunkte mit $\alpha_i(x)=0$ höchstens $p-1$ Dimensionen, analog rechts. Daraus folgt durch Betrachtung minimaler Relationen: Verschiedene Produktpunkte haben beidseits verschiedene Faktoren, und je $p$ linke und je $b$ rechte Faktoren sind unabhängig. Beide Codes sind also MDS auf den $N\ge pb$ verschiedenen Punkten. Für $(p,b)\ne(2,2)$ ist $N\ge p+b+1$, und S3 greift. Der Fall $(2,2)$ ist ein glatter Kegelschnitt auf $\mathbb P^1\times\mathbb P^1$.

**Folgen.**

- $\min(p,b)\ge3$: Einschränkung auf $3\times3$ und Astras $\xi=e_0\otimes e_2-2e_1\otimes e_1+e_2\otimes e_0$ geben den Widerspruch. Das ist das Rechtecklemma. Astras Schritt „sieben Punkte“ ist ein Spezialfall des Beweises von S3.
- $p=2$: $\ker N$ wird von $\xi_k=e_0\otimes e_{k+1}-e_1\otimes e_k$ aufgespannt, und $\partial(\xi_k)=-gg'\,\dot t\,t^k$, $\operatorname{im}N=gg'\,\mathrm{Pol}_{\le b}(t)$. Ein kritisches $2\times b$-Rechteck ist genau dann mit B4 unverträglich, wenn es $c\ne0$ vom Grad $\le b-2$ gibt mit $\dot t\,c(t)\in\mathrm{Pol}_{\le b}(t)$ auf den Punkten. Das trifft zu bei statischen Punkten ($\dot t=0$) und bei gemeinsamer Riccati-Gleichung $\dot t_i=\alpha t_i^2+\beta t_i+\gamma$.

In der B4-Welt sind die einzigen Vosper-kritischen Rechtecke also $2\times b$ und $p\times2$ mit wirklich bewegten Punkten. Lemma B ist genau dieser Fall ($4\times2$).

### 7.4 (W⁺) und (SYM)

- **(W⁺), hergeleitet relativ zum Rechtecklemma:** Für jeden $F$-Unterraum $B'\subseteq B$ mit $\dim B'\ge3$ ist $\dim AB'\ge\dim B'+4$. Damit wird W2 zu $\dim E_i\ge\dim E_{i+1}+3$, sobald $\dim(E_{i+1}\cap B)\ge3$. Bei $\kappa=2$ ist die Kette dann schon im ersten Schritt widersprüchlich, wenn $m+2-\rho\ge6$. Das vereinfacht lange Ketten, berührt die drei offenen Kurzketten aber nicht.
- **(SYM), hergeleitet, Charakteristik $\ne2$:** Sind auf $U\times V$ nach einer $F$-Identifikation alle Produktzeilen symmetrisch ($b'_i=\nu_ia'_i$), so ist $N$ auf $\operatorname{Sym}^2U$ injektiv, also $\operatorname{rk}N=p(p+1)/2$. Denn für symmetrisches $\xi\in\ker N$ ist $(\dot a'b')\xi=-\tfrac12N(\dot\xi)\in\operatorname{im}N$. Charakteristik 2: **offen**.

### 7.5 Linearer Plünnecke in $F^r$

**Hergeleitet.** In jeder kommutativen Algebra, auch mit Nullteilern: Minimiert $S'\subseteq S$ den Quotienten $K'=\dim(S'T)/\dim S'$, so gilt $\dim(S'TC)\le K'\dim(S'C)$ für jeden Unterraum $C$. Beweis nach Petridis durch Induktion über $\dim C$ mit $Z=\{x\in S':xTc\subseteq S'TC\}$ und $W'=\{x\in S':xc\in S'C\}\subseteq Z$. Die Voraussetzung „Einheiten“ aus Lecouvey (S6) wird dabei nicht gebraucht. Gerade deshalb sollte man das nachprüfen. Nutzen für das Projekt: keiner, den ich sehe (§5.4).

## 8. Was eine Gegenlesung prüfen sollte

Nicht von mir geprüfte Eingänge, auf denen §6 ruht:

1. K7 samt Beweis (`chatgpt-4212-rest.md`), W, $\dim E_0=m+1$ ($c=1$), KL beziehungsweise SL-Gerade, „R3 scharf“, die Kettendimensionen aus `chain(m, P, kappa)`.
2. Die Zuordnung Profil ↔ Kette ↔ $l$ in der Tabelle von §5.1.

Stellen in meinen eigenen Herleitungen, die ich für die empfindlichsten halte:

3. Lemma A, Schritt 2: $P\subseteq A^3b+A\cdot(\text{Komplement})$ und die Kodimensionszählung in $E_0$.
4. Lemma A, Schritte 4–5: Gotzmann aus dem Gedächtnis. Für die beiden Anwendungen wird die Verschärfung nicht gebraucht.
5. Lemma B, Schritt 3: dass $a_1$ wirklich in $A_S$ liegt und ungleich null ist.
6. Anwendung $[8,5,3]$, Schritt 3: der Fall $N_\tau\le8$.
7. §7.3: S3 über unendlichem Körper, und die Herleitung von MDS aus SN und Rang.
8. Sämtliche Aussagen von §3.3 an einer Quelle.

Kein Test an echten Zerlegungen aus `verfahren/`: Die Lemmata betreffen hypothetische Zerlegungen der Länge $6m+2$. Nachgerechnet wurden nur die Macaulay-Zahlen und drei Beispiel-Hilbertfunktionen (Anhang).

## 9. Vorschlag für Registerzeilen

Nur als Vorschlag. Das Register führt der Begleitchat.

| Name | Aussage | Reichweite | Stand |
|---|---|---|---|
| K∞ | $A^jB'\subseteq E_0$, $\dim E_0/B=1$ ⇒ $\dim A^jB'\ge3j+\dim B'$ | fasst W, K7, K7-Ende zusammen | hergeleitet, ungeprüft |
| MAC-K | $m+l\le h_2^{\langle2\rangle}+4(m+1-h_2)$ für $b\in B$, $A^2b\subseteq E_0$ | Ketten [7,4,2], [8,4,2]; nur $m\le7$ | hergeleitet, ungeprüft |
| VOS-W | $\dim AB_2=5$ ⇒ $A|_S=\mathrm{Pol}_{\le3}(\tau)/p$ | Kette [8,5,3]; allgemein $l\le3m-9k+1$ | hergeleitet, ungeprüft |
| W⁺ | $\dim B'\ge3$ ⇒ $\dim AB'\ge\dim B'+4$ | lange Ketten bei $\kappa=2$ | hergeleitet relativ zum Rechtecklemma |
| V-B4 | kritisches Rechteck ⇒ RS; mit B4 nur $2\times b$ bewegt | Einordnung des Rechtecklemmas | hergeleitet, ungeprüft |
| Rang ≤ 2 | Trichotomie für $ev_w$ bei $\kappa=2$ | 82/$\kappa=2$; K0, K1-breit | vermutet (Literatur aus dem Gedächtnis) |

## 10. Verbrauch und Abgrenzung

Keine Subagenten. Keine Fremdmodell-Anfragen. Keine Änderung am Repo, kein Commit, kein Pull Request. Nichts ins Projektgedächtnis geschrieben. Externe Zugriffe nur lesend auf arXiv. Ein kurzer Rechenblock (Sekunden) für den Anhang.

## Anhang · Nachgerechnete Zahlen

Ausgabe des Hilfsskripts, gekürzt und von mir beschriftet (außerhalb des Repos, Rechnung über $\mathbb F_{1000003}$ mit zufälligen Punkten; die Klammern rechts sind Vergleichswerte aus §6, keine Skriptausgabe):

```
Macaulay h(2)->max h(3): {4: 5, 5: 7, 6: 10, 7: 11, 8: 13, 9: 16, 10: 20}
m 6  max h2^<2>+4(m+1-h2): 11   verschärft: 10      (m+l = 12)
m 7  max h2^<2>+4(m+1-h2): 15   verschärft: 14      (m+l = 16 bzw. 13)
twisted cubic        h(1..4): [4, 7, 10, 13]
plane + point        h(1..3): [4, 7, 11]
plane + line         h(1..3): [4, 8, 13]
two coprime quadrics h(1..3): [4, 7, 10]
```

Kern des Skripts:

```python
from math import comb
def mac(a, d):                      # a^{<d>}: Macaulay bound for h(d+1) given h(d) = a
    res, k, rem = 0, d, a
    while rem > 0 and k >= 1:
        n = k
        while comb(n + 1, k) <= rem:
            n += 1
        res += comb(n + 1, k + 1); rem -= comb(n, k); k -= 1
    return res
```
