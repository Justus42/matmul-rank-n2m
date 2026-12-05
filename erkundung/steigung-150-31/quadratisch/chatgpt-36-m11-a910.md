Außerhalb der Stufen, ungeprüft, kein Status.

# C36 · m = 11: Zwischenstand und Abbruch zu (A9.10)

## §0. Lesestand und Ergebnis

**übernommen (Quelle)** — Lesestand beim Beginn des Auftrags: `main` bei `d24e6a09a89c6d94f9bbe1882975b47dd545a363` (Merge PR 474), A9 §4, C29 §§2.1, 2.3, 2.7 und 4, C30 §§1.1–1.3, C31 §§2.2–2.3, C34 §3 und Übergabe §1 (genaue Pfade in §5).

**hergeleitet (Prosa)** — Die Dimensionsobergrenze elf ist im vollständigen hypothetischen Verfahren richtig, aber keine ausdrückliche Voraussetzung der isolierten Aussage (A9.10).

**offen** — Bis zum Abbruch wurde kein Gegenbeispiel mit überprüfbarem Zertifikat gefunden, und die allgemeine Aussage wurde nicht hergeleitet.

**offen** — Eine beim letzten Arbeitsstand beobachtete Redundanz der H-Paare gegenüber den inversen Paaren ist als Ansatz in §3 festgehalten; eine abgeschlossene Kontrolle und die Ranguntergrenze fehlen.

**offen** — Teil 2 ist nicht abgeschlossen; auf Anweisung von Justus wird hier abgebrochen, ohne weitere Rechnerläufe oder neue Untersuchung.

## §1. Teil 1: Geltungsbereich der Dimensionsbemerkung

**übernommen (Quelle)** — A9 §4, (A9.8)–(A9.10): Gegeben sind zwölf Paare $A^\omega,B^\omega\in F^3$, jeweils linear unabhängig, ein Raum $V\subset F^{12}$ der Dimension acht und die bijektive rohe Paarabbildung

$$\mathcal L(f_0,f_1,f_2)=\left(\sum_i A_i f_i,\sum_i B_i f_i\right).\tag{36.1}$$

**übernommen (Quelle)** — Die Multiplikationen mit $A_i,B_i$ sind koordinatenweise. Ferner ist $U_H\subset F^{12}$ dreidimensional, $A_iU_H,B_iU_H\subset V$, und die neun Normalenprodukte $n_i u_l$ sind unabhängig, wobei $n=A\times B$ und $u_l$ eine Basis von $U_H$ ist. Die inversen Spalten $f_t^p,f_t^q$ sind durch (A9.8) bestimmt.

**hergeleitet (Prosa)** — Im vollständigen System liegen beide Summanden von (A9.9) in demselben Bildraum

$$\mathcal D(U_H)\subseteq W_I:=\{(p_\Omega e,q_\Omega e):e\in I\},\qquad \dim W_I\le 11.\tag{36.2}$$

**übernommen (Quelle)** — A9 §4, unmittelbar nach (A9.9), und C34 §3: Im Nullüberschuss mit $I=I_*$ kann eine Basis von $I$ aus den Steigungsräumen $E_\theta$ gewählt werden; ihre Bilder in $W_I$ sind zerlegbare Zweiertensoren (C31 (31.8)). Damit ist sogar die Überdeckung durch höchstens elf solche Tensoren eine notwendige Bedingung des vollständigen Verfahrens.

**hergeleitet (Prosa)** — Der Einwand des Chats ist daher richtig, wenn die Daten bereits aus einem vollständigen hypothetischen Verfahren stammen: Der gewöhnliche Rang der Matrix aus (A9.9) kann dann nicht zwölf betragen. Für den universellen Test (A9.10) ist die Lage anders. Dessen ausdrücklich aufgezählte Voraussetzungen enthalten weder $I$ noch $p_\Omega,q_\Omega$ noch die Inklusion (36.2). Liefert ein beliebiges isoliertes Ω-Modell gewöhnlichen Rang mindestens zwölf, so kann es nicht in das vollständige Verfahren eingebettet werden; ein solcher Rang wäre ein zulässiger Weg zu einer allgemeinen Obstruktion, falls er für alle Modelle gezeigt werden könnte. Einzelne Modelle dieses Ranges genügen dafür nicht.

