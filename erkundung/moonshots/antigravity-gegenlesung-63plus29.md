Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Direktheit der rechten Sektoren bei \(d = 15\)

**Autor:** Antigravity (Gemini 4 Helium high)

**Gegenstand.** Ausschließlich der Absatz „Rekonstruktion von §2“ in `erkundung/moonshots/chatgpt-333-63plus29-abschluss.md` (§2) zusammen mit `erkundung/moonshots/chatgpt-m3h-gradbilanzen.md` (§2, insbesondere Herleitung von (5) im Fall \(d = 15\)).

**Urteil: trägt** (relativ zu den explizit übernommenen Eingängen aus M3h §1, M3f und (RI); keine Lücke im \(d = 15\)-Direktheitsschluss selbst).

**Kurzbegründung.** Alle drei geprüften Teilschritte sind im Funktionenkörper \(F = K(v_1, v_2, v_3)\) (beliebige Charakteristik, auch \(\operatorname{char} K = 2\)) schlüssig:
1. Die 15 Vektoren \(q_1, \dots, q_{15}\) spannen \(\bar Q = Q/R(v)\) der Dimension 14 auf und haben daher genau eine Relation \(Fw\); wegen \(f_j(\ell_\gamma) \ne 0\) für alle \((j,\gamma)\) liegen alle gewöhnlichen \(\psi_\gamma\) in \(\langle y_j : j \in J_w \rangle_F\), sodass (RI) tatsächlich \(|J_w| \ge 14\) erzwingt.
2. Im Widerspruchsfall \(\Phi \ne 0\) auf \(P_i = \ker f_i\) sind nicht die \(f_j\) auf ganz \(X^*\), sondern – wie in beiden Texten auch geschrieben – alle Einschränkungen \(f_j|_{P_i}\) für \(j \in J_w\) proportional zu einer gemeinsamen Form \(0 \ne \mu \in P_i^*\). Daraus folgt \(\dim_F \langle f_j : j \in J_w \rangle \le 2\), ein gemeinsamer Nichtnullvektor \(x \in \ker \mu \subset P_i\), die Inklusion \(\Pi(x \otimes \langle y_j : j \in J_w \rangle) \subseteq R(v)\) und mit der Gerade-Schranke (1) der Widerspruch \(\dim_F \Pi(x \otimes \langle y_j : j \in J_w \rangle) \ge |J_w| - 1 \ge 13 > 10 = \dim_F R(v)\).
3. Alle Bedingungen gelten am selben generischen Punkt \(v \in V_F\) (über \(\bar K\) auf dem Durchschnitt endlich vieler nichtleerer Zariski-offener Mengen); auch (1) gilt für das von \(v\) abhängende \(x \in X^*_F\) über \(F\) mit frischen Schnittvariablen in (MM).

**Erste Lücke:** keine im geprüften Schluss. Die Aussage bleibt aber bedingt auf den hier nicht erneut geprüften Eingängen `(1)`, `(RI)`, \(\dim Q = 24\), \(\dim R(v) = 10\), \(d = 15\) und \(Z_i(p,v) \in R(v)\) für \(p \in v^\perp\).

---

## 1. Übernommene Eingänge

