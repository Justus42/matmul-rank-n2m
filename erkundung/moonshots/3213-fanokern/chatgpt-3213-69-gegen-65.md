Außerhalb der Stufen, ungeprüft, kein Status.

# Binärer Dreizehner: der Frobenius-69er gegen einen Hopcroft–Kerr-65er

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Nur lesend, keine Repo-Änderung. Stand: [5d7c215](https://github.com/Justus42/matmul-rank-n2m/tree/5d7c2156190123dfd9c64dd447b2c81d6055ef16).

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Ganze Beiträge pro linkem Faktor lassen sich nicht teilweise austauschen. In der günstigsten Ausrichtung sind 12 Links-rechts-Produkte identisch; die Summe der rechten Schnittdimensionen erreicht in einer anderen Ausrichtung 15. | hergeleitet und vollständig nachgerechnet | 69er gegen HK 4+4+5; 1.008 Wechsel der äußeren und inneren linken Basis über F₂, keine Spaltenskalierung |
| Auch wenn **alle Ausgaben neu berechnet** werden, reicht die Wahl der ganzen rechten Faser des 69ers oder des 65ers nicht für 64. | hergeleitet und vollständig nachgerechnet | Neun ausgewählte Ausrichtungen; pro linker Maske auch Weglassen erlaubt; lineare Abhängigkeiten nach Auswahl werden gratis entfernt |
| Im gemeinsamen Produktraum wurden alle möglichen gemeinsamen Außencosets für die Einrichtungs-Erweiterung aufgelistet. Die geprüften Kürzungen scheitern in beiden Erweiterungsgrößen. | Cosets exakt, Kürzungssuche begrenzt | Dieselben neun Ausrichtungen; 932.292 Tests bei +1, 4.004.352 bei +2 |
| Kein 64er. Entsprechend keine Profilzuordnung eines neuen Kandidaten. | Geltungsbereich | Kein Ausschluss aller Mischungen und kein neuer Rangwert |

**Übernommen:** [bin69.json](https://github.com/Justus42/matmul-rank-n2m/blob/5d7c2156190123dfd9c64dd447b2c81d6055ef16/erkundung/moonshots/3213-fanokern/frobenius-pruefer/bin69.json) und [HK 4+4+5](https://github.com/Justus42/matmul-rank-n2m/blob/5d7c2156190123dfd9c64dd447b2c81d6055ef16/erkundung/flipgraph-m10/startpunkte-f2/m13-gf2-hk4%2Bhk4%2Bhk5.txt), sowie die Profilbilanz aus [Fano-Kern §1–2](https://github.com/Justus42/matmul-rank-n2m/blob/5d7c2156190123dfd9c64dd447b2c81d6055ef16/erkundung/moonshots/chatgpt-3213-binaer-14er-fanokern.md). **Nachgerechnet:** Beide Eingaben und jede der 1.008 umgerahmten Fassungen des 69ers bestehen alle 6.084 Brent-Koeffizienten.

## 1. Ganze Fasern, mit festen und mit freien Ausgaben

**Hergeleitet.** Für eine linke Maske a sei M_a=Σ b⊗c die Matrix des gesamten Beitrags dieser Faser. Man darf sie für diesen Zweck ohne Mehrkosten auf ihren Matrixrang faktorisieren. Sind M_a und N_a die beiden Beiträge, so ist eine Schaltung auf einer Teilmenge I exakt dann gültig, wenn Σ_{a∈I} a⊗(M_a−N_a)=0. Die über F₂ mögliche Wahl ist genau der Kern dieser linearen Abbildung.

**Nachgerechnet.** In den Originalkoordinaten gibt es 13 gemeinsame linke Masken, aber **keinen** gemeinsamen rechten Vektor in ihren jeweiligen rechten Spannräumen (außer null). Von null verschieden sind 29 Beitragsdifferenzen. Über alle 1.008 Ausrichtungen hat der Kern nach Weglassen identischer Beiträge stets Dimension eins, erzeugt von der Umschaltung *aller* abweichenden Fasern. Nach Matrixrangkompression bleibt das Minimum 65; kein partieller Tausch. Ein Basiswechsel ist hierbei je eine invertierbare binäre Matrix der Dimension 3 und 2 mit passend dualer Wirkung auf die anderen beiden Faktoren; Spalten werden nicht transformiert. Die beiden stärksten Ausrichtungen nach Überlappung sind nicht dieselbe: 12 identische Produkte bei äußeren Basisspalten (7,5,6), gegenüber Schnittdimensionssumme 15 bei (2,4,7), jeweils mit unveränderter innerer Basis. Masken sind little-endian kodiert.

**Hergeleitet.** Noch freier darf man für jede Maske a entweder den ganzen Rechtsraum des einen oder anderen Schemas nehmen oder ihn weglassen. Danach wird der gesamte ausgewählte Links-rechts-Spann W gebildet. Er kostet **nur dim W**, nicht die Summe aller ausgewählten Faserdimensionen: Seine Basis kann aus binären Rang-eins-Produkten gewählt werden. Die Ausgaben dürfen neu gelöst werden genau dann, wenn der Zielschnitt T mit seinen 39 Ausgabescheiben in W liegt. Im Suchbaum darf man abbrechen, sobald dim(W+T)>64 oder wenn selbst W plus alle noch möglichen Fasern T nicht mehr enthalten kann.

**Nachgerechnet.** Originalkoordinaten plus die acht besten Ausrichtungen nach Schnittdimensionssumme (zweites Sortierkriterium: Zahl identischer Produkte) wurden vollständig durchlaufen. Alle neun Bäume schließen diese Art 64er aus; die Knotenstände stehen in `whole-input.out`. Damit ist in diesen neun Fällen nicht nur das Festhalten an den alten Ausgaben das Hindernis. Ein 64er müsste hier mindestens eine Faser anders wählen als vollständig aus einem der beiden Ausgangsräume oder null.

## 2. Gemeinsamer Produktraum und zusätzliche Quotientenrichtungen

**Hergeleitet.** Sei E=P₆₅ und P=P₆₅+P₆₉ nach Ausrichtung. Für jede linke Maske berechnet der Prüfer exakt (V_a=P∩(a\otimes\mathbb F_2^{26})); das umfasst auch Rang-eins-Produkte, die in keiner der beiden Eingabelisten standen. Eine Erweiterung E+⟨c⟩ um einen Außencoset kann einen 64er mit Produkten außerhalb E nur tragen, wenn **mindestens zwei** verschiedene linke Masken diesen Coset treffen: Andernfalls lassen sich alle Produkte außerhalb E bis auf eines durch Differenzen derselben Maske ersetzen. Der Zieltensor liegt in E; das eine verbleibende Produkt hat dann Ausgabe null und kann wegfallen. Es entstünde ein 63er, im Widerspruch zur übernommenen Untergrenze 64. Der Fall vollständig in E ist davon getrennt.

Die relevanten c ergeben sich exakt als Vereinigung der Nichtnull-Schnitte der Bilder der V_a in P/E. Das reduziert das Einrichtungsproblem auf eine Liste von 1.692 Cosets (mit Ausrichtungsmultiplizität). In Originalkoordinaten sind es 276; bei der stärksten Ausrichtung nach Schnittdimensionssumme 160. Die Pooldimension sinkt dort von 95 auf 88.

**Nachgerechnet.** Im 66-dimensionalen Raum E+⟨c⟩ wurden je Coset Paare aus einer 27-dimensionalen Basis des Annullators von T sowie 200 deterministische Zufalls-Paare geprüft. Im erweiterten 67-dimensionalen Fall wurden in 1.152 gezielt bzw. zufällig gewählten Zweiräumen Tripel aus der Annullatorbasis und 200 Zufalls-Tripel geprüft. Jeder Schnitt wird erneut **faserweise** geschnitten; erst dann zählt der Spann seiner Rang-eins-Produkte. Kein geprüfter 64-dimensionaler Schnitt deckt T ab. Bei +1 fehlten selbst im besten geprüften Schnitt zwei unabhängige Zielrichtungen; bei +2 ebenfalls. Die Prüfungen umfassen nicht alle Zwei- bzw. Dreiräume von Annullatoren und nicht alle zweidimensionalen Erweiterungen. Sie liefern keine Untergrenze für den gesamten Pool. Der alte 65er bleibt der beste gültige Start.

## Profil und Abbruch

Die 69er-Eingabe hat 60 linke Rang-eins- und 9 Rang-zwei-Faktoren, die 65er-Eingabe 52 bzw. 13. Diese Zahlen sind keine Yang-Profile für Länge 64. Für einen etwaigen 64er verlangt das übernommene gesättigte Profil exakt 50 bzw. 14; 50 bzw. 14 allein würden die Sättigung aber nicht beweisen. Es wurde keine Länge-64-Zerlegung gefunden, sodass kein k zuzuordnen ist. Der Ausschluss der gesättigten A₁₃-Profile in der übrigen Arbeit bleibt hiervon unabhängig.

Der Versuch endet bei diesen zwei Ansätzen. Keine neuen F₄-Skalierungen, keine Repo-Änderung. Der ZIP-Anhang enthält Eingaben, Programme und vollständige Ausgaben zur Reproduktion.
