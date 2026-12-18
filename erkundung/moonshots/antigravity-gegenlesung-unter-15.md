Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung zum Schnittkern-Kriterium (§1)

**Autor:** Antigravity (Gemini 4 Helium)  
**Gegenstand:** Nur §1 von `erkundung/moonshots/chatgpt-333-unter-15-schnittkern-fahne.md` (Absatz „Schnittkern-Kriterium“ und die beiden folgenden Absätze, Zeilen 27–31; Eingangsnotation Zeilen 17–25).  
**Bezug:** `erkundung/moonshots/auftrag-antigravity-gegenlesung-unter-15.md` (Stand `main`). Keine Aussage zu §§2–6.

## Urteil

**Urteil: trägt** (unter der in §1 bereits über den Funktionenkörper verwendeten Zariski-/Funktionenkörper-Lesart von „generisch“).

**Erste Lücke:** Keine inhaltliche Beweislücke in den drei geprüften Absätzen. Alle drei Teilbehauptungen — (1) Existenz eines festen gemeinsamen Kerns \(K_0 \subseteq K^r\) der Kodimension \(t\) über jedem Körper \(K\) (auch Charakteristik \(2,3\) und unvollkommenen oder endlichen Körpern im Funktionenkörper-Sinn), (2) die Verklebung zweier unabhängiger generischer rechter Richtungen \(v, v'\) über ihre gemeinsame Annullatorgerade \([p] = [v \times v']\), und (3) der projizierte Basissatz mit Quotient \(H\) der Dimension \(t\), (generisch in \(v\)) injektivem \(H \otimes v^\perp \to Q\) sowie dem Wegfall von Linksrang-eins-Termen — folgen aus den in §1 übernommenen Eingängen.