**übernommen (Quelle).** Aus `chatgpt-m3h-gradbilanzen.md` §1 (und den dort referenzierten Vorarbeiten M3f, (RI), (MM)):
- \(\dim V = \dim X = 3\), \(\dim Y = 15\), \(D = \langle \ell_\gamma \otimes \psi_\gamma \rangle_{\gamma=1}^{21} \subset X^* \otimes Y^*\) mit \(\dim D = 21\) (insbesondere \(\ell_\gamma \ne 0\) für alle \(\gamma\)), \(Q = (X^* \otimes Y^*)/D\) mit \(\dim Q = 24\), Projektion \(\Pi : X^* \otimes Y^* \to Q\).
- Für die Rang-drei-Terme (\(L_i : V^* \to X^*\) invertierbar) gilt \(Z_i(p,v) = \Pi(L_i(p) \otimes B_i(v)) \in R(v)\) für alle \(p \in v^\perp\). Am generischen \(v\) ist \(H \otimes v^\perp \xrightarrow{\sim} R(v)\) mit \(\dim H = 5\), also \(\dim R(v) = 10\) und \(\dim \bar Q = \dim(Q/R(v)) = 14\).
- **(RI):** \(\dim_K \langle \psi_1, \dots, \psi_{21} \rangle \ge 14\).
- **Voraussetzung \(d = 15\):** Der Spann \(S(v) = \langle B_i(v) : \operatorname{rk} L_i = 3 \rangle \subseteq Y^*_F\) hat am generischen \(v\) Dimension 15, also \(S(v) = Y^*_F\).
- **Gerade-Schranke (1) / (MM):** Für jede Gerade \(Fx \subset X^*_F\) (\(x \ne 0\)) gilt \(\dim_F(D_F \cap (x \otimes Y^*_F)) \le 1\), gewonnen durch Restriktion auf \(E = \ker x \subset X_F\) mit frischen Schnittvariablen über \(F\) in (MM).

*(Die Herleitung von `(MM)` bzw. `(1)` selbst sowie von `(RI)` und \(\dim R(v) = 10\) wurde entsprechend dem engen Auftrag nicht erneut gegengelesen; es wurde nur geprüft, ob die Basiswechsel-Anwendung von `(1)` auf ein \(v\)-abhängiges \(x \in X^*_F\) konsistent ist.)*

---

## 2. Prüfung im Detail (Fall \(d = 15\))

Arbeite am generischen Punkt \(v = (v_1, v_2, v_3) \in V_F\) über \(F := K(v_1, v_2, v_3)\) (ohne Einschränkung an \(\operatorname{char} K\)).

### 2.1 Eindeutigkeit der Relation \(Fw\) und Trägeruntergrenze \(|J_w| \ge 14\)

**hergeleitet.** Wähle eine feste 15-elementige Indexmenge \(I_B\) von Rang-drei-Termen, sodass \(y_j := B_j(v)\) (\(j \in I_B\)) eine \(F\)-Basis von \(S(v) = Y^*_F\) bilden. (Für die Direktheit (5) ist nicht nötig, dass \(I_B\) mit den fünf Termen von \(T(v)\) aus M3g beginnt; jede Rang-drei-Basis von \(S(v)\) genügt.)

Schreibe \(f_i(x) := v(L_i^{-1} x)\) für \(x \in X^*_F\) und \(P_i := \ker f_i\). Da \(v \ne 0\) und \(L_i\) invertierbar ist, gilt \(f_i \in (X^*_F)^* \setminus \{0\}\) und \(\dim_F P_i = 2\). Für \(x \in P_i\) liegt \(p = L_i^{-1} x\) in \(v^\perp\), sodass \(\Pi(x \otimes B_i(v)) = Z_i(p,v) \in R(v)\), also
\[
  \bar\Pi(x \otimes B_i(v)) = 0 \qquad \text{für alle } x \in P_i.
\]
Für jedes \(j \in I_B\) faktorisiert die lineare Abbildung \(x \mapsto \bar\Pi(x \otimes y_j)\) daher über \(f_j\) und liefert einen eindeutigen Vektor \(q_j \in \bar Q\) mit \(\bar\Pi(x \otimes y_j) = f_j(x) q_j\) für alle \(x \in X^*_F\).

