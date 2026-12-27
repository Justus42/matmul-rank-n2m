# m15-r3h: unabhängige Prüfschritte

Read-only Lesestand 9064d15b0629782c00cc10bb3cbb9301b9776aef. Bericht separat.
Voraussetzungen und Registerabdeckung sind im Bericht §§0–1 abgegrenzt.

Aus jedem Verzeichnis ausführbar: PYTHONSAFEPATH=1 sh /Pfad/run.sh.
C++17 und Python 3, Standardbibliotheken. Der Lauf erzeugt Zwischenregister
in einem temporären Verzeichnis und vergleicht die gelieferten finalen
Register byteweise. ref/source-sha256.txt ordnet die Eingabedateien dem
gepinnten Repo zu. Keine Netzverbindung erforderlich.

- test.cpp: ganze primitive polynomiale ξ-Vektoren und gemeinsames Y-W.
- coupled.cpp: rohe Auswertung und Polynom in einem gemeinsamen Quotienten.
- budget.cpp: Punktbudget und gemischter Summenpreis; D=3.
- general.cpp: gleicher Test mit u≤3, auch für D=4 im linearen Sechserraum.
- yrank.cpp: exakter generischer Y-Pfadrang, mit optionaler CLMUL-Beschleunigung.
- saturation.cpp, sat19.cpp: lokale Hyperebenen und polynomiale Korrekturen bei Nr.13/19.
- module.py: formale Modulgegenmodelle, Reihenarithmetik und
  Irreduzibilität der beiden Erweiterungsmoduli.
- independent.py: unabhängige lokale Gleichungen durch F16-Auswertung,
  Spezialfarben und F256, einschließlich absichtlicher Fehlbedingung.
- summary.py: tabellarische Zusammenfassung der finalen Register
  (aus diesem Verzeichnis: python3 src/summary.py).

Referenzzeilen sind Oberraum-markierte Reste, keine Brent-Faktorlisten.
Ein CAP wäre ein offener Zweig, nicht ein Ausschluss. Der volle Lauf
meldet keine CAP-Markierung. Die Prüfung umfasst nicht h≥7 der letzten
drei Zeilen. Negative Aussagen relativ zu den übernommenen Eingängen.

Format im Restregister:
PASS B* l0 W g n s1 ... sn | T1 ... Ta sig M nodes N EY R wp W1 ... W7 YR q qsum
Bitmasken W, Wp enthalten 0 (Bit 0). Ein Feld Wp=1 bedeutet den Nullraum.
s_i sind Koeffizientenmasken von Δξ in F2[v]. sig M zählt die in der
jeweiligen Oberraumwahl erreichbaren Signaturen; nodes N die bis zur
ersten positiven Wahl oder zur vollständigen Negativentscheidung
besuchten Signaturhüllen. Bei positiver Wahl wird die Oberraum-Markierung
beibehalten, nicht die Vollständigkeit der darin enthaltenen Hüllen beansprucht.
EY R ist die binäre Rangzahl der maximalen rohen Y-Auswertung. YR q qsum
sind der generische Gesamt- und lokale Summenrang. In den beiden
cut-Registern geben p,F,pol die Hyperebene und die polynomiale
Korrekturliste an.
