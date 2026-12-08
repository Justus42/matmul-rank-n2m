Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung des Bauplans für die Rückkehrkette

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, Zweig `main`, Lesestand `640334a1c6df64143fda06dc60b769af3aeae880`. Auftrag: `erkundung/char2-allgemein/auftrag-chatgpt-gegenlesung-bauplan.md`. Rahmen: SC, FE, Brent-Identitäten, Charakteristik zwei; sämtliche nachfolgenden Raumdimensionen über \(F=F_0(z)\), sofern nicht ausdrücklich anders bezeichnet.

**hergeleitet (Prosa)** — Ergebnis: **Teilfrage 1: trägt. Teilfrage 2: trägt.** Die Darstellung als Skalenerweiterung von \(G_0\) kann in der geprüften Kette durch die Stabilität des konstanten Liftsystems ersetzt werden. Die lineare Abbildung über \(\kappa\) liefert H2 unmittelbar und erhält auch die Zwischenschranken (11). Zwei Präzisierungen für die Umsetzung: Die Eliminierung der Skalenerweiterung betrifft hier \(G_0\), nicht die generische Richtungswahl in RET (21); und \(q_z\eta'\in J\) folgt allein aus der Eingabedomäne, nicht aus einer Ableitungsstabilität von \(J\) oder \(H\).

## 1. Konstanz ohne Skalenerweiterung — trägt

### 1.1 Ersatz für den konstanten Eingaberaum

**übernommen (Quelle)** — DK §3.2, (10)–(12), und RET §2.1 vor (4): Für \(h=q_z\xi\) wird \(h\in E_0\) durch ein konstantes lineares System für \((\xi,\eta_1,\eta_2)\) beschrieben. Die beiden \(\eta_i\) sind die Eingaben der Lifts \(a_i h=q_z\eta_i\). Es handelt sich um die vollen Fehlerkerne, einschließlich Y, nicht nur um die Ω-Fehlerkerne.

**hergeleitet (Prosa)** — Sei \(V\) der rechte Eingaberaum über F und \(\mathcal L\subset V^3\) der Lösungsraum des konstanten Systems über F. Man kann den Ersatz vollständig über F formulieren:

\[
 q_z\xi\in E_0\quad\Longleftrightarrow\quad
 \exists\eta_1,\eta_2:\ (\xi,\eta_1,\eta_2)\in\mathcal L.\tag{B1}
\]

**hergeleitet (Prosa)** — Die konkrete Matrix für \(\mathcal L\) besteht aus den folgenden konstanten Gleichungen (jeweils auf dem angegebenen Träger):

\[
\begin{aligned}
 A_0p\xi+B_0q_{\rm raw}\xi&=0 &&(\Omega),\\
 p\eta_i&=B_iF_\Omega(\xi) &&(\Omega),\\
 q_{\rm raw}\eta_i&=A_iF_\Omega(\xi) &&(\Omega),\\
 p\eta_i&=a_ip\xi &&(Y),\\
 q_{\rm raw}\eta_i&=a_iq_{\rm raw}\xi &&(Y),\qquad i=1,2.
\end{aligned}
\]

**hergeleitet (Prosa)** — Auf jeder Ω-Stelle ist nach SC mindestens einer der konstanten Koeffizienten \(A_0,B_0\) ungleich null. Man definiert \(F_\Omega(\xi)\) dort durch \((p\xi)/B_0\), falls \(B_0\ne0\), andernfalls durch \((q_{\rm raw}\xi)/A_0\). Diese Wahl hängt nur von der Stelle ab, nicht von \(\xi\) oder z. So erhält man sogar eine Abbildung mit konstanter Matrix auf dem gesamten Eingaberaum; auf dem Kern von DK (10) gelten die Identitäten DK (11). Eine Basiswahl im Kern von (10) ist nicht erforderlich. Auf Y sind die auftretenden \(a_i\) nach FE konstant. Die Äquivalenz (B1) ist genau die notwendige und hinreichende Liftbeschreibung aus DK §3.2 und RET §2.1.

**hergeleitet (Prosa)** — Für jede konstante Matrix C und jede Hasse-Ordnung j gilt koordinatenweise

\[
 (Cx)^{[j]}=C x^{[j]}.
\]

Damit bleiben die Lösungen von \(\mathcal L\) bei gleichzeitiger Hasse-Ableitung aller drei Eingaben Lösungen. Hat \(\xi\) Liftzeugen \(\eta_1,\eta_2\), so hat \(\xi^{[j]}\) die Liftzeugen \(\eta_1^{[j]},\eta_2^{[j]}\). Aus (B1) folgt daher

\[
 q_z\xi\in E_0\quad\Longrightarrow\quad q_z\xi^{[j]}\in E_0.\tag{B2}
\]

**hergeleitet (Prosa)** — Zugleich vertauscht \(F_\Omega\) mit diesen Hasse-Ableitungen. Das sind die beiden im Bauplan genannten Eigenschaften. Es wird insbesondere nicht behauptet, dass \((q_z\xi)^{[j]}\in E_0\) gilt; abgeleitet werden die Eingaben, nicht die bewegten Vektoren. Die Eindeutigkeit der Lifts folgt weiterhin aus der Injektivität von \(q_z\) (RET §1.1), ist aber für die Existenz der abgeleiteten Liftzeugen nicht erforderlich.

### 1.2 Stellenprüfung

**hergeleitet (Prosa)** — Die folgende Prüfung erfasst auch die Dimensionszählungen und die Nebenabschätzung SQ innerhalb der freigegebenen Abschnitte.

| Stelle | Verwendung der Konstanz bzw. der Räume | Bedarf an einem Raum über \(F_0\)? |
|---|---|---|
| DK §3.2, (10)–(12), Absatz nach (12) | Konstantes System; Projektion der Liftzeugen; Darstellung als Skalenerweiterung und daraus Hasse-Stabilität. | Nur die Darstellung selbst erwähnt \(G_0\) über \(F_0\); (B1)–(B2) ersetzen sie. |
| DK §3.3, (13), (14), DK1 | Hasse-Ordnung zwei, Vertauschung mit \(F_\Omega\), Zugehörigkeit \(q_z\xi_i^{[2]}\in E_0\); konstante Y-Gleichungen. | Nein. |
| DK §3.3, DK2, (15) | Kodimension von \(E_0\) in E, Komponentenfehler und Rang von w. | Nein, alle Ränge über F. |
| RET §2.1, vor (4), (4)–(7) | Vollständige Beschreibung von \(\mathscr D_0\); erster abgeleiteter Eingabelift. | Nein, (B1)–(B2) und konstante Y-Gleichungen genügen. |
| RET §2.1, (8) | Zweiter abgeleiteter Eingabelift in \(E_0\); Hasse-Identität auf Ω und Y. | Nein. |
| RET §2.1, vor H1 und H1 | \((Dw(f))'=Dw(f^\sharp)\) durch Konstanz von \(B_i,F_\Omega\); daraus Stabilität des Bildes. | Nein. |
| RET §2.2, KJ, (9)–(11) | Brent-/Θ-Trennung; Quotientenabbildung, Injektivität und Dimensionszählung. | Nein. |
| RET §2.3, (12), H2, H3 und Zwischenabschätzungen | Kodimension \(\alpha\) in \(E_0\), Schnitte mit W, H, J; Bild- und Quotientenränge. | Nein, alles über F. |
| RET §3.1, (15)–(17) | \(E_0^3\), \(\mathcal Q_0\), \(\mathcal M\), \(F_i,M_i\); gewöhnliche Rang-Nullität und Schnittdimensionen. | Nein. |
| RET §3.2, (18), (19), RET0 | Rückkehrtripel, Kosten des Y-Fehlers, Injektivität der Multiplikation mit \(c_i^2\), H2. | Nein. |
| RET §3.3, (20)–(22), RET-c/RET-v, SQ | Fehlerbilddimensionen, Richtungsrang und abschließende Budgetrechnung. | Nein für \(G_0\). Zur gesonderten Richtungswahl siehe unten. |

**hergeleitet (Prosa)** — Insbesondere ist \(N_0=N-a_*\) die F-Dimension von \(E_0\); k ist die F-Dimension von \(\mathscr D_0\). In RET (12), (15), (16), (17), (18), (20) und SQ wird keine Dimension eines über \(F_0\) definierten Eingaberaums mit einer F-Dimension identifiziert. Auch die Wahl eines festen Index i in RET §3.1 benötigt keine konstante Basis. Es gibt in der geprüften Kette keine Formelnummer, an der eine Basis oder Dimensionszählung von \(G_0\) über dem Konstantenkörper erforderlich wäre.

**übernommen (Quelle)** — RET §3.3, vor (21), erwähnt gegebenenfalls eine konstante Erweiterung für die Wahl einer Richtung mit \(\lambda_1,\lambda_2\ne0\) und Rang höchstens R.

**hergeleitet (Prosa)** — Diese Erweiterung betrifft den generischen Richtungsrang und nicht die Darstellung von \(E_0\) mittels \(G_0\). Der Titel „Konstanz ohne Skalenerweiterung“ darf folglich nicht als Eliminierung *jeder* anderweitigen Skalenerweiterung im Gesamtargument gelesen werden. Die konkrete Vereinfachung des Bauplans ist davon nicht betroffen. Die Richtungsrangannahmen von (21) bleiben unverändert zu übernehmen.

**hergeleitet (Prosa)** — Urteil zu Teilfrage 1: **trägt**. Für Lean genügt als Schnittstelle (B1) zusammen mit dem konstanten Matrixlemma, daraus (B2) und die Vertauschung von \(F_\Omega\) mit Hasse-Ableitungen. Der konstante Raum \(G_0\), sein Tensorprodukt mit F und die Kommutation der Projektion mit der Skalenerweiterung sind nicht als eigenständige Konstruktionen erforderlich. Die Y-Gleichungen (RET (5), DK §3.3 nach (14)) müssen weiterhin als konstante Gleichungen behandelt werden.

## 2. κ statt ∇ auf dem Quotienten — trägt

### 2.1 Der punktweise Schritt und der fehlende explizite J-Nachweis

**übernommen (Quelle)** — RET §1.1: \(q_z=q_{\rm raw}-zp\), \(J=\operatorname{im}q_z\), \(\pi(q_z\eta)=p\eta\), \(\kappa(h)=\pi(h)-b_0h\). RET (KJ) gibt die Injektivität von \(h\mapsto[\kappa(h)]\) auf H modulo J. RET (7) gibt \(f^\sharp\in\mathscr D_0\) für jedes \(f\in\mathscr D_0\). Vor H1 steht die punktweise Identität \((Dw(f))'=Dw(f^\sharp)\), global auf Ω und Y.

**hergeleitet (Prosa)** — Sei \(h=w(f)\in\mathcal M\cap H\) mit \(f\in\mathscr D_0\). Wegen \(H\subset J\) existiert eine Eingabe \(\eta\) über F mit \(h=q_z\eta\). Die gewöhnliche Ableitung erster Ordnung ist auf \(F_0(z)\) definiert und liefert wieder rationale Funktionen. Also ist \(\eta'\) wieder eine Eingabe über F und

\[
 \boxed{q_z\eta'\in\operatorname{im}q_z=J.}\tag{B3}
\]

**hergeleitet (Prosa)** — Weder muss \(\eta'\) die Liftbedingungen für H erfüllen, noch muss \(q_z\eta'\in\mathcal M\) gelten. (B3) ist unmittelbar aus der Bilddefinition von J, nicht aus einer Invarianz von J unter Ableitungen.

**hergeleitet (Prosa)** — Nun ist \(D'=B_0\) und \(b_0=B_0/D\). Aus der Rechnung vor H1 sowie \(q_z'=-p\) folgt

\[
\begin{aligned}
 w(f^\sharp)
 &=D^{-1}(Dh)'\\
 &=h'+b_0h\\
 &=q_z\eta'-p\eta+b_0h\\
 &=q_z\eta'-\kappa(h)\\
 &=q_z\eta'+\kappa(h),\qquad 2=0.
\end{aligned}
\]

**hergeleitet (Prosa)** — Dies ist RET (9), angewandt auf den konkreten Bildvektor h, zusammen mit der Identität vor H1. Damit

\[
 \boxed{\kappa(w(f))-w(f^\sharp)=-q_z\eta'\in J.}\tag{B4}
\]

**hergeleitet (Prosa)** — Die in der Frage angesprochene Verwendung von (B3) liegt in RET §2.2, unmittelbar nach (10), beim Wort „injektiv (KJ)“: Ist die Klasse von \(\nabla h\) in \(\mathcal M/(\mathcal M\cap J)\) null, dann ist \(\nabla h\in J\). Aus (9) und (B3) folgt \(\kappa(h)\in J\), also \(h=0\) nach KJ. Der Zwischenschritt ist dort nicht ausgeschrieben, aber durch die Eingabedefinition vollständig gedeckt. Die F-Linearität von (10) wird in RET dagegen durch die Leibnizregel und \(h\in\mathcal M\cap J\) begründet; sie benötigt (B3) nicht eigens.

### 2.2 Die lineare Ersatzabbildung und H2

**hergeleitet (Prosa)** — Bezeichne die Quotientenprojektion mit \(P_J:F^r\to F^r/J\). Setze

\[
 T:\mathcal M\cap H\longrightarrow F^r/J,
 \qquad T(h)=P_J(\kappa(h)).\tag{B5}
\]

**hergeleitet (Prosa)** — \(\pi\) ist F-linear (die eindeutige Eingabe wird durch die lineare Injektion \(q_z\) bestimmt), ebenso die koordinatenweise Multiplikation mit \(b_0\). Also ist T F-linear. Die Injektivität ist genau die Einschränkung von KJ auf \(\mathcal M\cap H\). Hier wird kein Ableitungsoperator als F-lineare Abbildung benötigt.

**hergeleitet (Prosa)** — Jedes h der Domäne hat nach Definition von \(\mathcal M\) ein Urbild f unter w. Wegen (7) liegt \(w(f^\sharp)\in\mathcal M\), und (B4) gibt \(T(h)=P_J(w(f^\sharp))\). Somit

\[
 \operatorname{im}T\subset P_J(\mathcal M)
 \subset P_J(\mathcal Q_0),\qquad
 \mathcal Q_0=E_0+a_1^2E_0+a_2^2E_0.
\]

**hergeleitet (Prosa)** — Die Wahl eines Urbildes f muss nicht linear in h sein; der punktweise Nachweis der Bildinklusion genügt. T selbst ist unabhängig von dieser Wahl definiert. Da \(P_J(\mathcal M)\cong\mathcal M/(\mathcal M\cap J)\), folgt schon

\[
 r_H=\dim\operatorname{im}T
 \le \dim P_J(\mathcal M)
 =r_w-\dim(\mathcal M\cap J)\le r_w-r_H.
\]

**hergeleitet (Prosa)** — Dies ist die gesamte Abschätzung RET (11), nicht lediglich die spätere Kappe H2. Über die kanonische Einbettung des Quotienten \(\mathcal M/(\mathcal M\cap J)\) in \(F^r/J\) stimmen die Klassen von (10) und (B5) überein. Somit gehen auch die Folgerungen \(r_w\le2(L-n)\) und \(r_H\le L-n\) nicht verloren: \(\mathcal M\subset HP_2\) und \(H\subset HP_2\) geben \(r_w-r_H\le L-n\).

**hergeleitet (Prosa)** — Für (12) sei \(A=E_0\cap W\), sodass \(\dim(E_0/A)=\alpha\). Für \(f\in A\) gilt \(a_i f\in H\) und daher \(a_i^2 f\in J\). Zudem ist \(E_0\subset J\). Die Abbildung

\[
 (E_0/A)\oplus(E_0/A)\longrightarrow F^r/J,
 \quad ([x],[y])\longmapsto P_J(a_1^2x+a_2^2y)
\]

**hergeleitet (Prosa)** — ist daher wohldefiniert und hat Bild \(P_J(\mathcal Q_0)\). Somit \(\dim P_J(\mathcal Q_0)\le2\alpha\), genau wie RET (12). Zusammen mit der Injektivität von T folgt

\[
 \boxed{r_H\le\dim P_J(\mathcal Q_0)\le2\alpha.}\qquad\text{(H2)}
\]

**hergeleitet (Prosa)** — Urteil zu Teilfrage 2: **trägt**. Der Bauplan unterschlägt keine zusätzliche Bedingung, sofern (B3) ausdrücklich als Bildzugehörigkeit festgehalten und (B4) punktweise aus RET (7), (9) und der Rechnung vor H1 übernommen wird. Ein global als Verbindung formalisiertes \(\nabla\), seine Leibnizregel zur Quotientenlinearität und H1 als eigenständige Unterraumaussage können entfallen. Nicht entfallen darf die konkrete Ableitungsidentität vor H1. Die Charakteristik-zwei-Annahme bleibt bei (B4) und den Hasse-Lifts erforderlich. H2 und damit der Einsatz von H2 nach RET (19) in RET0 bleiben unverändert.

## 3. Abgrenzung und Übergabe

**übernommen (Quelle)** — Geprüfte Quellen unter `erkundung/char2-allgemein/`, jeweils auf dem oben genannten Commit:

- `auftrag-chatgpt-gegenlesung-bauplan.md`, vollständig; Blob `5e1797d7d33cf10875e94a4876de5acb521e8217`.
- `bauplan-rueckkehrkette.md`, Gegenstand und §§1–2 (Zeilen 1–26); Blob `039ec96272754bee2a25d4ba096efb273937a516`.
- `chatgpt-diagonalkern-2.md` (RET), §1.1 (Zeilen 40–65), §§2.1–2.3 (124–273), §3 (300–432); Blob `b6e601de27077ed8a4542b0765b27a37b2eb5695`.
- `chatgpt-diagonalkern.md` (DK), §§3.2–3.3 (Zeilen 113–164); Blob `ddfcede5f4d1b3de4813a3bbb5c1fe45addffdb8`.

**hergeleitet (Prosa)** — Ein Durchgang je Teilfrage; Teilfrage 1 schließt innerhalb der freigegebenen Stellen. Die Abbruchregel verlangt deshalb keinen vorzeitigen Abbruch. Keine anderen Repository-Dateien geöffnet, keine Ausweitung auf weitere Sachabschnitte, keine numerische Rechnung und keine Repository-Änderung. Die Dateiabfrage wurde auf die vier genannten Dateien beschränkt; außerhalb der freigegebenen Abschnitte wurden nur Überschriften zur Abgrenzung der Lesebereiche verwendet.

**offen** — Keine Lücke in den beiden geprüften Vereinfachungen festgestellt. Nicht Gegenstand dieses Auftrags sind die unabhängige Prüfung der übernommenen Brent-/DK-Eingänge außerhalb der Leseliste, die gesonderte generische Richtungswahl in RET (21), die späteren Bauplanabschnitte und die tatsächliche Lean-Implementierung. Die Gegenlesung ist eine Prüfung der Prosa, keine formale Abnahme.