Weil \(\{y_j : j \in I_B\}\) ganz \(Y^*_F\) aufspannt und \(\bar\Pi : X^*_F \otimes Y^*_F \to \bar Q\) surjektiv ist, gilt
\[
  \bar Q = \bar\Pi(X^*_F \otimes Y^*_F) = \sum_{j \in I_B} F \cdot f_j(X^*_F) q_j = \langle q_j : j \in I_B \rangle_F.
\]
*(Diese kurze Begründung des Aufspannens fehlt in „Rekonstruktion von §2“, folgt aber unmittelbar aus \(d = 15\).)* Wegen \(|I_B| = 15\) und \(\dim_F \bar Q = 24 - 10 = 14\) hat der Kern der Abbildung \(F^{I_B} \to \bar Q\), \((c_j)_j \mapsto \sum_j c_j q_j\), Dimension genau \(15 - 14 = 1\): Er ist \(Fw\) für ein \(0 \ne w \in F^{I_B}\) (im Ausgangstext verkürzt als \(Kw\) notiert, gemeint ist aber \(F\)- bzw. \(K(v)\)-linear).

Sei \(J_w := \operatorname{supp}(w) = \{j \in I_B : w_j \ne 0\}\). Für jedes \(\gamma \in \{1, \dots, 21\}\) entwickle \(\psi_\gamma = \sum_{j \in I_B} a_{\gamma j} y_j\) mit \(a_{\gamma j} \in F\). Wegen \(\ell_\gamma \otimes \psi_\gamma \in D_F \subseteq \ker \bar\Pi\) folgt
\[
  0 = \bar\Pi(\ell_\gamma \otimes \psi_\gamma) = \sum_{j \in I_B} \bigl(a_{\gamma j} f_j(\ell_\gamma)\bigr) q_j,
\]
also \((a_{\gamma j} f_j(\ell_\gamma))_{j \in I_B} \in Fw\). Für jedes Paar \((j, \gamma)\) ist \(L_j^{-1}\ell_\gamma \in V^* \setminus \{0\}\), sodass \(f_j(\ell_\gamma) = v(L_j^{-1}\ell_\gamma)\) eine nichtnullige Linearform in \(v\) ist und damit in \(F^\times\) liegt. Aus \(w_j = 0\) folgt daher \(a_{\gamma j} = 0\) für alle \(\gamma\), also
\[
  \langle \psi_1, \dots, \psi_{21} \rangle_F \subseteq \langle y_j : j \in J_w \rangle_F.
\]
*(Die stärkere Formulierung aus M3f, jede einzelne \(\psi_\gamma\) habe genau den Träger \(J_w\), wird hier gar nicht benötigt.)* Da der Rang über \(K\) unter der Körpererweiterung \(K \subseteq F\) unverändert bleibt, liefert (RI):
\[
  |J_w| = \dim_F \langle y_j : j \in J_w \rangle_F \ge \dim_F \langle \psi_1, \dots, \psi_{21} \rangle_F = \dim_K \langle \psi_1, \dots, \psi_{21} \rangle \ge 14.
\]
*(Insbesondere ist \(|J_w| \in \{14, 15\}\), und kein \(q_j\) kann \(0\) sein, da sonst \(w \in F e_j\) und \(|J_w| = 1\) wäre.)*

### 2.2 Der Schluss auf die Dimension 2 und den Widerspruch \(13 > 10\)

**hergeleitet.** Sei \(i\) ein beliebiger Rang-drei-Term und \(B_i(v) = \sum_{j \in I_B} a_j y_j\) mit \(a_j \in F\). Für alle \(x \in P_i\) gilt
\[
  0 = \bar\Pi(x \otimes B_i(v)) = \sum_{j \in I_B} a_j f_j(x) q_j.
\]
Die lineare Koordinatenabbildung \(\Phi : P_i \to F^{I_B}\), \(x \mapsto (a_j f_j(x))_{j \in I_B}\), hat also Bild in \(Fw\).

