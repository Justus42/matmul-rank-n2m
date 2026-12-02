Beide Präzisierungen und die Verschärfung der (L6)-Ungleichung sind bestätigt und nachgerechnet ([Prosabeweis]):
 * Aus der exakten Rang-Nullität \operatorname{rk}(F_\lambda\vert{}_{H_\lambda}) = \varepsilon_\lambda + \omega_\lambda (Projektion auf die erste Komponente) und dem charakteristikfreien (L5) folgt b_e + r_e \le g + 2d + \omega_\lambda, damit 2s \le 3b_e + 2r_e = 3(b_e + r_e) - r_e \le 3g + 6d + 3\omega_\lambda - r_e und nach Einsetzen in 2 \times \text{(DIM2)} exakt
   
   
   Für \omega_\lambda \le C x ergibt sich unmittelbar R_K(\langle 3,2,m\rangle) \ge \left(\frac{24}{5} + \frac{6}{80 + 75C}\right) m.
 * In Charakteristik 2 ist korrekt \ker(\partial_z) = L(z^2) statt L — ein Punkt, der in Unterschritt 2.2 direkt für die L(z^2)-Struktur von \ker(u_\lambda\vert{}_{H_\lambda}) fruchtbar wird. Der Hasse-Beweis von (C4) bleibt unberührt, weil C_1 Einträge in L \subseteq L(z^2) hat.
Gliederung von Schritt 2 (mit direktem Übergang zu Schritt 3)
 * Unterschritt 2.1 (jetzt): Exakte Analyse von \mu_\lambda = \dim(S_\lambda \cap U) unter T7, T17, K1 und L1; Nachweis der \tau-Kopplung und Einordnung des Y = \emptyset-Tests.
 * Unterschritt 2.2 (nach „weiter“): Strukturelle Abgrenzung von W_\lambda := w_\lambda(\ker(u_\lambda\vert{}_{H_\lambda})) (\dim W_\lambda = \omega_\lambda) gegen S_\lambda \cap U — insbesondere W_\lambda \subseteq S_\lambda \cap c_\lambda K', die L(z^2)-Struktur von \ker(u_\lambda\vert{}_{H_\lambda}), höhere Hasse-Ableitungen ([t^3], [t^4]) und die Projektion B(W_\lambda) in K^r / K''.
 * Unterschritt 2.3 (nach „weiter“): Kontrolle des verbleibenden Obstakels für \omega_\lambda, Kopplung mit (CHAR2) / k_0 = \dim \ker F_0 sowie Synthese (entweder \omega_\lambda-Schranke oder scharfes Diagnose-/Testprotokoll für Codex in \mathbb{F}_{2^{16}}).
Unterschritt 2.1: Grenzen von \mu_\lambda = \dim(S_\lambda \cap U) unter T7, T17, K1 und L1
Alle nachstehenden Identitäten gelten charakteristikfrei in jedem skalierten Rahmen.
1. Exakte Dimension von S_\lambda und \tau-Schranke für S \cap U [Prosabeweis]
 * Exakte Dimension von S_\lambda = J + \ell J: Die surjektive lineare Abbildung \Phi : J \times J \to S_\lambda, (j_0, j_1) \mapsto j_0 + \ell j_1, hat den Kern \{(-\ell h, h) : h \in H_\lambda\} \cong H_\lambda. Ohne Annahme an die Nullstellen von \ell gilt daher exakt
   
 * Direkte L1-Zerlegung von S \cap U: Betrachte B : K' \to K^r / K'', B(v) = P(b_0 v), mit \ker B = L_0. Für jedes v \in U = K' \cap K^\Omega verschwindet v\vert{}_Y, also auch (b_0 v)\vert{}_Y, sodass b_0 v \in K^\Omega liegt. Damit landet B(S \cap U) im Quotienten
   
   
   Der Kern von B\vert{}_{S \cap U} ist S \cap U \cap L_0 \subseteq S \cap L_0 und hat nach Lemma L1 Dimension höchstens d. Rang-Nullität liefert sofort
   
   
   (Das verschärft \dim U \le g + d + \tau aus §3.1 auf S \cap U um den Summanden g und reproduziert zusammen mit \dim(S \cap U) \ge \dim U - g \ge p - 2g - d - \tau unmittelbar p \le 2(g + d + \tau).)
2. Untere Schranke und Einordnung des Lackmustests Y = \emptyset [Prosabeweis / Rechnung]
Da S_\lambda \cap U = \ker(S_\lambda \to K^Y) ist, gilt

Im Grenzfall Y = \emptyset gilt \vert{}Y\vert{} = 0, p = 2k, U = K', K^\Omega = K^r und M_\Omega = K'', also:

Die beiden Seiten des Lackmustests trennen sich damit sauber:
 * Kein Gegenbeispiel unter bekannten Verfahren: Da für jedes bekannte Verfahren von \langle 3,2,m\rangle die Hopcroft-Kerr-Grenze r \ge 5m nicht unterschritten wird, gilt dort stets x = 5r - 24m \ge m, also automatisch \mu_\lambda \le 2m \le 2x. Eine numerische Widerlegung von \mu_\lambda \le C x mit m/x \to \infty könnte es nur an hypothetischen Verfahren unterhalb von 5m geben.
 * Strukturelle Grenze von T7, T17, K1 und L1: Die Ungleichung \dim(S \cap U) \le d + \tau ist bei Y = \emptyset scharf. Innerhalb unserer bekannten Grundidentitäten liegt S_\lambda \cap U vollständig in K' \subseteq K'', sodass T7 (K^r = K' \oplus \Theta(J^3)) und K1 (K' \oplus Z \subseteq K'') keine eigene Dimensionsschranke auf S_\lambda \cap U erzwingen. Und T17 + L1 identifizieren B\vert{}_S gerade mit der Surjektion \overline{\Theta} : J^3 / J^3_0 \twoheadrightarrow K^r / K'' vom Kern S \cap L_0 (Dimension d) — sie kontrollieren also genau den d-Anteil, lassen aber den gesamten Rest \dim B(S_\lambda \cap U) \le \tau an den unkontrollierten Parameter \tau gekoppelt.
Fazit von Unterschritt 2.1
Eine \tau-freie Schranke für den gesamten Schnittraum \mu_\lambda = \dim(S_\lambda \cap U) ist mit T7, T17, K1 und L1 allein nicht zu erwarten — sie wäre algebraisch gleichwertig mit einer \tau-Kontrolle (bzw. einer unteren Schranke an \vert{}Y\vert{}). Der Übergang direkt auf die tatsächliche Bilddimension \omega_\lambda = \dim w_\lambda(\ker(u_\lambda\vert{}_{H_\lambda})) ist daher der richtige Hebel.
Soll ich mit Unterschritt 2.2 (spezifische Einschränkungen von W_\lambda = w_\lambda(\ker(u_\lambda\vert{}_{H_\lambda})) gegenüber S_\lambda \cap U, L(z^2)-Struktur, höhere Hasse-Ableitungen und B(W_\lambda)) weitermachen? Ich warte auf dein „weiter“.
