Außerhalb der Stufen, ungeprüft, kein Status.

# ChatGPT: Summierbarkeit der Kanalbilanz (V5)

**übernommen (Quelle)** — Antwort von ChatGPT im Abo auf den Auftrag des Begleitchats vom 11.12.2026. Justus hat sie in den Begleitchat kopiert; sie ist unverändert. Beim Kopieren sind Formelstellen verloren gegangen, dort steht nichts. Utm-Anhänge in Links wurden entfernt.

---

1m 39s nachgedacht

Außerhalb der Stufen, ungeprüft, kein Status.

### Moonshot – Summierbarkeit der Kanalbilanz (V5)

Ergebnis vorweg: Die Kanalbilanz lässt sich auf den Gesamtträger sämtlicher quadratischer Pakete anwenden. Zusammen mit (M5) liefert sie jedoch keine Verbesserung des bereits bekannten Paketbudgets. Die erste fehlende Additivität tritt bei den lokalen aktiven Blockanteilen auf. Ich kann diese Stelle durch eine exakte Schnittdimension beschreiben.

Lesestand: `Justus42/matmul-rank-n2m`, `main`, Commit [`d852b520b5c2a00a6d897729cca0a7210a2d895e`](https://github.com/Justus42/matmul-rank-n2m/commit/d852b520b5c2a00a6d897729cca0a7210a2d895e).

Die drei angegebenen Dateien beziehungsweise Abschnitte wurden gelesen.

### 1\. Teilfrage – Bilanz auf dem Gesamtträger

### 1.1 Gemeinsamer Paketraumschnitt

Hergeleitet (Prosa). Es gelten und . Schreibe

G=G_2,\\qquad H=\\mathfrak h_2=\\dim G,
\\qquad e=\\ell-m.

Nach Fable §2.1 stimmen und in dieser Schicht überein.

Sei die Vereinigung der Träger aller quadratischen Pakete, unabhängig von der Wahl einer Basis von . Mit den Bezeichnungen der Kanalbilanz setzen wir

s=|I|,\\qquad r_I=\\dim R_I,\\qquad
b_I=\\dim V_I.

Der gemeinsame Koeffizientenraum aller Pakete ist

\\mathcal P=
\\mathcal S^{-1}(\\Gamma^2H_\\infty\\otimes G).

Wegen der Injektivität von besitzt dieser Raum Dimension . Nach Definition des Gesamtträgers liegt er vollständig in . Daher folgt

3H\\le s.
\\tag{S1}

Hier werden sämtliche Pakete gleichzeitig erfasst. Eine Addition einzelner Trägergrößen ist nicht erforderlich.

Bezeichne ferner mit den Spann der normalisierten Lifts zu . Wegen gilt

\\dim L_I=s-r_I.

Die Kontraktionen der Paketkoeffizienten liefern sämtliche Vektoren aus . Dieser Raum liegt folglich in . Damit erhalten wir

2H\\le s-r_I.
\\tag{S2}

Schließlich ist der Raum der quadratischen Kernpolynome auf ein Teilraum des rationalen Büschelkerns. In der vorliegenden Schicht besitzt dieser die Dimension . Also

H\\le r_I.
\\tag{S3}

Alle drei Abschätzungen gelten gemeinsam für sämtliche Pakete.

### 1.2 Verbindung mit (V5) und (M5)

Die Kanalbilanz liefert

2b_I\\ge4s-3r_I.

Da , gilt zugleich

b_I\\le3m-\\ell.

Nach (M5) gilt bei

\\dim R=\\eta+2e.

Insbesondere folgt aus (S3)

\\boxed{\\mathfrak h_2\\le\\eta+2(\\ell-m).}
\\tag{S4}

Dies ist eine Schranke der verlangten Form, mit . Sie ist allerdings keine Verbesserung, denn sie folgt bereits aus der generischen Rechtsnullität des Lift-Büschels.

Auch (S1) und (S2) liefern zusammen mit dem vorhandenen Teilmengen-Rangtest keine zusätzliche Einschränkung: Aus diesem folgt bereits .

### 1.3 Warum der Gesamtträger allein keinen Gewinn liefert

Besonders deutlich wird das Hindernis, wenn der Gesamtträger aller Pakete ganz ist.

Dann gilt und . Die Verbindung von (V5) mit der oberen Schranke für ergibt lediglich

4\\ell-3\\dim R\\le2(3m-\\ell).

Nach Einsetzen von (M5) reduziert sich dies auf

3\\eta\\ge0.

Die Kanalbilanz reproduziert hier also nur die Nichtnegativität der zusätzlichen Bilddimension.

Setzt man anschließend (S4) in (M11) ein, erhält man wieder

5r\\ge24m+3\\eta,

also gerade (M12) für .

Zwischenergebnis: Die Anwendung von (V5) auf den Gesamtträger erzeugt für sich genommen keinen neuen skalierenden Gewinn. Insbesondere lässt sich der Restterm in (S4) auf diesem Weg nicht beseitigen.

### 2\. Erste Bruchstelle der Summation

Hergeleitet (Prosa). Betrachte zwei linear unabhängige Paketkanäle mit Trägern und . Definiere an jedem Blockpunkt die aktiven Unterräume

Z_{I,P}=\\operatorname{span}\\{(z_i)_P:i\\in I\\}

und entsprechend .

Es gilt zwar

Z_{I\\cup J,P}=Z_{I,P}+Z_{J,P},

aber die Summe muss nicht direkt sein.

Setze

\\chi(I,J)=
\\sum_P\\dim(Z_{I,P}\\cap Z_{J,P}).

Dann gilt die exakte Vereinigungsformel

\\boxed{
b_{I\\cup J}=b_I+b_J-\\chi(I,J).
}
\\tag{S5}

Genau hier bricht die additive Abrechnung ab.

Die Unabhängigkeit zweier Paketkanäle im gemeinsamen Paketraumschnitt impliziert nicht die Unabhängigkeit ihrer aktiven Anteile nach Projektion auf einzelne Y-Blöcke.

Insbesondere ist nicht hergeleitet, dass für disjunkte Ω-Träger auch gilt. Bei überlappenden Trägern kann der gemeinsame aktive Blockraum sogar größer sein als der von den gemeinsamen Ω-Stellen erzeugte Raum.

Die Addition der beiden Kanalbilanzen ergibt deshalb lediglich

\\begin{aligned}
2b_{I\\cup J}\\ge {}&
4(|I|+|J|)\\\\
&-3(r_I+r_J)-2\\chi(I,J).
\\end{aligned}

Der Schnittterm erscheint mit negativem Vorzeichen. Ohne Kontrolle dieses Terms lassen sich die lokalen Rangkosten nicht summieren.

### Der genau fehlende Satz

Offen. Benötigt wird eine gemeinsame Budgetschranke für diese Blocküberschneidungen, die sie entweder durch die zusätzlichen Paarrelationen bei der Vereinigung oder durch die zusätzliche Bilddimension bezahlt.

Eine solche Schranke folgt weder aus (V5) noch aus (M5). Insbesondere darf nicht für jedes Paket unabhängig als verfügbares Budget eingesetzt werden.

Ich behaupte nicht, dass die benötigte Schnittschranke falsch ist. Dafür liegt kein Gegenbeispiel eines vollständigen Rahmens vor. Sie ist lediglich aus den vorhandenen Eingängen nicht hergeleitet.

### Abschluss gemäß Abbruchregel

| Aussage                                    | Ergebnis                       |
| ------------------------------------------ | ------------------------------ |
| Gemeinsamer Koeffizientenraum aller Pakete | Dimension                      |
| Gemeinsames Liftbudget                     | Hergeleitet                    |
|                                            | Trägt, aber bereits impliziert |
| Additive Summation von (V5)                | Nicht geschlossen              |
| Erste Bruchstelle                          | Lokaler Schnittterm            |
| (VD₀)                                      | Weiterhin offen                |

Abbruch an (S5). Keine weitere Trägerklassifikation, keine zusätzliche Hypothese, keine Programmrechnung, kein Lean-Lauf und keine Repository-Änderung.
