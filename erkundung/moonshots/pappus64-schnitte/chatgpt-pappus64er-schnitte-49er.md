Außerhalb der Stufen, ungeprüft, kein Status.

# Pappus-64er: Schnitte auf Breite 10–12 und der 49er über F₃

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Über \(\mathbb F_3\) sind die minimalen Dimensionen des **vollen** geschnittenen Produktspanns für \(m=12,11,10\) genau 60, 55, 50. | hergeleitet und vollständig gerechnet, fester 64er | Kein Ausschluss von Algorithmen in kleineren Teilräumen des vollen Spanns |
| Kein 49er innerhalb eines der fünf minimalen 50-dimensionalen Schnitträume, auch mit neuen Rang-eins-Produkten. | hergeleitet und vollständig gerechnet | Andere Schnitte und andere 64er nicht erfasst |
| Auch mit bis zu vier Außenprodukten kein 49er an diesen fünf Starts. | hergeleitet und vollständig gerechnet | Fünf oder mehr Außenprodukte nicht geprüft |
| Kein neuer exakter Rangwert. | offen | \(49\le R_{\mathbb F_3}(\langle3,2,10\rangle)\le50\) bleibt. |

**Übernommen (Quelle).** [PappusData13.lean am Palomar-Commit 0599b77](https://github.com/Justus42/matmul-rank-n2m/blob/0599b77ac64d9c50a2ed6e82860221038c405ffc/lean/YangBounds/PappusData13.lean), die Listen \(\mathrm{q13}\) (ungerade Charakteristik) und \(\mathrm{terms13}\) (Charakteristik 2). Datenreihenfolge aus [PappusCheck.lean](https://github.com/Justus42/matmul-rank-n2m/blob/0599b77ac64d9c50a2ed6e82860221038c405ffc/lean/YangBounds/PappusCheck.lean). Der bekannte Rangbereich stammt aus dem [Rangregister](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/stand.yml#L1699-L1701). Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Keine Repo-Änderung.

## 1. Schnittraum: 60, 55, 50

**Hergeleitet.** Sei \(P\) der Spann der 64 linken×rechten Produktformen und \(M=M_0\otimes Y\subset P\) der Zielscheibenraum mit \(Y=K^{13}\) (hier Spaltendualraum) und \(M_0\cong K^3\). Für \(\dim L=13-m\) schränken wir die Eingabe auf \(\ker L\) ein und die Ausgabe auf den entsprechenden Spaltenraum. Schreibe \(P_L\) für das Bild von \(P\) in \(K^{12}\otimes(Y/L)\). Setze \(H=P/M\subset (K^{12}/M_0)\otimes Y\) und \(\delta(L)=\dim(H\cap(K^9\otimes L))\). Dann \(\dim P_L=3m+25-\delta(L)\). Die Zahl 25 ist der berechnete Rang von \(H\); \(\dim M=39\). Die Rechnung wählt den vollen Produktspann: Ein daraus gewählter kleinerer Produktraum mit \(M_L\) ist ein anderes Problem.

**Gerechnet.** Die vier Auswertungen über \(\mathbb F_3,\mathbb F_5,\mathbb F_7,\mathbb F_4\) erfüllen alle 6.084 Brent-Koeffizienten. In \(K^{12}/M_0\) benutze je Ausgabezeile für den inneren \(2\times2\)-Block \(x\) die drei Koordinaten \(x_{01},-x_{10},x_{00}-x_{11}-x_{01}+x_{10}\). Die Projektionsränge sind 8, 8, 9. Ihre Summe ist 25, daher ist \(H\) tatsächlich die direkte Summe der drei Projektionen \(H_c\).

**Gerechnet.** Für eindimensionales \(L=K\eta\) bestimme je Farbe und linker Richtung \(a\in\mathbb P^2(K)\) die Faser \(\{\eta:a\otimes\eta\in H_c\}\). In jeder der vier Spezialisierungen: zehn Nichtnullfasern, mit Dimensionen \(1,2,2,2,2,3,3,3,3,4\), paarweise trivialer Schnitt auch zwischen Farben. Also \(\delta(L)\le1\); 60 ist in allen vier Spezialisierungen das Minimum für \(m=12\).

**Gerechnet.** Koordinatenschnitte auf \(m=11,10\) liefern im besten Fall 55 und 51 über den drei ungeraden Primkörpern sowie 55 und 50 über \(\mathbb F_4\). Für die folgenden schiefen Schnitte und Umbauten wird ausschließlich \(\mathbb F_3\) betrachtet.

**Hergeleitet.** Für alle Zweier- und Dreierschnitte über \(\mathbb F_3\) enumeriere alle Vektoren jedes \(H_c\), fasse sie nach dem Zeilenraum ihrer \(3\times13\)-Matrix zusammen und speichere die Farbvielfachheit des Zeilenraums. \(\delta(L)\) ist die Summe der drei Logarithmen zur Basis 3 aus den jeweiligen Anzahlen der in \(L\) getragenen Matrizen (Nullmatrix inklusive). Jeder Zweierschnitt, der von solchen Zeilenräumen aufgespannt wird, ist entweder ein aufgelisteter Rang-zwei-Zeilenraum oder die Summe von zwei aufgelisteten Geraden. Bei Dimension drei: entweder ein Rang-drei-Zeilenraum, Rang zwei plus eine Gerade, zwei Rang-zwei-Räume mit Schnittgerade, oder drei Geraden. Ist die Summe der getragenen Zeilenräume kleiner als \(L\), ist \(\delta(L)\) schon bei dieser kleineren Dimension erfasst. Dies ist der Vollständigkeitsschritt, kein Stichprobenschnitt.

**Gerechnet.** Es gibt 109, 8.898, 2.896 verschiedene Zeilenräume der Ränge 1, 2, 3. Die aufgespannten Zweierschnitte mit \(\delta=1,2,3\) treten 7.968, 4.896, 20-mal auf. Die aufgespannten Dreierschnitte mit \(\delta=2,3,4,5\) treten 670.994, 121.984, 1.534, fünfmal auf. Also genau fünf Schnitte von Breite 10 mit \(\dim P_L=50\); sie stehen in Anhang B. Zwei davon haben je 52 verschiedene projizierte Produkte. Je 22.100 Auswahlen durch Löschen dreier Produkte ergaben keinen 49er, auch bei frei wählbaren Ausgaben. Für diese beiden Tests wurde geprüft, ob die Zielscheibenkoordinaten auf die gelöschten Indizes in der Projektion des Produktrelationsraums liegen.

## 2. Rang-eins-Fasern in den fünf 50er-Räumen

**Hergeleitet.** Fixiere einen der fünf Räume \(V=P_L\), \(\dim V=50\), mit \(M_L\) von Dimension 30. Für jede linke Richtung \(a\in\mathbb P^5(\mathbb F_3)\) ist \(F_a=V\cap(a\otimes\mathbb F_3^{20})\) die vollständige Rang-eins-Faser. Für \(M_L\subset H'\subset V\) trägt die Summe \(\sum_a (F_a\cap H')\) genau alle Rang-eins-Richtungen in \(H'\). Ihre Dimension ist höchstens \(\sum_a\dim F_a-\sum_a\operatorname{rk}(F_a\to V/H')\). Der zweite Summand ist der gewichtete Verlust. Für eine notwendige Bedingung darf man auch nur zählen, wie viele Fasern nicht ganz in \(H'\) liegen.

**Gerechnet.** Beim ersten Schnitt gibt es 27 Nichtnullfasern, mit Gesamtdimension 52; bei jedem der übrigen 31 mit Gesamtdimension 53. Zur vollständigen Suche nach einem Rang-eins-Spann von mindestens 49 in einer Hyperebene genügt es, höchstens drei bzw. vier aktive Fasern zuzulassen. Für jede solche Auswahl bestimmt man im 20-dimensionalen \((V/M_L)^*\) alle Formen, die auf allen übrigen Fasern verschwinden. Im ersten Schnitt bleibt keine Hyperebene, bei den anderen je 22; maximaler Rang unter diesen Kandidaten 47. Außerhalb dieser Auswahl ist die obere Schranke 48. Rang 48 wird in jeder der fünf Instanzen durch eine direkt geprüfte Hyperebene erreicht. Also kein 49er rein in \(V\).

**Hergeleitet.** Enthält ein 49er Außenprodukte, sei \(D\) der Spann aller 49 Produkte. Aus der bekannten unteren Schranke 49 folgt ihre Unabhängigkeit: Sonst könnte man zusätzliche Produktrelationen zur kürzeren Darstellung nutzen. \(D\cap V\) enthält \(M_L\) und hat höchstens Dimension 48. Es kann daher zu einem 48-Raum \(H'\subset V\) mit \(M_L\subset H'\) erweitert werden. Für höchstens drei Außenprodukte bräuchte \(H'\) mindestens 46 unabhängige Rang-eins-Produkte.

**Gerechnet.** Für 48-Räume berechne zweidimensionale Annullatoren in \((V/M_L)^*\). Bei Zielrang 46 sind höchstens sechs bzw. sieben aktive Fasern möglich. Analog zur Hyperebenenrechnung wird ihre Auswahl vollständig erfasst, nun mit zweidimensionalen Unterräumen des Annullators der übrigen Fasern. Es bleiben 138 Kandidaten im ersten und je 375 in den übrigen Schnitten. Der Rang erreicht bei diesen Kandidaten höchstens 45 bzw. 44. Also hat **jeder** 48-Raum \(H'\) einen Rang-eins-Spann von Dimension höchstens 45; insbesondere fallen bis zu drei Außenprodukte.

## 3. Vier Außenprodukte

**Gerechnet.** Setze die Mindestzahl reiner Produkte auf 45. Der entsprechende vollständige Scan lässt 2+5+5+5+5 = 22 Zwischenräume \(H'\) übrig. In jedem Fall hat \(W=\sum_a(F_a\cap H')\) Dimension 45 und \(\dim(W+M_L)=48\); der Defekt \((W+M_L)/W\) hat Dimension drei. Somit ist notwendigerweise \(H'=W+M_L=D\cap V\). Die vier Außenprodukte haben modulo \(V\) genau eine gemeinsame projektive Richtung. Normiert auf dieselbe Klasse müssen ihre drei Differenzen zu Produkt 0 den ganzen Defekt \(H'/W\) aufspannen.

**Hergeleitet.** Die vier linken Projektivrichtungen sind verschieden: Bei Gleichheit wäre ihre Differenz ein Rang-eins-Produkt in \(H'\), also in \(W\). Aber affine Unabhängigkeit im dreidimensionalen Defekt fordert nichtnulles Bild für jede Paardifferenz. Für jede projektive linke Gerade \(\mathbb P(A)\) bilde \(H'\cap(A\otimes\mathbb F_3^{20})\) und projiziere modulo \(W\). Nur wenn das Bild nicht null ist, sind Paare auf dieser Geraden zugelassen. Dieser Paargraph ist nur ein notwendiger Filter.

**Gerechnet.** Über alle 22 Zwischenräume gibt es 3.124 Vierercliquen. Für jeden Vierer bilde das lineare System \(a_i\otimes b_i-a_0\otimes b_0\in H'\), \(i=1,2,3\), und projiziere die drei Differenzen nach \(H'/W\). Für 2.756 Vierer hat die Familie von \(3\times3\)-Differenzmatrizen Dimension null. Bei 368 ist sie eindimensional; ihre eine Erzeugermatrix ist singulär. Keine Lösung hat Rang drei. Also fallen auch vier Außenprodukte.

**Offen.** Die fünf minimalen Schnitte sind nicht alle Schnitte. Insbesondere wurden Schnitträume der Dimension 51 oder 52 nicht auf alternative, kleinere Produktspannen oder Außenprodukte durchsucht. Fünf oder mehr Außenprodukte an den fünf Starts, andere Pappus-Zertifikate, andere Körper und der allgemeine Rang 49 bleiben offen. Die Resultate rechtfertigen nur die Stopplinie beim kleinen Umbau an diesen Starts.

## Anhang A: Prüfschema

**Hergeleitet.** Vollständige Enumeration für den 48-Raum: Speichere zu jeder Faser eine Basis in \(V\)-Koordinaten und in den 20 Quotientenkoordinaten \(V/M_L\). Verzweige über aktiv/inaktiv, und verwirf einen Zweig, sobald die aufgespannten Quotientenvektoren der inaktiven Fasern Rang mindestens 19 besitzen. Sobald alle Entscheidungen erzwungen sind, liste alle 2-Unterräume des verbleibenden Annullators auf und dedupliziere nach reduzierter Zeilenstufenform. Für jeden Kandidaten eliminiere in jeder Faser die zwei Restriktionsformen und bilde die Summe der verbliebenen Kerne. Für den Quartett-Test: Zu jedem Paar linker Richtungen ist die Gerade eindeutig; prüfe alle 11.011 Geraden in \(\mathbb P^5(\mathbb F_3)\), bilde die Vierercliquen und löse gemeinsam die drei Differenzgleichungen. Auflösung in \(H'/W\) liefert eine lineare Familie von \(3\times3\)-Matrizen. In den gerechneten Fällen ist ihre Dimension höchstens eins; damit genügt der Determinantentest an einem Erzeuger.

## Anhang B: Nullbasierte Daten

**Gerechnet.** Die fünf Schnitte sind die Zeilenräume der jeweils drei Zeilen unter „rows“. Für „annihilator“ steht die 20-stellige Koordinatenfolge in den drei Farbblöcken (Farbreihenfolge aus §1, Basis je Farbe durch die ersten unabhängigen Projektionen in Produktreihenfolge). „allowedLines“ ist die Zahl zulässiger projektiver linker Geraden; „cosetImageDimensions“ zählt die Vierer nach Dimension der linearen Familie der Differenzmatrizen.

```json
[
  {
    "cut": 1,
    "rows": [
      [
        0,
        0,
        1,
        0,
        2,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      [
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        1,
        0,
        0,
        0,
        0,
        0
      ],
      [
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        1,
        0,
        0,
        0,
        0
      ]
    ],
    "candidate48": [
      {
        "annihilator": [
          "00000000000000100000",
          "00000000000000000001"
        ],
        "pureRank": 45,
        "targetDefect": 3,
        "allowedLines": 220,
        "cliques": 508,
        "cosetImageDimensions": {
          "0": 400,
          "1": 108
        }
      },
      {
        "annihilator": [
          "00000000000000100012",
          "00000000000000001012"
        ],
        "pureRank": 45,
        "targetDefect": 3,
        "allowedLines": 220,
        "cliques": 508,
        "cosetImageDimensions": {
          "0": 400,
          "1": 108
        }
      }
    ]
  },
  {
    "cut": 2,
    "rows": [
      [
        1,
        0,
        0,
        0,
        1,
        2,
        1,
        2,
        0,
        2,
        1,
        1,
        2
      ],
      [
        0,
        1,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        1,
        0
      ],
      [
        0,
        0,
        0,
        1,
        2,
        0,
        0,
        0,
        0,
        1,
        2,
        2,
        1
      ]
    ],
    "candidate48": [
      {
        "annihilator": [
          "00010000000000000000",
          "00000010001000000000"
        ],
        "pureRank": 45,
        "targetDefect": 3,
        "allowedLines": 79,
        "cliques": 89,
        "cosetImageDimensions": {
          "0": 84,
          "1": 5
        }
      },
      {
        "annihilator": [
          "00000010001000000000",
          "00000000000000001100"
        ],
        "pureRank": 45,
        "targetDefect": 3,
        "allowedLines": 102,
        "cliques": 143,
        "cosetImageDimensions": {
          "0": 126,
          "1": 17
        }
      },
      {
        "annihilator": [
          "00000010001000000000",
          "00000000000001000000"
        ],
        "pureRank": 45,
        "targetDefect": 3,
        "allowedLines": 81,
        "cliques": 103,
        "cosetImageDimensions": {
          "0": 95,
          "1": 8
        }
      },
      {
        "annihilator": [
          "00010000000000000000",
          "00000000000001000000"
        ],
        "pureRank": 45,
        "targetDefect": 3,
        "allowedLines": 79,
        "cliques": 87,
        "cosetImageDimensions": {
          "0": 83,
          "1": 4
        }
      },
      {
        "annihilator": [
          "00000000010000000000",
          "00000000000001000000"
        ],
        "pureRank": 45,
        "targetDefect": 3,
        "allowedLines": 92,
        "cliques": 105,
        "cosetImageDimensions": {
          "0": 101,
          "1": 4
        }
      }
    ]
  },
  {
    "cut": 3,
    "rows": [
      [
        0,
        1,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      [
        0,
        0,
        1,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      [
        0,
        0,
        0,
        1,
        2,
        0,
        0,
        0,
        0,
        1,
        2,
        0,
        0
      ]
    ],
    "candidate48": [
      {
        "annihilator": [
          "00000000010100000000",
          "00000000000000100000"
        ],
        "pureRank": 45,
        "targetDefect": 3,
        "allowedLines": 92,
        "cliques": 105,
        "cosetImageDimensions": {
          "0": 101,
          "1": 4
        }
      },
      {
        "annihilator": [
          "01200000000000000000",
          "00000001001000000000"
        ],
        "pureRank": 45,
        "targetDefect": 3,
        "allowedLines": 79,
        "cliques": 89,
        "cosetImageDimensions": {
          "0": 84,
          "1": 5
        }
      },
      {
        "annihilator": [
          "01200000000000000000",
          "00000000000000100000"
        ],
        "pureRank": 45,
        "targetDefect": 3,
        "allowedLines": 79,
        "cliques": 87,
        "cosetImageDimensions": {
          "0": 83,
          "1": 4
        }
      },
      {
        "annihilator": [
          "00000001001000000000",
          "00000000000000001001"
        ],
        "pureRank": 45,
        "targetDefect": 3,
        "allowedLines": 102,
        "cliques": 143,
        "cosetImageDimensions": {
          "0": 126,
          "1": 17
        }
      },
      {
        "annihilator": [
          "00000001001000000000",
          "00000000000000100000"
        ],
        "pureRank": 45,
        "targetDefect": 3,
        "allowedLines": 81,
        "cliques": 103,
        "cosetImageDimensions": {
          "0": 95,
          "1": 8
        }
      }
    ]
  },
  {
    "cut": 4,
    "rows": [
      [
        1,
        0,
        0,
        0,
        1,
        0,
        0,
        2,
        0,
        2,
        1,
        1,
        2
      ],
      [
        0,
        1,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        1,
        0
      ],
      [
        0,
        0,
        0,
        1,
        2,
        0,
        0,
        0,
        0,
        1,
        2,
        2,
        1
      ]
    ],
    "candidate48": [
      {
        "annihilator": [
          "00110000000000000000",
          "00000000000000010100"
        ],
        "pureRank": 45,
        "targetDefect": 3,
        "allowedLines": 102,
        "cliques": 143,
        "cosetImageDimensions": {
          "0": 126,
          "1": 17
        }
      },
      {
        "annihilator": [
          "00110000000000000000",
          "00000000010000000000"
        ],
        "pureRank": 45,
        "targetDefect": 3,
        "allowedLines": 79,
        "cliques": 89,
        "cosetImageDimensions": {
          "0": 84,
          "1": 5
        }
      },
      {
        "annihilator": [
          "00110000000000000000",
          "00000000000000001000"
        ],
        "pureRank": 45,
        "targetDefect": 3,
        "allowedLines": 81,
        "cliques": 103,
        "cosetImageDimensions": {
          "0": 95,
          "1": 8
        }
      },
      {
        "annihilator": [
          "00001000000000000000",
          "00000000000000001000"
        ],
        "pureRank": 45,
        "targetDefect": 3,
        "allowedLines": 92,
        "cliques": 105,
        "cosetImageDimensions": {
          "0": 101,
          "1": 4
        }
      },
      {
        "annihilator": [
          "00000000010000000000",
          "00000000000000001000"
        ],
        "pureRank": 45,
        "targetDefect": 3,
        "allowedLines": 79,
        "cliques": 87,
        "cosetImageDimensions": {
          "0": 83,
          "1": 4
        }
      }
    ]
  },
  {
    "cut": 5,
    "rows": [
      [
        0,
        1,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0,
        0
      ],
      [
        0,
        0,
        1,
        0,
        2,
        0,
        0,
        2,
        1,
        1,
        0,
        0,
        0
      ],
      [
        0,
        0,
        0,
        1,
        2,
        0,
        0,
        0,
        0,
        1,
        2,
        0,
        0
      ]
    ],
    "candidate48": [
      {
        "annihilator": [
          "00001020000000000000",
          "00000000010100000000"
        ],
        "pureRank": 45,
        "targetDefect": 3,
        "allowedLines": 79,
        "cliques": 89,
        "cosetImageDimensions": {
          "0": 84,
          "1": 5
        }
      },
      {
        "annihilator": [
          "00000000010100000000",
          "00000000000000010000"
        ],
        "pureRank": 45,
        "targetDefect": 3,
        "allowedLines": 79,
        "cliques": 87,
        "cosetImageDimensions": {
          "0": 83,
          "1": 4
        }
      },
      {
        "annihilator": [
          "01200000000000000000",
          "00000000000000010000"
        ],
        "pureRank": 45,
        "targetDefect": 3,
        "allowedLines": 92,
        "cliques": 105,
        "cosetImageDimensions": {
          "0": 101,
          "1": 4
        }
      },
      {
        "annihilator": [
          "00001020000000000000",
          "00000000000000001001"
        ],
        "pureRank": 45,
        "targetDefect": 3,
        "allowedLines": 102,
        "cliques": 143,
        "cosetImageDimensions": {
          "0": 126,
          "1": 17
        }
      },
      {
        "annihilator": [
          "00001020000000000000",
          "00000000000000010000"
        ],
        "pureRank": 45,
        "targetDefect": 3,
        "allowedLines": 81,
        "cliques": 103,
        "cosetImageDimensions": {
          "0": 95,
          "1": 8
        }
      }
    ]
  }
]
```