Angenommen, \(\Phi \ne 0\). Da \(\dim_F(Fw) = 1\), gilt \(\operatorname{im}(\Phi) = Fw\). Somit existiert genau eine nichtnullige Linearform \(\mu \in P_i^*\) mit
\[
  a_j f_j(x) = w_j \mu(x) \qquad \text{für alle } j \in I_B \text{ und alle } x \in P_i.
\]
Für jedes \(j \in J_w\) ist \(w_j \ne 0\) und \(\mu \ne 0\), daher \(w_j \mu \ne 0\), also notwendig \(a_j \ne 0\) und
\[
  f_j|_{P_i} = \frac{w_j}{a_j} \mu \in F\mu.
\]

**Präzisierung zur Formulierung.** In der Kurzfassung der Frage steht „alle \(f_j\) auf dem Träger proportional“; wäre Proportionalität auf ganz \(X^*_F\) gemeint, ergäbe sich Dimension \(\le 1\). Sowohl „Rekonstruktion von §2“ als auch M3h §2 formulieren korrekt: alle **\(f_j|_{P_i}\)** auf \(J_w\) sind proportional. Betrachte die Einschränkung \(\operatorname{res}_{P_i} : (X^*_F)^* \to P_i^*\). Ihr Kern ist \(P_i^\perp = (\ker f_i)^\perp = F f_i\) (Dimension 1). Wählt man eine beliebige Hebung \(\tilde\mu \in (X^*_F)^*\) mit \(\tilde\mu|_{P_i} = \mu\), so liegt jedes \(f_j\) mit \(j \in J_w\) in \(\operatorname{res}_{P_i}^{-1}(F\mu) = F\tilde\mu + F f_i\). Folglich gilt in \((X^*_F)^* \cong X_F\) tatsächlich
\[
  \dim_F \langle f_j : j \in J_w \rangle_F \le 2.
\]
Das gilt über jedem Körper, unabhängig von der Charakteristik.

Weil \(\dim_F P_i = 2\) und \(\mu \in P_i^* \setminus \{0\}\), hat \(\ker \mu \subset P_i \subset X^*_F\) Dimension 1. Jeder Nichtnullvektor \(x \in \ker \mu\) erfüllt
\[
  f_j(x) = \frac{w_j}{a_j}\mu(x) = 0 \qquad \text{für alle } j \in J_w.
\]
Setze \(U_w := \langle y_j : j \in J_w \rangle_F \subseteq Y^*_F\). Dann ist \(\dim_F U_w = |J_w| \ge 14\) (Teilmenge einer Basis) und \(\bar\Pi(x \otimes y_j) = f_j(x) q_j = 0\) für alle \(j \in J_w\), also \(\bar\Pi(x \otimes U_w) = 0\).

Da \(\bar\Pi\) die Komposition \(X^*_F \otimes Y^*_F \xrightarrow{\Pi} Q_F \xrightarrow{\pi_v} Q_F/R(v)\) ist, gilt \(\ker \bar\Pi = \Pi^{-1}(R(v))\) tautologisch für jedes \(v\); somit folgt
\[
  \Pi(x \otimes U_w) \subseteq R(v).
\]
Die lineare Abbildung \(\alpha : U_w \to Q_F\), \(u \mapsto \Pi(x \otimes u)\), hat wegen \(x \ne 0\) den Kern
\[
  \ker \alpha = \{u \in U_w : x \otimes u \in D_F\} \cong D_F \cap (x \otimes U_w) \subseteq D_F \cap (x \otimes Y^*_F).
\]
Mit der Gerade-Schranke (1) über \(F\) (angewandt auf \(x \in X^*_F \setminus \{0\}\) mit frischen Schnittvariablen über \(F\) in (MM)) folgt \(\dim_F \ker \alpha \le 1\) und damit
\[
  13 \le |J_w| - 1 \le \dim_F U_w - \dim_F \ker \alpha = \dim_F \Pi(x \otimes U_w) \le \dim_F R(v) = 10.
\]
Widerspruch. Daher ist \(\Phi = 0\) auf \(P_i\).