**Engste Präzisierungsstelle (keine inhaltliche Lücke, aber für eine strenge Formalisierung explizit zu fassen):** Der Abstiegssatz wird in §1 nur in einem Satz angedeutet („Formal vergleicht man unabhängige generische Parametertupel im gemeinsamen Funktionenkörper; alternativ identifiziert man \(K_0\) mit den konstanten Koeffizienten, deren bilineare Abbildung auf allen Spur-null-Paaren verschwindet, und steigt dieses lineare Gleichungssystem zum Grundkörper ab.“). Für eine lückenlose Formalisierung sind dabei drei Kleinigkeiten sauber zu trennen:
1. Die Zariski-Generizität von (S1)(5) (Verschwinden der \((t+1)\times(t+1)\)-Minoren im Funktionenkörper \(K(p)\), nicht nur an endlich vielen \(K\)-rationalen Punkten über endlichem \(K\)).
2. Die zweistufige Konstanzbegründung über reduzierte Zeilenstufenform (RREF): erst \(K(v,p_1)\cap K(v,p_2)=K(v)\) für die Unabhängigkeit von \(p\), dann \(K(v)\cap K(v')=K\) für die Unabhängigkeit von \(v\).
3. Die „alternativ“-Formulierung ist eine Charakterisierung und der Abstieg von \(K_0\), **nachdem** die Konstanz des Kerns gezeigt ist — für sich allein liefert sie nur einen Teilraum der Kodimension \(\ge t\), nicht \(=t\).

---

## Übersicht nach Belegarten

| Teilaussage | Belegart | Befund |
|---|---|---|
| Eingangsdaten \(\Delta=0\), \(T_{p,v}\), \(\Theta\), (S1)(5): \(\operatorname{rk}(R_p)\le t\) für generisches \(p\) | übernommen (Quelle) | Aus §1 (Zeilen 17–25) als Voraussetzung übernommen; nicht gegen externe Dateien geprüft. |
| Gleicher Kern bei zwei generischen Schnitten \(p_1, p_2 \in v^\perp\) mit Rang \(t\) und direkten Bildern | hergeleitet | Trägt; liefert sogar Konstanz von \(\ker T_{p,v} = K(v)\) und \(\operatorname{rk} T_{p,v} = t\) für alle \(p \in v^\perp \setminus \{0\}\). |
| Verklebung zweier rechter Richtungen \(v, v'\) über ihre gemeinsame Annullatorgerade und Abstieg auf \(K_0 \subseteq K^r\) | hergeleitet | Trägt über jedem Körper \(K\) (via \(p = v\times v'\) und \(K(v)\cap K(v')=K\)). |
| Reiner Raum, \(\dim W = \dim Q + t\), Basiswahl, Quotient \(H\) mit \(\dim H = t\) | hergeleitet | Trägt in jeder Charakteristik (inkl. Char \(2\) und \(3\)). |
| Injektivität von \(H \otimes v^\perp \to Q\) in \(\dim V = 3\) | hergeleitet | Trägt für generisches \(v\) (bzw. jedes \(v\) mit zwei direkten Rang-\(t\)-Bildern im Büschel \(v^\perp\)). |
| Linksrang-eins-Terme verschwinden im projizierten bilinearen Raum | hergeleitet | Trägt (die Bedingung „gleiche Kerne“ ist hierfür sogar entbehrlich). |
| Gültigkeit von (S1)(5) im Funktionenkörper-Sinn über endlichem \(K\) | übernommen (Quelle) / offen | §1 liest „generisch“ offensichtlich algebraisch-geometrisch; die Verifikation an der externen Quelle (S1)(5) liegt außerhalb dieses Auftrags. |

---

## Prüfung im Detail

### 1. Notation und Vorbemerkung zur Generizität

**Übernommen (Quelle).** Gegeben sind ein Körper \(K\), Vektorräume \(V, X\) der Dimension \(3\), \(Y\) der Dimension \(m\), ein fester Unterraum \(D \subseteq X^*\otimes Y^*\), \(Q=(X^*\otimes Y^*)/D\) mit Projektion \(\Pi: X^*\otimes Y^* \to Q\) und lineare Abbildungen \(L_i: V^* \to X^*\), \(B_i: V \to Y^*\) (\(i=1,\ldots,r\)). Die bilineare Abbildung \(T: V^*\times V \to \operatorname{Hom}_K(K^r, Q)\) ist durch \(T_{p,v}(e_i) = Z_i(p,v) = \Pi(L_i(p)\otimes B_i(v))\) gegeben; sie induziert
\[
\Phi: K^r \to \operatorname{Hom}_K(V^*\otimes V, Q), \qquad \Phi(c)(p\otimes v) = T_{p,v}(c).
\]
Ferner gibt es eine Injektion \(\Theta: Q \to K^r\) mit \(T_{p,v}(\Theta(z)) = p(v)z\), und für generisches \(p \in V^*\) erfüllt die rechte Auswertung
\[
R_p: K^r \to \operatorname{Hom}(\ker p, Q), \qquad (R_p(c))(v) = T_{p,v}(c) \quad (v \in \ker p),
\]
die Schranke \(\operatorname{rk}(R_p) \le t\).

**Hergeleitet (Lesart „generisch“).** Da \(\operatorname{rk}(R_p) \le t\) eine determinantiell abgeschlossene Bedingung auf \(V^*\setminus\{0\}\) ist, bedeutet „für generisches \(p\)“ im Funktionenkörper-Sinn das identische Verschwinden aller \((t+1)\times(t+1)\)-Minoren von \(R_p\) (lokal in \(p\)). Damit gilt \(\operatorname{rk}(R_p) \le t\) und insbesondere \(\operatorname{rk}(T_{p,v}) \le \operatorname{rk}(R_p) \le t\) für jedes Paar \((p,v)\) mit \(p(v)=0\) über jeder Körpererweiterung \(F/K\). Im Spezialfall \(t=0\) ist \(T_{p,v}\equiv 0\) auf der Inzidenzvarietät, \(K_0=K^r\), \(H=0\), und alle Aussagen gelten trivial. Im Folgenden sei \(t \ge 1\).

*(Hinweis: Wäre (S1)(5) über einem endlichen Körper \(K\) nur für \(K\)-rationale \(p\) bewiesen, folgte das Verschwinden der Minoren über \(K(p)\) nicht automatisch; §1 arbeitet aber ausdrücklich im gemeinsamen Funktionenkörper.)*

---

### 2. Fester Kern auf der linken Faser \(v^\perp\)

**Hergeleitet.** Sei \(v\) ein generischer Punkt von \(V\) und seien \(p_1, p_2 \in v^\perp\) zwei unabhängige generische Punkte über \(K(v)\). Im gemeinsamen Funktionenkörper \(F = K(v, p_1, p_2)\) gilt nach Voraussetzung:
\[
\operatorname{rk}(T_{p_1,v}) = \operatorname{rk}(T_{p_2,v}) = t, \qquad \operatorname{im}(T_{p_1,v}) \cap \operatorname{im}(T_{p_2,v}) = \{0\}.
\]
Für jeden Skalar \(\lambda \in F^\times\) (sogar schon \(\lambda = 1\), da \(p_1+p_2\) über \(K(v)\) ebenfalls generisch in \(v^\perp\) ist) gilt \(\operatorname{rk}(T_{p_1+\lambda p_2, v}) \le t\). Wegen der Direktheit der Bilder folgt aus
\[
T_{p_1,v}(c) + \lambda T_{p_2,v}(c) = 0 \iff T_{p_1,v}(c) = -\lambda T_{p_2,v}(c) \in \operatorname{im}(T_{p_1,v}) \cap \operatorname{im}(T_{p_2,v}) = \{0\}
\]
und \(\lambda \ne 0\), dass \(\ker(T_{p_1+\lambda p_2, v}) = \ker(T_{p_1,v}) \cap \ker(T_{p_2,v})\). Dimensionsvergleich liefert
\[
r - t \le r - \operatorname{rk}(T_{p_1+\lambda p_2, v}) = \dim_F\big(\ker(T_{p_1,v}) \cap \ker(T_{p_2,v})\big) \le \dim_F \ker(T_{p_1,v}) = r - t,
\]
also \(\ker(T_{p_1,v}) = \ker(T_{p_2,v}) =: \widetilde{K}\).

**Hergeleitet (Unabhängigkeit von \(p\) und Abstieg nach \(K(v)\)).**
- Die Kerne \(\ker(T_{p_1,v})\) und \(\ker(T_{p_2,v})\) sind bereits über \(K(v,p_1)\) bzw. \(K(v,p_2)\) definiert und stimmen über \(K(v,p_1,p_2)\) überein. Durch Vergleich ihrer eindeutigen reduzierten Zeilenstufenform (die bei Körpererweiterung unverändert bleibt) liegen alle Einträge in \(K(v,p_1) \cap K(v,p_2) = K(v)\). Somit existiert ein eindeutiger Unterraum \(K(v) \subseteq K(v)^r\) der Kodimension \(t\) mit \(\widetilde{K} = K(v)\otimes_{K(v)} F\).
- Wegen \(t \ge 1\) und \(\operatorname{im}(T_{p_1,v})\cap \operatorname{im}(T_{p_2,v})=\{0\}\) sind \(p_1, p_2\) linear unabhängig und bilden daher (da \(\dim v^\perp = 2\)) eine Basis von \(v^\perp\). Für **jedes** \(p = \alpha p_1 + \beta p_2 \in v^\perp \setminus \{0\}\) über jeder Erweiterung von \(F\) ergibt dieselbe Direktheitsüberlegung \(\ker(T_{p,v}) = \widetilde{K}\) und folglich \(\operatorname{rk}(T_{p,v}) = t\).
- Insbesondere gilt für jedes generische \(p \in v^\perp\) über \(K(v)\): \(\ker(T_{p,v}) = K(v)\otimes_{K(v)} K(v,p)\) und \(\operatorname{rk}(T_{p,v}) = t\).

*(Bemerkung: Dieselbe Rechnung trägt selbst dann, wenn \(p_1, p_2 \in v^\perp\) nur zwei spezielle Schnitte über einer Erweiterung \(L/K(v)\) mit Rang \(t\) und direkten Bildern sind, sofern \(\operatorname{rk}(T_{p_1+\lambda p_2,v}) \le t\) aus der Zariski-Generizität von (S1)(5) folgt; der Abstieg nach \(K(v)\) gelingt dann über einen generischen Schnitt \(p \in v^\perp\) mittels \(K(v,p)\cap L = K(v)\).) *

---

### 3. Verklebung über die gemeinsame Annullatorgerade und Abstieg auf \(K\)

**Hergeleitet.** Seien \(v, v' \in V\) zwei algebraisch unabhängige generische Vektoren über \(K\), und sei \(E = K(v, v')\). Da \(\dim V = 3\), schneiden sich \(v^\perp\) und \((v')^\perp\) in einer eindeutigen Gerade, aufgespannt vom Kreuzprodukt
\[
p = v \times v' = (v_2v'_3 - v_3v'_2,\; v_3v'_1 - v_1v'_3,\; v_1v'_2 - v_2v'_1) \in V^*_E \setminus \{0\}.
\]
In jeder Charakteristik (auch Char \(2\)) gelten \(p(v)=0\), \(p(v')=0\) und \(p \ne 0\) über \(E\). Prüfen der Dominanzen:
1. **\((v,v') \mapsto ([p],[v])\) ist dominant auf die Inzidenzvarietät \(I = \{([q],[w])\in\mathbb{P}(V^*)\times\mathbb{P}(V): q(w)=0\}\)** (sogar auf den affinen Kegel \(\{(q,w):q(w)=0\}\)): Zu beliebigem \((q_0,w_0)\) mit \(q_0\ne 0\), \(w_0\ne 0\), \(q_0(w_0)=0\) wähle man Koordinaten mit \(w_0=(1,0,0)\), also \(q_0=(0,a,b)\); dann erfüllt \(w'_0=(0,b,-a)\) die Gleichung \(w_0\times w'_0 = q_0\).
2. Ebenso ist **\((v,v') \mapsto ([p],[v'])\)** dominant auf \(I\), und **\((v,v') \mapsto [p]\)** ist dominant auf \(\mathbb{P}(V^*)\).
3. Bei festem \(v\) bildet \(v' \mapsto [v\times v']\) den Raum \(V\setminus Kv\) surjektiv auf \(\mathbb{P}(v^\perp)\) ab; daher ist \([p]\) generisch in \(\mathbb{P}(v^\perp)\) über \(K(v)\) und analog generisch in \(\mathbb{P}((v')^\perp)\) über \(K(v')\).

Da Skalieren von \(p\) weder Kerne noch Ränge ändert, folgt in \(E^r\):
- Aus (2): \(\operatorname{rk}(R_p) \le t\), also \(\dim_E \ker(R_p) \ge r - t\).
- Aus (3) und Abschnitt 2: \(\operatorname{rk}(T_{p,v}) = \operatorname{rk}(T_{p,v'}) = t\), \(\ker(T_{p,v}) = K(v)\otimes_{K(v)} E\) und \(\ker(T_{p,v'}) = K(v')\otimes_{K(v')} E\).
- Da \(\{v, v'\}\) eine Basis von \(\ker p\) ist, gilt \(\ker(R_p) = \ker(T_{p,v}) \cap \ker(T_{p,v'})\).

Dimensionsvergleich ergibt
\[
K(v)\otimes_{K(v)} E = \ker(T_{p,v}) = \ker(R_p) = \ker(T_{p,v'}) = K(v')\otimes_{K(v')} E.
\]
(Hinweis zur Formulierung in §1: „Abbildung auf die Inzidenzpaare \((p,v)\) bzw. \((p,v')\)“ ist leicht ungenau, weil \(v, v'\) nur die *Gerade* \([p]\) festlegen; mit \(p=v\times v'\) stimmt die Dominanz jedoch sogar auf dem affinen Inzidenzkegel, und projektiv auf \(I\) ohnehin.)

**Hergeleitet (Abstieg \(K(v)\cap K(v') = K\)).** Da \(K(v)\) und \(K(v')\) durch dieselbe rationale Unterraumkonstruktion aus \(v\) bzw. \(v'\) entstehen (konkret als Kern eines generischen \(p\in v^\perp\), der ja von \(p\) unabhängig ist), haben beide über \(K(v)\) bzw. \(K(v')\) eindeutige reduzierte Zeilenstufenformen \(M(v)\) und \(M(v')\) mit identischer Pivotmenge. Wegen der Gleichheit der Unterräume über \(E=K(v,v')\) gilt \(M(v)=M(v')\). In jedem Körper \(K\) (da \(K[v,v']\) faktoriell ist) gilt \(K(v)\cap K(v')=K\): Schreiben von \(a(v)/b(v)=c(v')/d(v')\) mit gekürzten Zählern und Nennern gibt \(a(v)d(v')=b(v)c(v')\), woraus \(b,d\in K^\times\) und durch Gradvergleich Konstanz folgt. Damit liegen alle Einträge von \(M\) in \(K\), und \(K_0 := \operatorname{rowspace}_K(M) \subseteq K^r\) ist ein fester \(K\)-Unterraum der Kodimension \(t\).

Für jedes generische \((p,v)\in I\) folgt damit \(\ker(T_{p,v}) = K_0 \otimes_K K(I)\).

**Hergeleitet (Charakterisierung über den spurfreien Raum).** Sei \(S_0 = \ker(\operatorname{tr}) \subset V^*\otimes V\) der spurfreie Raum (\(\dim S_0 = 8\)). Die spurfreien Rang-eins-Tensoren spannen \(S_0\) über **jedem** Körper \(K\) auf (inkl. Char \(2\), Char \(3\) und \(\mathbb{F}_2\)): Zu einer Basis \(e_1,e_2,e_3\) von \(V\) und Dualbasis \(e^1,e^2,e^3\) liegen die sechs Nebendiagonalen \(e^i\otimes e_j\) (\(i\ne j\)) sowie die beiden Elemente \((e^1+e^k)\otimes(e_1-e_k)\) (\(k=2,3\)) in \(S_0\) und sind \(K\)-rational; ihre Linearkombinationen erzeugen auch \(e^1\otimes e_1 - e^k\otimes e_k\) und damit ganz \(S_0\). (Präzisierung: Die Differenzen zweier Diagonalen sind selbst Rang \(2\), entstehen aber als Linearkombination von drei spurfreien Rang-eins-Tensoren.)

Für \(c\in K_0\) verschwindet die Polynomabbildung \((p,v)\mapsto T_{p,v}(c)\) am generischen Punkt der irreduziblen Varietät \(I\), also auf ganz \(I(\overline K)\), und damit auf dem linearen Spann \(S_0\). Umgekehrt verschwindet jedes \(c\in K^r\) mit \(T(s)(c)=0\) für alle \(s\in S_0\) am generischen Punkt von \(I\), liegt also in \((K_0\otimes_K K(I))\cap K^r = K_0\). Somit gilt
\[
K_0 = \{c \in K^r : \forall s \in S_0,\; T(s)(c)=0\}.
\]
Diese Charakterisierung ist bereits über \(K\) definiert, ersetzt aber nicht den vorherigen Nachweis, dass \(\operatorname{codim}_K K_0 = t\) ist.

---

### 4. Projizierter Basissatz, Quotient \(H\) und Injektivität von \(H\otimes v^\perp \to Q\)

**Hergeleitet.** Da \(\operatorname{tr}: V^*\otimes V \to K\) über jedem Körper surjektiv ist (z. B. \(\operatorname{tr}(e^1\otimes e_1)=1\)), ist die Sequenz \(0 \to S_0 \to V^*\otimes V \xrightarrow{\operatorname{tr}} K \to 0\) exakt (auch in Char \(3\)). Dualisieren mit \(Q\) ergibt die exakte Sequenz
\[
0 \to Q \xrightarrow{\iota} \operatorname{Hom}_K(V^*\otimes V, Q) \xrightarrow{\operatorname{res}} \operatorname{Hom}_K(S_0, Q) \to 0,
\]
wobei \(\iota(z)\) die reine Form \((p,v)\mapsto p(v)z\) ist.

Setze \(W := \Phi(K^r)\) und \(\Phi_0 := \operatorname{res}\circ \Phi\). Nach Abschnitt 3 gilt \(\ker(\Phi_0) = K_0\), also
\[
\dim\big(\operatorname{res}(W)\big) = \dim\operatorname{im}(\Phi_0) = r - \dim K_0 = t.
\]
Außerdem gilt \(\ker(\operatorname{res}|_W) = W\cap\iota(Q) = \Phi(K_0)\). Wegen \(\Phi(\Theta(z)) = \iota(z)\) liegt \(\iota(Q)\) in \(W\) (und \(\Theta(Q)\subseteq K_0\)), sodass \(\Phi(K_0) = \iota(Q)\) Dimension \(\dim Q\) hat. Damit liefert der Dimensionssatz exakt
\[
\dim W = \dim \iota(Q) + \dim\operatorname{res}(W) = \dim Q + t.
\]

Da \(\{\Phi(e_1),\ldots,\Phi(e_r)\}\) den Raum \(W\) aufspannt, existiert eine Teilmenge \(B_{\mathrm{idx}} \subseteq \{1,\ldots,r\}\) der Größe \(\dim Q + t\), sodass \(\{\Phi(e_i) : i \in B_{\mathrm{idx}}\}\) eine Basis von \(W\) bildet. Für \(U := \operatorname{span}_K\{e_i : i \in B_{\mathrm{idx}}\} \subseteq K^r\) ist \(\Phi|_U: U \xrightarrow{\sim} W\) ein Isomorphismus, und es gilt \(K^r = U \oplus \ker(\Phi)\). Wegen \(\ker(\Phi)\subseteq K_0\) liefert die Projektion \(P: K^r \to U\) längs \(\ker(\Phi)\) die Zerlegung ohne Änderung von \(T_{p,v}\):
- Der feste reine Koeffizientenraum \(U\cap K_0 = P(\Theta(Q))\) hat Dimension \(\dim \iota(Q) = \dim Q\) (die Abbildung \(P\circ\Theta: Q \to U\) bleibt injektiv).
- Der Quotient \(H := U / (U\cap K_0) \cong K^r / K_0 \cong W / \iota(Q)\) hat Dimension \(t\).
- Im echten Verfahren wird kein Term gestrichen; es wird lediglich in den Koordinatenraum einer Basis der *projizierten* Termabbildungen gewechselt.

**Hergeleitet (Injektivität von \(H\otimes v^\perp \to Q\)).** Für \(v\in V\) und \(p\in v^\perp\) ist \(p\otimes v \in S_0\), also verschwindet \(T_{p,v}\) auf \(K_0\) und faktorisiert über eine bilineare Abbildung \(H\times v^\perp \to Q\), die eine lineare Abbildung
\[
\Psi_v: H \otimes v^\perp \to Q, \qquad \bar c \otimes p \mapsto \bar T_{p,v}(\bar c),
\]
induziert. Bei generischem \(v\) (bzw. jedem \(v\), dessen Büschel \(v^\perp\) zwei Schnitte \(p_1,p_2\) mit Rang \(t\) und direkten Bildern besitzt) gilt:
- Da \(T_{p_i,v}\) über den \(t\)-dimensionalen Raum \(H\) faktorisiert und Rang \(t\) hat, ist \(\bar T_{p_i,v}: H \to Q\) für \(i=1,2\) injektiv.
- Wegen \(t\ge 1\) und \(\operatorname{im}(\bar T_{p_1,v})\cap\operatorname{im}(\bar T_{p_2,v})=\{0\}\) sind \(p_1,p_2\) linear unabhängig; wegen \(\dim V = 3\) (\(\dim v^\perp = 2\)) bilden sie eine Basis von \(v^\perp\).
- Aus \(\Psi_v(\bar c_1\otimes p_1 + \bar c_2\otimes p_2) = \bar T_{p_1,v}(\bar c_1) + \bar T_{p_2,v}(\bar c_2) = 0\) folgt durch Direktheit \(\bar T_{p_1,v}(\bar c_1) = \bar T_{p_2,v}(\bar c_2) = 0\) und durch Injektivität \(\bar c_1 = \bar c_2 = 0\).

Also ist \(\Psi_v: H\otimes v^\perp \to Q\) injektiv. (Präzisierung: Diese Aussage gilt für generisches \(v\), nicht automatisch für beliebige spezielle \(v\); für \(t=0\) ist sie wegen \(H=0\) trivial.)

---

### 5. Linksrang-eins-Terme im Basissatz

**Hergeleitet.** Ein Linksrang-eins-Term hat die Form \(L_i(p) = \alpha_i(p)\, x_i\) mit \(\alpha_i \in V\setminus\{0\}\) und \(x_i \in X^*\setminus\{0\}\), also \(Z_i(p,v) = \alpha_i(p)\,\Pi(x_i\otimes B_i(v))\). Bei generischem \(v\in V\) gilt (da \(\dim V = 3 > 1\)) \(v \notin K\alpha_i\), sodass die Einschränkung \(\alpha_i|_{v^\perp}\) nicht identisch null ist. Für zwei generische Schnitte \(p_1, p_2 \in v^\perp\) gilt daher \(\alpha_i(p_1)\ne 0\) und \(\alpha_i(p_2)\ne 0\). Damit sind
\[
Z_i(p_1,v) = \alpha_i(p_1)\,\Pi(x_i\otimes B_i(v)) \in \operatorname{im}(T_{p_1,v})
\quad\text{und}\quad
Z_i(p_2,v) = \alpha_i(p_2)\,\Pi(x_i\otimes B_i(v)) \in \operatorname{im}(T_{p_2,v})
\]
von null verschiedene Vielfache voneinander. Wegen der Direktheit \(\operatorname{im}(T_{p_1,v})\cap\operatorname{im}(T_{p_2,v})=\{0\}\) folgt \(\Pi(x_i\otimes B_i(v))=0\). (Die im Text zusätzlich erwähnte Bedingung „gleiche Kerne“ wird hierfür nicht einmal benötigt.) Da \(v \mapsto \Pi(x_i\otimes B_i(v))\) linear ist und generisch verschwindet, verschwindet sie identisch auf \(V\), also \(\Phi(e_i) = Z_i \equiv 0\) in \(W\). Auch Linksrang-null-Terme haben \(\Phi(e_i)=0\). Daher kann kein Term mit Linksrang \(\le 1\) in einer Basis von \(W\) vorkommen; im Basissatz bleiben nur Linksränge \(2\) und \(3\).

---

## Abbruch

Die Prüfung endet auftragsgemäß nach dieser einen Frage zu §1. Die Abschnitte §§2–6 der Übergabe wurden nicht gegengelesen.
