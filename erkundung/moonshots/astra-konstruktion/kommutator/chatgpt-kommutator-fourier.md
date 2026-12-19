Außerhalb der Stufen, ungeprüft, kein Status.

# Projektiver Kommutator: Verdünnung, Fourier-Reparatur und Grenze der gezielten Rekonstruktion

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Für eine frei gewählte projektive Stützstellenmenge \(S\) genügt \(R(\langle n,p,|S|\rangle)\le(n+p)|S|+\sum_e c_e(S)\); \(c_e\) zählt die nichtnull projizierten Punkte nach Weglassen der Koordinate \(e\). | hergeleitet; Faserformel für kleine Felder exakt getestet | unabhängige Gegenlesung |
| Auf dem \(\mathbb F_5\)-Torus für \((4,4)\) sparen disjunkte Strassen-Rechtecke \(59.517.152\) Randprodukte. Bei \(m=4^{15}\) erhält man \(r\le12.825.384.736\), Rate \(11{,}9445703\ldots\). | hergeleitet: Fourier-Schalter; gerechnet: sämtliche Aktivierungsmasken | keine ausgeschriebene Milliardenzerlegung; kein Katalog- oder Laufzeitvergleich |
| Spektrale Kürzung auf höchstens sieben Nullkoordinaten pro Mode ergibt \(m=1.044.612.864\), \(r\le12.532.380.924\), Rate \(11{,}9971535\ldots\). Die Sechser-Schwelle landet mit dieser Bauweise bei \(12{,}1275047\ldots\). | hergeleitet: zwei gerichtete Modenmengen; gerechnet: Summe der Masken | keine Behauptung, dass diese Schalen alle möglichen Auswahlen optimieren |
| Gezieltes Rekonstruieren nur der nötigen Koeffizienten durch Punktauswertungen spart bei der Sechser-Schwelle höchstens 885.808 Grundprodukte, bei der Siebener-Schwelle höchstens 51.416. Mit derselben Randkorrektur reicht das nicht für einen Sechser unter Rate 12. | hergeleitet: Translationsmittel der Rangmatrix; gerechnet: exakte Ganzzahlschranke | gilt für getrennte Punktauswertung pro Kanal, nicht für beliebige gemeinsame Grundprodukte |

