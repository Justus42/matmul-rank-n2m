Außerhalb der Stufen, ungeprüft, kein Status.

# Pappus-Spaltenschnitte: zertifizierbare Obergrenzen für Breiten 80–200

Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand auf [main](https://github.com/Justus42/matmul-rank-n2m/commit/34b7f1e8e2e817dbd251e81c9f088480e4b0bcf2). Kein Repo-Eingriff, kein Lean-Lauf. Alle Obergrenzen gelten für ⟨3,2,m⟩ über **jedem Körper mit mindestens drei Elementen**.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Die Schnitte verbessern **genau 6 der 121 Breiten** gegenüber der optimalen Kombination der älteren Eingänge. | gerechnet, vollständige ganzzahlige DP und unabhängiger Bitmengen-Test | Keine Aussage über andere Konstruktionen oder globale Optimalität. |
| Drei der sechs Gewinne sind neue Zusammensetzungen: **195→958, 196→963, 197→968**. | hergeleitet, je F108 plus ein Schnittblock | Eine bereits vorhandene Subadditivitätslemma-Instanz und die drei Schnittbausteine in Lean bereitstellen. |
| Bei allen drei 195–197 genügt derselbe Zuschlag von 486 zum Schnittwert; keine neuen Grundzertifikate. | hergeleitet, Direktsumme nach Spalten | Symbolische Schnittrechnung aus #1639 noch nicht unabhängig gegengelesen. |

## Nur die Gewinne durch die neuen Schnitte

| Breite | Vorher (inkl. F40) | Neu | Blockbreiten | Termrechnung |
|---:|---:|---:|---|---|
| 96 | 473 | **472** | 96 | 472 = 472 |
| 97 | 478 | **477** | 97 | 477 = 477 |
| 98 | 483 | **482** | 98 | 482 = 482 |
| 195 | 959 | **958** | 99 + 96 | 486 + 472 = 958 |
| 196 | 964 | **963** | 99 + 97 | 486 + 477 = 963 |
| 197 | 969 | **968** | 99 + 98 | 486 + 482 = 968 |

**Gerechnet.** Gegen die isolierte Formel B-043 für die Obergrenze sieht die Tabelle an 104 Breiten besser aus. Das ist nicht der Neuheitsvergleich: Viele Gewinne entstehen schon durch alte Blöcke. F40 (37→182) allein verschärft den registrierten Vergleich zusätzlich bei 87, 136, 161, 173 und 186. Auch diese fünf zählen nicht als Schnitterfolge. Beispiele ohne neuen Gewinn: **124→609** war schon 99+25; **198→972** war schon 99+99. Die 115 unveränderten Zeilen bleiben als Referenz und haben ebenfalls Baupläne.

## Was als Zertifikat dient

**Übernommen (Quelle).** Alte Eingänge: [B-043 / Palomar](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000056&version=1) mit `upper_floor25` für alle Breiten ab 3, die kleinen Formate 13–16, F27 (25→123) und F108 (99→486). F40 (37→182) steht separat als `tensorRank_3_2_37_le` in [KernsatzEnd.lean](https://github.com/Justus42/matmul-rank-n2m/blob/34b7f1e8e2e817dbd251e81c9f088480e4b0bcf2/lean/YangBounds/KernsatzEnd.lean). Für eventuelle Restbreiten 1 und 2 sind die universellen Obergrenzen 6 (naiv) bzw. 11 (Strassen für die ersten zwei Zeilen, vier Produkte in der dritten Zeile) zulässig. Keine davon wird in den sechs Gewinnzeugen gebraucht.

**Übernommen (Quelle).** Neue Eingänge: [drei Schnitte und ihre symbolischen Relationen](https://github.com/Justus42/matmul-rank-n2m/blob/34b7f1e8e2e817dbd251e81c9f088480e4b0bcf2/erkundung/moonshots/schnitt-486/chatgpt-schnitt-allgemein.md) aus [#1639](https://github.com/Justus42/matmul-rank-n2m/pull/1639): 96→472, 97→477, 98→482. Je Baustein wurden sechs konkrete Brent-Zertifikate unabhängig nachgerechnet, darunter F₄. Die symbolischen Identitäten liefern den körperallgemeinen Eingang und waren nach #1639 noch nicht unabhängig gegengelesen. Die Reihen 195–197 erben dessen Belegstand.

**Hergeleitet.** Für eine Listenzerlegung \(m=m_1+\cdots+m_s\) zerlegt man nur die Spalten der rechten Matrix \(B=[B_1|\cdots|B_s]\), verwendet dasselbe A in jedem Block und schreibt \(AB_i\) in seinen Ausgabeblock. Damit gilt \(R(m)\le\sum_i R(m_i)\). Die Koeffizienten eines Blocks außerhalb seines rechteingabeseitigen und ausgabeseitigen Spaltenintervalls sind null; alle gemischten Brent-Einträge stimmen daher automatisch. Die JSON-Datei legt **je Breite** einen exakten Blockplan mit Quellen-IDs vor. Das ist ein Kompositionszertifikat, keine abgeflachte Koeffizientenliste pro Breite.

**Gerechnet.** Dynamische Programmierung mit Startwert 0 und vollständiger Minimierung über alle registrierten, schon vorhandenen und neuen Bausteine bis Breite 200. Die beiden Vergleichsreihen „nur B-043“ bzw. „B-043 plus F40“ enthalten bereits alle ihre Blockkombinationen. Als unabhängige Kontrolle propagiert das Python-Programm unten nicht die Minima, sondern für jede Breite die ganze Menge erreichbarer Termzahlen (Bitmenge). Zusätzlich prüft es für jeden der 242 gespeicherten alten/neuen Baupläne Breite und Produktzahl. Optimal nur in diesem definierten Baukasten, kein Katalogabgleich.

**Für Lean.** Priorität sind **drei** Eingangslemmata (96, 97, 98). Die drei neuen zusammengesetzten Zeilen folgen dann aus derselben Spalten-Subadditivität mit dem schon vorhandenen 99er. Keine 121 separaten Aussagen und kein erneuter großer Koeffizientenexport sind nötig. Die volle Tabelle ist als generierte Referenz brauchbar; die sechs verschärften Zeilen eignen sich für eine kleine gebündelte Aussage.

## Vollständige Tabelle

`B043_n` ist der Baustein mit Breite n nach `upper_floor25`; `F108` bezeichnet 99→486, `F40` bezeichnet 37→182. Die Tabelle zeigt das beste frühere Resultat inkl. F40 und danach den optimalen Bauplan.

| m | Vorher | Mit Schnitten | Zertifikat: Blockbreiten (Baustein-IDs) |
|---:|---:|---:|---|
| 80 | 394 | 394 | 80 (B043_80) |
| 81 | 399 | 399 | 81 (B043_81) |
| 82 | 404 | 404 | 82 (B043_82) |
| 83 | 409 | 409 | 83 (B043_83) |
| 84 | 414 | 414 | 84 (B043_84) |
| 85 | 419 | 419 | 85 (B043_85) |
| 86 | 424 | 424 | 86 (B043_86) |
| 87 | 428 | 428 | 50 + 37 (B043_50, F40) |
| 88 | 433 | 433 | 88 (B043_88) |
| 89 | 438 | 438 | 89 (B043_89) |
| 90 | 443 | 443 | 90 (B043_90) |
| 91 | 448 | 448 | 91 (B043_91) |
| 92 | 453 | 453 | 92 (B043_92) |
| 93 | 458 | 458 | 93 (B043_93) |
| 94 | 463 | 463 | 94 (B043_94) |
| 95 | 468 | 468 | 95 (B043_95) |
| 96 | 473 | **472** | 96 (F108cut96) |
| 97 | 478 | **477** | 97 (F108cut97) |
| 98 | 483 | **482** | 98 (F108cut98) |
| 99 | 486 | 486 | 99 (F108) |
| 100 | 492 | 492 | 100 (B043_100) |
| 101 | 497 | 497 | 101 (B043_101) |
| 102 | 501 | 501 | 99 + 3 (F108, B043_3) |
| 103 | 506 | 506 | 99 + 4 (F108, B043_4) |
| 104 | 511 | 511 | 99 + 5 (F108, B043_5) |
| 105 | 516 | 516 | 99 + 6 (F108, B043_6) |
| 106 | 521 | 521 | 99 + 7 (F108, B043_7) |
| 107 | 526 | 526 | 99 + 8 (F108, B043_8) |
| 108 | 531 | 531 | 99 + 9 (F108, B043_9) |
| 109 | 536 | 536 | 99 + 10 (F108, B043_10) |
| 110 | 541 | 541 | 99 + 11 (F108, B043_11) |
| 111 | 546 | 546 | 99 + 12 (F108, B043_12) |
| 112 | 550 | 550 | 99 + 13 (F108, B043_13) |
| 113 | 555 | 555 | 99 + 14 (F108, B043_14) |
| 114 | 560 | 560 | 99 + 15 (F108, B043_15) |
| 115 | 565 | 565 | 99 + 16 (F108, B043_16) |
| 116 | 570 | 570 | 99 + 17 (F108, B043_17) |
| 117 | 575 | 575 | 99 + 18 (F108, B043_18) |
| 118 | 580 | 580 | 99 + 19 (F108, B043_19) |
| 119 | 585 | 585 | 99 + 20 (F108, B043_20) |
| 120 | 590 | 590 | 99 + 21 (F108, B043_21) |
| 121 | 595 | 595 | 99 + 22 (F108, B043_22) |
| 122 | 600 | 600 | 99 + 23 (F108, B043_23) |
| 123 | 605 | 605 | 99 + 24 (F108, B043_24) |
| 124 | 609 | 609 | 99 + 25 (F108, B043_25) |
| 125 | 614 | 614 | 99 + 26 (F108, B043_26) |
| 126 | 619 | 619 | 99 + 27 (F108, B043_27) |
| 127 | 624 | 624 | 99 + 28 (F108, B043_28) |
| 128 | 629 | 629 | 99 + 29 (F108, B043_29) |
| 129 | 634 | 634 | 99 + 30 (F108, B043_30) |
| 130 | 639 | 639 | 99 + 31 (F108, B043_31) |
| 131 | 644 | 644 | 99 + 32 (F108, B043_32) |
| 132 | 649 | 649 | 99 + 33 (F108, B043_33) |
| 133 | 654 | 654 | 99 + 34 (F108, B043_34) |
| 134 | 659 | 659 | 99 + 35 (F108, B043_35) |
| 135 | 664 | 664 | 99 + 36 (F108, B043_36) |
| 136 | 668 | 668 | 99 + 37 (F108, F40) |
| 137 | 673 | 673 | 99 + 38 (F108, B043_38) |
| 138 | 678 | 678 | 99 + 39 (F108, B043_39) |
| 139 | 683 | 683 | 99 + 40 (F108, B043_40) |
| 140 | 688 | 688 | 99 + 41 (F108, B043_41) |
| 141 | 693 | 693 | 99 + 42 (F108, B043_42) |
| 142 | 698 | 698 | 99 + 43 (F108, B043_43) |
| 143 | 703 | 703 | 99 + 44 (F108, B043_44) |
| 144 | 708 | 708 | 99 + 45 (F108, B043_45) |
| 145 | 713 | 713 | 99 + 46 (F108, B043_46) |
| 146 | 718 | 718 | 99 + 47 (F108, B043_47) |
| 147 | 723 | 723 | 99 + 48 (F108, B043_48) |
| 148 | 728 | 728 | 99 + 49 (F108, B043_49) |
| 149 | 732 | 732 | 99 + 50 (F108, B043_50) |
| 150 | 737 | 737 | 99 + 51 (F108, B043_51) |
| 151 | 742 | 742 | 99 + 52 (F108, B043_52) |
| 152 | 747 | 747 | 99 + 53 (F108, B043_53) |
| 153 | 752 | 752 | 99 + 54 (F108, B043_54) |
| 154 | 757 | 757 | 99 + 55 (F108, B043_55) |
| 155 | 762 | 762 | 99 + 56 (F108, B043_56) |
| 156 | 767 | 767 | 99 + 57 (F108, B043_57) |
| 157 | 772 | 772 | 99 + 58 (F108, B043_58) |
| 158 | 777 | 777 | 99 + 59 (F108, B043_59) |
| 159 | 782 | 782 | 99 + 60 (F108, B043_60) |
| 160 | 787 | 787 | 99 + 61 (F108, B043_61) |
| 161 | 791 | 791 | 99 + 37 + 25 (F108, F40, B043_25) |
| 162 | 796 | 796 | 99 + 63 (F108, B043_63) |
| 163 | 801 | 801 | 99 + 64 (F108, B043_64) |
| 164 | 806 | 806 | 99 + 65 (F108, B043_65) |
| 165 | 811 | 811 | 99 + 66 (F108, B043_66) |
| 166 | 816 | 816 | 99 + 67 (F108, B043_67) |
| 167 | 821 | 821 | 99 + 68 (F108, B043_68) |
| 168 | 826 | 826 | 99 + 69 (F108, B043_69) |
| 169 | 831 | 831 | 99 + 70 (F108, B043_70) |
| 170 | 836 | 836 | 99 + 71 (F108, B043_71) |
| 171 | 841 | 841 | 99 + 72 (F108, B043_72) |
| 172 | 846 | 846 | 99 + 73 (F108, B043_73) |
| 173 | 850 | 850 | 99 + 37 + 37 (F108, F40, F40) |
| 174 | 855 | 855 | 99 + 75 (F108, B043_75) |
| 175 | 860 | 860 | 99 + 76 (F108, B043_76) |
| 176 | 865 | 865 | 99 + 77 (F108, B043_77) |
| 177 | 870 | 870 | 99 + 78 (F108, B043_78) |
| 178 | 875 | 875 | 99 + 79 (F108, B043_79) |
| 179 | 880 | 880 | 99 + 80 (F108, B043_80) |
| 180 | 885 | 885 | 99 + 81 (F108, B043_81) |
| 181 | 890 | 890 | 99 + 82 (F108, B043_82) |
| 182 | 895 | 895 | 99 + 83 (F108, B043_83) |
| 183 | 900 | 900 | 99 + 84 (F108, B043_84) |
| 184 | 905 | 905 | 99 + 85 (F108, B043_85) |
| 185 | 910 | 910 | 99 + 86 (F108, B043_86) |
| 186 | 914 | 914 | 99 + 50 + 37 (F108, B043_50, F40) |
| 187 | 919 | 919 | 99 + 88 (F108, B043_88) |
| 188 | 924 | 924 | 99 + 89 (F108, B043_89) |
| 189 | 929 | 929 | 99 + 90 (F108, B043_90) |
| 190 | 934 | 934 | 99 + 91 (F108, B043_91) |
| 191 | 939 | 939 | 99 + 92 (F108, B043_92) |
| 192 | 944 | 944 | 99 + 93 (F108, B043_93) |
| 193 | 949 | 949 | 99 + 94 (F108, B043_94) |
| 194 | 954 | 954 | 99 + 95 (F108, B043_95) |
| 195 | 959 | **958** | 99 + 96 (F108, F108cut96) |
| 196 | 964 | **963** | 99 + 97 (F108, F108cut97) |
| 197 | 969 | **968** | 99 + 98 (F108, F108cut98) |
| 198 | 972 | 972 | 99 + 99 (F108, F108) |
| 199 | 978 | 978 | 100 + 99 (B043_100, F108) |
| 200 | 983 | 983 | 101 + 99 (B043_101, F108) |

## Anhang: unabhängiger Prüfer

Als `pruefe_spaltenschnitte.py` neben `spaltenschnitte-80-200.json` speichern und mit Python 3 ausführen.

```python
import json
from pathlib import Path
p=Path(__file__).with_name("spaltenschnitte-80-200.json")
d=json.loads(p.read_text())
lo,hi=d["range"]
A=d["symbols"]
# Independent generating-function check. Bit j represents an achievable cost j.
def reachable(ids):
    v=[1]+[0]*hi
    for m in range(1,hi+1):
        for i in ids:
            w,r=A[i]["m"],A[i]["r"]
            if w<=m:v[m]|=v[m-w]<<r
    return [((x&-x).bit_length()-1) for x in v]
olds=[i for i in A if i!="F40" and not i.startswith("F108cut")]
base=reachable(olds); pre=reachable(olds+["F40"]); post=reachable(list(A))
rows=d["rows"]
assert [z["m"] for z in rows]==list(range(lo,hi+1))
def check(words,m,r):
    assert sum(A[i]["m"] for i in words)==m
    assert sum(A[i]["r"] for i in words)==r
for z in rows:
    m=z["m"]
    assert [base[m],pre[m],post[m]]==[z["before_registered"],z["before_with_F40"],z["upper"]]
    check(z["before_recipe"],m,pre[m]); check(z["recipe"],m,post[m])
    assert z["gain"]==pre[m]-post[m]
assert [(z["m"],z["upper"]) for z in rows if z["gain"]]==[(96,472),(97,477),(98,482),(195,958),(196,963),(197,968)]
print(f"{len(rows)} Breiten, 3 Vergleichsreihen und 242 Bauplaene geprueft")
```


## Nachrechnung (Begleitchat)

**gerechnet.** Dots Prüfer lief unverändert gegen `spaltenschnitte-80-200.json` („121 Breiten, 3 Vergleichsreihen und 242 Bauplaene geprueft“). Eine eigene dynamische Programmierung ergab dieselben sechs Gewinne: 96, 97, 98, 195, 196 und 197. Sie lief über B-043 (5m − ⌊2m/25⌋), die exakten Werte 13–16, F27, F40, F108 und die drei Schnitte.