**offen** — Die Heuristik des Chats über eine allgemeine elf-dimensionale Untermenge von $F^2\otimes F^8$ wurde nicht abschließend geprüft. Insbesondere folgt aus einer Aussage über allgemeine Unterräume nicht, dass die speziell durch (36.1) und die inversen Spalten bestimmten Räume dieselbe Eigenschaft haben. Über einem endlichen Körper sind außerdem rationale zerlegbare Tensoren von solchen über einer Körpererweiterung zu unterscheiden. Aus der Heuristik allein folgt kein Gegenbeispiel zu (A9.10).

## §2. Gegenbeispielsuche und Rechnerstatus

**offen** — Die Suche wurde auf isolierte Ω-Modelle gerichtet, um zuerst die Bijektivität von (36.1), die Rang-zwei-Bedingung an allen zwölf Stellen und die H-Bedingungen zu erfüllen und erst danach den inversen Paarraum zu prüfen. In den Arbeitsmeldungen vor dem Abbruch wurden blockdiagonale und polynomiale Testmodelle sowie Fälle mit gewöhnlichem Rang zwölf erwähnt; kein Modell mit einer Überdeckung durch höchstens elf zerlegbare Tensoren wurde gemeldet.

**offen** — Für die zuvor erwähnten Rechnerproben liegt im verfügbaren Arbeitsprotokoll kein reproduzierbarer Python-Code mit zugehöriger Rohausgabe und Exitcode vor. Auch eine gespeicherte Skriptdatei ist beim Abbruch nicht vorhanden. Ich kann diese Proben daher nicht als dokumentierte eigene exakte Rechnerläufe ausweisen. Die früheren Arbeitsmeldungen über exakte Rechnungen waren insoweit zu weitgehend. Es wird hier weder ein Zahlenzertifikat noch ein negativer Suchbefund als belastbares Ergebnis ausgegeben; Code, Befehl, Ausgabe und Exitcode kann ich für diese Proben nicht liefern.

**offen** — Ein Gegenbeispiel ist nicht gefunden, aber auch nicht ausgeschlossen. Insbesondere wurde weder eine erschöpfende Suche noch eine vollständige Klassifikation von Matrixbüscheln abgeschlossen.

## §3. Letzter struktureller Ansatz: Redundanz der H-Paare

**offen** — Kurz vor dem Abbruch war die Beobachtung entstanden, dass möglicherweise der zweite Summand von (A9.9) schon im ersten enthalten ist. Schreibe $P_i,Q_i:F^{12}\to V$ für die Blockabbildungen der Inversen, also $P_i e_t=(f_t^p)_i$ und $Q_i e_t=(f_t^q)_i$. Dann ist der erste Summand

$$D_{\rm inv}=\sum_{i=0}^2\operatorname{im}\bigl(w\mapsto(P_iw,Q_iw)\bigr).\tag{36.3}$$

**offen** — Der beim Abbruch zu kontrollierende Ansatz war, mit der inversen Paarabbildung und der Kommutativität der diagonalen Multiplikatoren die H-Paare $(-B_i u,A_i u)$ direkt als Elemente von (36.3) zu schreiben. Die vermutete Identität lautet

$$\mathcal D(U_H)=D_{\rm inv}.\tag{36.4}$$

**offen** — Der Ansatz betrifft die Abhängigkeit des Zielraums von $U_H$, nicht die Existenz eines zulässigen $U_H$. Auch eine Bestätigung von (36.4) würde deshalb die Koszul-Voraussetzungen für ein Gegenbeispiel nicht beseitigen. Sie würde lediglich die zu untersuchende Überdeckungsfrage auf die inversen Paare reduzieren. Die Kontrolle der Identität war zum Zeitpunkt des Abbruchs noch nicht abgeschlossen; sie wird hier nicht nachgeholt.