**Übernommen (Quelle).** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Dieser Bericht setzt die Übergabe zum projektiven Kommutator fort ([Ablage #1657](https://github.com/Justus42/matmul-rank-n2m/pull/1657)). Für den früheren endlichen Satz hat Claude vier kleine vollständige Bilinearverfahren geprüft; das deckt die folgenden Kürzungen, Fourier-Kopplungen und Schranken nicht ab. Keine Repo-Änderung, kein Lean und kein Prioritätsurteil.

## 1. Stützstellen kürzen und den Rand exakt zählen

**Hergeleitet.** Setze \(s=np\), \(K=\mathbb F_q\), \(q\ge3\), Restgrad \(d=1\) modulo \(q-1\). Wähle \(S\subseteq\mathbb P^{s-1}(K)\) und einen Repräsentanten pro Punkt. Kodiert werden Funktionen im Restgrad \(d\), die außerhalb von \(S\) null sind. Das Produkt mit der linken Linearform ist ebenfalls auf \(S\) getragen; deshalb kosten im direkten Kommutator die erste Schicht \(p|S|\) und die zweite \(n|S|\). Die zweite Schicht muss nur auf den ausgegebenen Punkten von \(S\) berechnet werden. Der Rest sind die Topkoeffizienten \(U_e\) aus dem früheren Beweis, nun von \(S\) nach \(S\) eingeschränkt.

**Hergeleitet.** Im Vektorraum der Einzelgrade kleiner \(q\) gilt
\[
 U_e f(x_{\ne e})=-\sum_{u\in K}f(x_1,\dots,x_{e-1},u,x_{e+1},\dots,x_s).
\]
Das folgt aus den Potenzsummen in \(K\), die für Exponenten \(0,\dots,q-2\) null und für \(q-1\) gleich \(-1\) sind. Die Projektion eines Repräsentanten durch Weglassen von \(e\) sei \(c w\), wo \(w\) der gewählte Repräsentant der **nichtnull** Bildrichtung ist. Eine Eingabespalte in derselben Faser trägt mit Faktor \(c^{-d}\) zur Summe bei, und die Ausgabe in der Faser erhält den Gegenfaktor \(c^d\), jeweils mit dem Skalierungsfaktor ihres eigenen Repräsentanten. Damit ist der korrigierende Block pro nichtleerer Faser Rang eins. Am Achsenpunkt mit Nullprojektion verschwindet er, weil \(\sum_{u\in K^\times}u^d=0\). Das beweist die erste Zeile der Tabelle. Für \(s=4\), \(q=3,5\) wurden 1.156 bzw. 4.900 Einträge der eingeschränkten Randoperatoren separat durch Interpolation nachgerechnet.

**Gerechnet.** Über \(\mathbb F_5\) liefert \(S\) mit allen Koordinaten nichtnull außer einer, die auch null sein darf, bei \(s=16\) die Breite \(m=5\cdot4^{14}=1.342.177.280\) und Rate \(11{,}95\). Der frühere volle projektive Block hatte gut 38 Milliarden Spalten. Der kürzere Block bleibt also weit von Kataloggrößen entfernt.

**Hergeleitet.** Eine Grenze der **getrennten** Faserzählung folgt aus der [diskreten Loomis–Whitney-Ungleichung, Satz 2.5 in *Worst-case optimal join algorithms*](https://cs.stanford.edu/~chrismre/papers/paper49.Ngo.pdf#page=5): Der homogene Lift von \(S\) hat \((q-1)m\) Punkte. Seine Projektion hat in Koordinate \(e\) genau \((q-1)c_e+\delta_e\) Punkte, wobei \(\delta_e\in\{0,1\}\) für den Achsenpunkt steht. Somit
\[
 ((q-1)m)^{s-1}\le\prod_e((q-1)c_e+\delta_e).
\]
Für \(s=16,q=5\) und \(\sum c_e\le4m-1\) folgt aus AM–GM \((4m)^{15}\le(m+3/4)^{16}\). Der kleinste zulässige ganzzahlige Wert dieser notwendigen Bedingung ist \(1.073.741.812\) (die kleinen Werte bis 12 separat, danach Monotonie von \((m+3/4)^{16}/m^{15}\)). **Keine Ranguntergrenze** bei gemeinsamer Randkorrektur: §2 spart tatsächlich Produkte durch Kopplung.

## 2. Auf dem Torus: Randprodukte zwischen Koordinaten teilen

**Hergeleitet.** Beschränke \(S\) auf Punkte mit allen Koordinaten nichtnull. Mit \(r=q-1\) sind das \(N=r^{s-1}\) Punkte. Ein Restgrad \(d\) besteht aus Charakteren \(x^\alpha\) mit \(\alpha\in(\mathbb Z/r)^s\) und \(\sum\alpha_e=d\). Die Fasersumme aus §1 wirkt auf \(x^\alpha\) als Multiplikation mit \(-\sum_{c\in K^\times}c^{\alpha_e}\). Der Faktor ist eins für \(\alpha_e=0\), sonst null. Dementsprechend ist die komplette Randkorrektur pro Mode ein gewöhnliches Matrix-Vektor-Produkt, in dem nur die Kanten \(E(\alpha)=\{(i,k):\alpha_{ik}=0\}\) aktiv sind. In diesem Basiswechsel wird kein billiges Laufzeit-Backend behauptet; lineare Operationen werden nur nicht als bilineare Produkte gezählt.

**Hergeleitet.** Wähle pro Maske möglichst viele **kantendisjunkte** \(2\times2\)-Rechtecke. Paarweise zusammengefasste Moden derselben Maske verwenden auf jedem Rechteck einen Strassen-Block mit sieben statt acht Produkten; übrige aktive Einträge bleiben einzeln. Über \(\mathbb F_5\) ist \(r=4\). Für eine Maske mit \(z\) aktiven Koordinaten ist die Zahl der zugehörigen Moden im Gewicht \(d=1\)
\[
 C_z=\frac{3^{16-z}-(-1)^{16-z}}4.
\]
Das folgt durch Faltung der drei nichtnull Reste mod 4 (nicht über \(K\) dividierte Integerzählung). Im Gewicht null lautet die Zählung \((3^{16-z}+3(-1)^{16-z})/4\). Der Prüfer enumeriert alle \(2^{16}\) Masken. Die DP für kantendisjunkte Rechtecke entfernt jeweils die vier Kanten eines zulässigen Rechtecks und nimmt das Maximum; deshalb wird kein Produkt doppelt eingespart.

**Gerechnet.** Vor Kopplung: \(4^{15}=1.073.741.824\) Moden, \(4.294.967.296\) Randprodukte. Die Rechtecke sparen exakt \(59.517.152\). Dazu \(8m\) Grundprodukte, insgesamt höchstens \(12.825.384.736\). Ein kleines Modell mit vier Koordinaten bestätigte 256 Fourier-Schalter exakt modulo 5. Der Beweis und die Zählung erzeugen den Großblock implizit; kein ausgeschriebener kompletter Brent-Test.

## 3. Moden statt Punkte kürzen

**Hergeleitet.** Sei \(\Gamma\) eine Auswahl der Charaktere in Gewicht \(d\) und \(E=\{e_j:1\le j\le s\}\) die Standardschritte. Multiplikation mit der linken Linearform verschiebt den Träger nach \(\Gamma+E\). Die auf den Torus beschränkte Ableitung verschiebt einen Exponenten \(\alpha_e\) um minus eins, mit Multiplikator \(c(a)=a\) für \(1\le a\le q-2\) und \(c(0)=q-1=-1\); dies folgt durch die eindeutige Fortsetzung mit Wert null an \(x_e=0\). Daher können die ersten \(p\) Schichten durch \(p|\Gamma+E|\) Punktprodukte berechnet werden. Für die zweiten \(n\) Schichten transponiere nur die auf \(\Gamma\) gewünschte Ausgabe: in der Koeffizientenpaarung ist \(\langle w,M_a g\rangle=\langle a w,g\rangle\), mit Träger \(-\Gamma\) für \(w\). Somit genügen \(n|E-\Gamma|=n|\Gamma-E|\) Produkte. Das ist eine trilineare Umformung, kein Anspruch, der volle direkte zweite Produktträger sei klein.

**Gerechnet.** Für \(\Gamma=\{\alpha:\#\{e:\alpha_e=0\}\le k,\ \sum\alpha_e=1\}\) gilt bei \(k\ge1\): Die verschobenen Mengen sind genau die Schalen mit maximal \(k+1\) Nullen in Gewicht 2 bzw. 0. Für \(k=0\) fehlt in der Minusmenge zusätzlich der Vektor mit allen Einträgen 3. Grund: Eine vorhandene Null kann rückwärts in einen nichtnull Wert umgewandelt werden; ohne Nullen kann nur der überall gleiche Sondervektor den Wechsel von nichtnull zu null in jeder Koordinate erzwingen. Für \(s=16,q=5\) ergibt sich:

| maximale Nullenzahl \(k\) | Breite | Rate mit beiden ganzen verschobenen Mengen |
|---:|---:|---:|
| 0 | 10.761.680 | 50,666665 (keine Randprodukte, aber große Grundschichten) |
| 5 | 870.102.528 | 12,461789 |
| 6 | 988.316.624 | 12,127505 |
| 7 | 1.044.612.864 | 11,997154 |
| 15 (voll) | 1.073.741.824 | 11,944570 |

## 4. Letzter Angriff: gezieltes Rekonstruieren statt voller Modenmenge

**Hergeleitet.** Für einen festen Eingabekanal \(k\) werden von \(\Gamma+E\) nur die Koeffizienten in \(D=\Gamma+E^{\rm col}_k\) gebraucht. Für einen festen Ausgabekanal nach Transposition ist es entsprechend \(\Gamma-E^{\rm row}_i\) (bis auf Vorzeichen). In \(\mathbb F_5\) sind alle vier Ableitungsmultiplikatoren nichtnull, sodass jede dieser gewünschten Frequenzen tatsächlich in mindestens einem unabhängigen Ausgabekoeffizienten des betreffenden Kanals vorkommt. Die erste Produktmenge spannt linear alle \(\Gamma+E\), denn monomiale Einzelschritte liefern alle einzelnen Frequenzen. Entsprechendes gilt im transponierten Schritt. Die Frage ist daher, wie viele Punktauswertungen genügen, diese Koeffizienten separat zurückzugewinnen, wenn die anderen Koeffizienten unbekannt sind.

**Hergeleitet.** Allgemeines Lemma für dieses Messmodell. Sei \(G\) die Torusgruppe mit \(N\) Punkten; \(D\) die gewünschten und \(B\) die übrigen Frequenzen eines Trägers, mit \(|D|=d_0,\ |B|=u\). Man kann feste projektive Repräsentanten verwenden, etwa erste Koordinate eins; damit sind die Gewichtscharaktere gewöhnliche Charaktere auf \(G\). Bei Auswertung auf \(W\subseteq G\), \(|W|=w\), muss der von \(D\) gelieferte Rang modulo dem Bild von \(B\) gleich \(d_0\) sein. Daher
\[
 w\ \ge\ d_0+\operatorname{rk}(\operatorname{ev}_{W,B}).
\]
Wähle \(u\) Punkte, auf denen die Charaktere in \(B\) eine invertierbare Auswertungsmatrix haben. Jedes Translat von \(W\) schneidet diese Punkte durchschnittlich in \(wu/N\) Punkten. Auf jeder solchen Schnittmenge sind die Zeilen unabhängig. Der Rang der Auswertung auf \(W\) ändert sich durch Translation nicht, weil diese nur nichtnull Spaltenskalierungen erzeugt. Also
\[
 w\ge \left\lceil \frac{N d_0}{N-u}\right\rceil. \tag{2}
\]
Dies gilt für beliebige Punktwahl und lineare Dekodierung, aber **pro getrennt rekonstruierter Multiplikation**. Es ist kein Ausschluss anderer Messungen oder einer gemeinsamen Berechnung der Grundschichten mit der Korrektur.

**Hergeleitet.** Kleiner Zusatztest: Ein von null verschiedener Torusvektor mit höchstens \(u\) Frequenzen hat physischen Träger mindestens \(N/u\). Denn seine Translationen spannen einen höchstens \(u\)-dimensionalen Raum, und die Träger einer Translationsbasis müssen alle \(N\) Punkte enthalten. Falls \((N-d_0)u<N\), kann auf jeder Punktmenge der mindestens nötigen Größe \(d_0\) kein nichtnull reiner \(B\)-Vektor verschwinden; gezielte Auswertung kostet dann zwingend den ganzen Trägerrang \(d_0+u\). Kleinste Probe \((q,s,k)=(3,4,1)\): 4 Spalten, 7 volle und 6 gewünschte Plus-Moden. Alle 256 Punktteilmengen wurden getestet, Minimum 7. Bei \((5,4,1)\) folgt mit \(N=64,d_0=58,u=2\) dasselbe Minimum 60 direkt aus diesem Zusatztest.

**Gerechnet.** Äußere Schalen sind für einen Kanal nur dann gewünscht, wenn mindestens eine ihrer Nullen in dessen Zeile oder Spalte liegt. Auf der inneren Grenzschale werden zusätzlich für Plus alle Einsen in der betreffenden Spalte und für Minus alle Dreien in der betreffenden Zeile ausgeschlossen. Der Anhang zählt diese Fälle unabhängig per Ziffern-DP. Mit derselben gekoppelten Randkorrektur wie in §3 ergibt (2):

| \(k\) | größte durch gezielte Punktrekonstruktion überhaupt mögliche Einsparung an Grundprodukten | kleinste nach (2) noch denkbare Gesamtrate **mit der bisherigen Reparatur** |
|---:|---:|---:|
| 5 | 9.075.936 | 12,451358 |
| 6 | 885.808 | 12,126608 |
| 7 | 51.416 | 11,997104 |

**Offen.** Insbesondere der Sechser braucht mehr als 126 Millionen eingesparte Produkte, um unter 12 zu fallen; die gezielte Punktrekonstruktion kann nicht einmal eine Million beitragen. Ich würde diese Schalen und Punktmessungen nicht weiter optimieren. Der nächste strukturelle Versuch muss die beiden Multiplikationsschichten direkt miteinander verrechnen oder andere Messungen nutzen, statt vor der linearen Nachverarbeitung weiterhin getrennte Koeffizienten zu rekonstruieren. Der positive Fourier-Kopplungsbefund aus §2 bleibt davon unberührt. Keine Repo-Änderung und keine Aussage über den minimalen Tensorrang, Crossover eines Katalog-Bestwerts oder operative Laufzeit.

## Anhang: Zählprüfer (Python 3)

```python
from math import comb

S,R,N=16,4,4**15
RECT=[sum(1<<(4*i+j) for i in rows for j in cols)
      for rows in __import__("itertools").combinations(range(4),2)
      for cols in __import__("itertools").combinations(range(4),2)]
def count(z,d):
    t=S-z
    return ((R-1)**t+(R-1 if d==0 else -1)*(-1)**t)//R

def shell(k,d):
    return sum(comb(S,z)*count(z,d) for z in range(min(k,S)+1))

def desired(k,sign):
    # For plus: the four coordinates of one input column; for minus:
    # the four coordinates of one output row. Their positions do not matter.
    state={(0,0,False,True):1}
    for i in range(S):
        nxt={}
        for (z,w,hit,all_bad),c in state.items():
            for a in range(R):
                key=(z+(a==0),(w+a)%R,hit or (i<4 and a==0),
                     all_bad and (i>=4 or a==(1 if sign==1 else 3)))
                nxt[key]=nxt.get(key,0)+c
        state=nxt
    return sum(c for (z,w,hit,all_bad),c in state.items()
               if w==(1+sign)%R and
               (z<k or (z==k and not all_bad) or (z==k+1 and hit)))

def main():
    dp=[0]*(1<<S)
    save=[0]*(S+1)
    for I in range(1<<S):
        dp[I]=max([0]+[1+dp[I^r] for r in RECT if I&r==r])
        z=I.bit_count()
        save[z]+=dp[I]*(count(z,1)//2)
    assert sum(save)==59517152
    def ceildiv(a,b): return (a+b-1)//b
    for k in (0,5,6,7,15):
        m=shell(k,1)
        plus=shell(k+1,2)
        minus=shell(k+1,0)-(k==0)
        repair=sum(z*comb(S,z)*count(z,1)-save[z] for z in range(k+1))
        products=4*(plus+minus)+repair
        d_plus,d_minus=desired(k,1),desired(k,-1)
        args=[(e,d) for e,d in ((plus,d_plus),(minus,d_minus))]
        F=[ceildiv(N*d,N-(e-d)) for e,d in args]
        floor=4*sum(F)+repair
        print(k,m,products,products/m,products-floor,floor/m)
    # Restriction and evaluation counts are combinatorial; no giant tensor is formed.
if __name__=="__main__":
    main()

```