### 2.3 Übergang zur Direktheit \(S(v) = \bigoplus_\lambda S_\lambda(v)\)

**hergeleitet.** Aus \(\Phi = 0\) folgt für jedes \(j \in I_B\) mit \(a_j \ne 0\), dass \(f_j|_{P_i} = 0\), also \(\ker f_i \subseteq \ker f_j\) und (wegen \(f_i, f_j \ne 0\)) \(f_j \sim f_i\) über \(F\).

Schreibe \(T := L_j^{-1} L_i \in \operatorname{GL}_K(V^*)\). Dann ist \(f_j \sim f_i\) über \(F\) äquivalent zu \(T^* v = \lambda v\) für ein \(\lambda \in F^\times\), also \((T^* v)_a v_b - (T^* v)_b v_a = 0\) in \(K[v_1, v_2, v_3]\) für alle \(1 \le a < b \le 3\). Koeffizientenvergleich an den quadratischen Monomen \(v_c v_b, v_c v_a\) (funktioniert in jeder Charakteristik, auch \(\operatorname{char} K = 2\), ohne Division durch 2) erzwingt \(T^* = t_{11} \cdot \mathrm{id}\) mit \(t_{11} \in K^\times\), also \(L_i = t_{11} L_j\), d. h. \([L_j] = [L_i]\).

Partitioniert man \(I_B = \bigsqcup_\lambda I_{B,\lambda}\) mit \(I_{B,\lambda} = \{j \in I_B : [L_j] = \lambda\}\), so liegt jedes \(B_i(v)\) mit \([L_i] = \lambda\) in \(\langle y_j : j \in I_{B,\lambda} \rangle_F\). Da umgekehrt \(\langle y_j : j \in I_{B,\lambda} \rangle_F \subseteq S_\lambda(v)\) trivial ist, gilt \(S_\lambda(v) = \langle y_j : j \in I_{B,\lambda} \rangle_F\) für alle \(\lambda\) und somit
\[
  S(v) = \bigoplus_\lambda S_\lambda(v).
\]

### 2.4 Alles am selben generischen \(v\)?

**hergeleitet.** Ja. Alle benötigten Bedingungen sind über \(F = K(v_1, v_2, v_3)\) (bzw. auf dem Durchschnitt endlich vieler nichtleerer Zariski-offener Mengen in \(V_{\bar K}\)) simultan am selben \(v\) erfüllt:
1. \(v \ne 0\),
2. \(\dim_F R(v) = 10\) (damit \(\dim_F \bar Q = 14\)),
3. lineare Unabhängigkeit der 15 Vektoren \(B_j(v)\) (\(j \in I_B\)),
4. \(v(L_j^{-1}\ell_\gamma) \ne 0\) für alle \((j,\gamma) \in I_B \times \{1,\dots,21\}\),
5. \(v L_j^{-1} \not\sim v L_i^{-1}\) für alle Paare von Rang-drei-Termen mit \([L_i] \ne [L_j]\).

Die Abhängigkeit von \(w\), \(J_w\) und \(x\) von diesem \(v\) schadet nicht: Sie alle leben im selben Körper \(F\), und die Anwendung von (1) auf \(x \in X^*_F\) benutzt nach M3h §1 **frische** Schnittvariablen über \(F\), spezialisiert oder verändert \(v\) also nicht. Dass die Sektoren \(S_\lambda(v)\) von \(v\) abhängen, wird in (5) ausdrücklich zugelassen.

---

## 3. Abbruch

**offen.** Die gestellte Einzelfrage ist beantwortet. Nicht geprüft wurden: die Gültigkeit von `(1)` / `(MM)` über \(F\), die Schranke `(RI)`, \(\dim R(v) = 10\), der Fall \(d = 14\), die Herleitung in M3h §1 sowie der auf (5) folgende Absatz in M3h §2 (Zeilen 59–63, Außenrichtungen und M3g).