**offen** — Der Engpass ist damit weiterhin die allgemeine Rang-eins-Überdeckung des inversen Paarraums für zulässige Ω-Daten. Insbesondere fehlt entweder ein konkretes Modell mit einer elfgliedrigen Überdeckung oder eine allgemeine untere Schranke zwölf. Der gewöhnliche Rang allein entscheidet die Rangabfalllagen nicht. Eine Einordnung der verbleibenden Büschel nach Kroneckerblöcken ist nicht abgeschlossen.

## §4. Teil 2: zusätzliche Struktur und (A9.10′)

**übernommen (Quelle)** — C29 (29.3)–(29.5) enthält die gemischte Relationsmatrix mit den zwei Ergänzungsspalten und die polarisierte Identität auf Ω; (29.14)–(29.16) enthält die lokale Wurzelauswertung und die vollständigen Rohgraphgleichungen. C31 (31.12) koppelt die gesättigte Gruppenbasis mit dem Rohgraphen und der Paarabbildung als Gleichheit von Abbildungen. A9 §4 leitet die inversen Spalten aus der quadratischen Identitätsfaktorisierung her.

**offen** — Ohne ein konkretes Gegenbeispiel lässt sich nicht angeben, welche dieser zusätzlichen Gleichungen gerade von einem solchen Modell verletzt wird. Eine schärfere hinreichende Aussage (A9.10′) wurde daher noch nicht formuliert oder an einem Gegenbeispiel getestet. Die genannten Quellen sind lediglich die bereits lokalisierten Stellen für einen späteren Vergleich, keine neu hergeleiteten Ausschlusskriterien.

**offen** — Der alternative Auftrag, bei fehlendem Gegenbeispiel die universelle Aussage herzuleiten und Rangabfalllagen nach Kroneckerblöcken zu untersuchen, bleibt ebenfalls unvollständig. Es folgt kein Ausschluss des Nullüberschusszweigs $(11,14)$ und kein neuer Ausschluss für $m=11$.

## §5. Quellen und Abbruch

**übernommen (Quelle)** — Alle folgenden Fundstellen beziehen sich auf den in §0 genannten Main-SHA: `erkundung/astra-lage-9/openrouter/astra-m11-nullueberschuss.md`, §§1 und 4; unter `erkundung/steigung-150-31/quadratisch/` die Dateien `chatgpt-29-m11-zweites-tupel.md`, §§2.1–2.3, 2.7 und 4, `chatgpt-30-m11-rohsteigungen.md`, §§1.1–1.3, `chatgpt-31-m11-nullueberschuss.md`, §§2.2–2.3, `chatgpt-34-m11-quotient.md`, §3; ferner `erkundung/steigung-150-31/uebergabe-chatgpt.md`, §1. Die für diesen Zwischenstand ausgewerteten Ausschnitte ersetzen keine vollständige erneute Lesung aller Grundlagendateien.

**offen** — Abbruch auf ausdrückliche Anweisung von Justus. Kein Lean, keine Repository-Änderung, kein neuer Rechnerlauf nach der Abbruchanweisung. Diese Datei ist ein Zwischenbericht, keine vollständige Bearbeitung von C36.

| Frage | Ergebnis |
|---|---|
| Dimensionsobergrenze elf im vollständigen Verfahren? | **hergeleitet (Prosa)** — Ja, (36.2), aus A9 §4. |
| Dimensionsobergrenze elf bereits Voraussetzung von A9.10? | **hergeleitet (Prosa)** — Nein; isolierte Voraussetzungen sind schwächer. |
| Heuristik zur Rang-eins-Überdeckung allgemeiner Unterräume? | **offen** — Nicht abschließend geprüft; keine Folgerung für alle speziellen Ω-Daten. |
| Konkretes Gegenbeispiel zu (A9.10)? | **offen** — Nicht gefunden, nicht ausgeschlossen. |
| Reproduzierbares Rechnerzertifikat? | **offen** — Nicht vorhanden; kein belastbares numerisches Ergebnis. |
| Redundanz des H-Summanden? | **offen** — Ansatz (36.3)–(36.4), Kontrolle ausstehend. |
| Verletzte zusätzliche Gleichung und (A9.10′)? | **offen** — Mangels Gegenbeispiel nicht bestimmt. |
| Ungeteilte Verteilung $(11,14)$? | **offen** — Kein Ausschluss. |
