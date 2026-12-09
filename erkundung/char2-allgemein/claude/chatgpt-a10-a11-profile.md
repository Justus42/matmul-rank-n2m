Außerhalb der Stufen, ungeprüft, kein Status.

# A₁₀ und A₁₁ in Charakteristik 2: Eigenwertbudget und Produktrang

**gerechnet (Programm)** — Profilzahlen für $u_\Omega=8$, konditional auf den gemeinsamen A-Rahmen und das Spektralbudget der Forschungsanalyse:

| m | Vor Filter E | Nach Filter E | Nach Filter P (rein numerisch) | Fehlender Satz |
|---|---:|---:|---:|---|
| 10 | 797 | 341 | 341 | Für E/P2 keiner zusätzlich zum übernommenen Eingang; für weitere P-Ausschlüsse fehlt eine Kopplung der konkreten Blockdaten und Auswertungsränge. |
| 11 | 135 | 70 | 70 | Ebenso; zusätzlich ist die vollständige Sättigung ein Eingang, kein selbständiger Ausschluss. |

**übernommen (Quelle)** — Gelesener Commit von `main`: [`c2294a6745d6837e1c6fddf2a76f38970c57cf64`](https://github.com/Justus42/matmul-rank-n2m/commit/c2294a6745d6837e1c6fddf2a76f38970c57cf64). Lesebasis am selben Commit: `erkundung/char2-allgemein/claude/auftrag-chatgpt-a10-a11-profile.md` (Auftrag), `CLAUDE.md`, `erkundung/char2-allgemein/claude/chatgpt-a9-profile.md` (A9, ganz), `erkundung/char2-allgemein/claude/pruefung-chatgpt-a9-profile.py` (Kontrollprogramm), `erkundung/chatgpt-forschungsanalyse-m9-11.md` (FA, nur §§3,4,6,7.1 mathematisch benutzt). Keine gesperrte Datei geöffnet. Automatisch eingeblendeter früherer Gesprächskontext wurde nicht als zusätzlicher mathematischer Eingang benutzt. Keine Repository-Änderung; die spezielle Lieferform des Auftrags hat Vorrang vor den allgemeinen Commit-/PR-Anweisungen in `CLAUDE.md`.

## 1. Teilfrage 1: Übertragbarkeit

### 1.1 Gemeinsamer Eingang und sämtliche relevanten Dimensionswechsel

**übernommen (Quelle)** — FA §3.1–3.3 und §7.1 liefern für den gemeinsamen SC/FE-Rahmen der A-Familie:

$$u_\Omega=m-1-\dim D,\qquad \sum_\beta\delta_\beta=2m-u_\Omega,\qquad m_\beta\ge 3\delta_\beta.$$

Für A₁₀ in Charakteristik 2 und für A₁₁ ist dies nur in Prosa hergeleitet, insbesondere unter dem gemeinsamen Richtungsabschluss und den AF-Eingängen. Ich übernehme es ausdrücklich als Eingang und prüfe die Herleitung der FA nicht erneut. Auch die in FA §§3.3–4.2 verwendeten Lifts, die Begleitmatrixbasis, die Annihilatorbeschreibung und die eingeschränkte Brent-Identität werden als Teil dieses Eingangs benutzt.

**hergeleitet (Prosa)** — Notation: $U'$ ist der Ω-Paarraum, $W$ der m-dimensionale rechte Raum, $\pi_0:V\to W$ surjektiv, $V_\infty=\ker\pi_0$, $B=(\pi_0,\pi_0T,\pi_0N)$, $D=\ker B$. In **Charakteristik 2** ist $M(x)=x^2I+xT+N$, $E_\beta=\ker M(\beta)$, $m_\beta=\dim E_\beta$, $H_\beta=(\operatorname{im}\pi_0M(\beta))^\perp$, $\delta_\beta=\dim H_\beta$. Setze $\varepsilon_\beta=m_\beta-3\delta_\beta$. Die Begleitmatrixbasis hat $|Y|=2\dim V=4m-2$ Elemente. Daraus und aus FA §3 folgt folgende Ersetzungstabelle (nur $u_\Omega=8$ für m=10,11):

| Größe | A9 | A10 | A11 |
|---|---:|---:|---:|
| $\dim V$ | 17 | 19 | 21 |
| $\dim W$ | 9 | 10 | 11 |
| $\dim V_\infty=m-1$ | 8 | 9 | 10 |
| $u_\Omega=\dim U'$ | 7 | 8 | 8 |
| $\dim D=m-1-u_\Omega$ | 1 | 1 | 2 |
| $|Y|$ | 34 | 38 | 42 |
| $\sum\delta_\beta$ | 11 | 12 | 14 |
| $\sum\varepsilon_\beta$ | 1 | 2 | 0 |

Der A9-Spezialraum $W=F^3\otimes F^3$ wird nicht übertragen. Für P ist nur die linke Dimension drei und die rechte Dimension m nötig. Die Zahl der Ω-Stellen (im hypothetischen Rang-$5m-1$-Rahmen $5m-1-|Y|=m+1$, also 10/11/12) ist nicht der Rang ihrer Paare und auch nicht ohne weiteres eine Zahl verschiedener projektiver Geraden. Beide Filter verwenden nur $\dim U'$, nicht die Anzahl verschiedener Ω-Geraden. Die kubische Unisolvenz der zehn A9-Rahmen wird erst in A9 §4 relevant, nicht in §§1–2. Sie muss hier weder ersetzt noch unterstellt werden. FA §6 weist auf besondere Basispunkte und Präsentationen hin; daraus wird kein zusätzlicher geometrischer Eingang gewonnen.

### 1.2 Filter E: Ersatz für jede A9-spezifische Stelle in §1

**hergeleitet (Prosa)** — A9 §1, erster Absatz: In **Charakteristik 2** lauten die Lifts $Bv_L=(0,q_L,p_L)$, $B\hat z_L=(q_L,p_L,0)$ (FA §3.3 mit minus = plus). Setze $K_\beta=\langle\beta v_L+\hat z_L\rangle+D$. Die Abbildung $(q,p)\mapsto(q,\beta q+p,\beta p)$ ist injektiv; somit $\dim(K_\beta/D)=u_\Omega=8$, $\dim K_\beta=m-1$ (9 bzw. 10 statt 8). Weder die Zahl der Lifts noch eine Unisolvenz wird verwendet. In **Charakteristik 2** gilt

$$\pi_0M(\beta)(\beta v_L+\hat z_L)=\beta^2 q_L+\beta(\beta q_L+p_L)+\beta p_L=0.$$

Für D verschwinden alle drei B-Komponenten. Also $M(\beta)K_\beta\subset V_\infty$. Der A9-Verweis auf (F7)–(F8) für eindimensionales D wird hier durch FA §3.3 ersetzt.

**hergeleitet (Prosa)** — A9 §1, zweiter Absatz: $\dim\operatorname{im} M(\beta)=2m-1-m_\beta$, $\dim\pi_0\operatorname{im} M(\beta)=m-\delta_\beta$. Folglich

$$\dim(\operatorname{im}M(\beta)\cap V_\infty)=m-1-m_\beta+\delta_\beta.$$

Die Einschränkung von M auf $K_\beta$ hat ihr Bild darin, deshalb $\dim(K_\beta\cap E_\beta)\ge m_\beta-\delta_\beta$. Die Quotientenabbildung nach $K_\beta/D$ hat auf diesem Schnitt Kern $D\cap E_\beta$. Für $e_\beta=\dim(D\cap E_\beta)$ ergibt sich (E1 neu)

$$m_\beta-\delta_\beta\le8+e_\beta,\qquad 0\le e_\beta\le m-9.$$

**hergeleitet (Prosa)** — A9 §1, Begleitmatrixabsatz: In **Charakteristik 2** ist $C(v,w)=(w,Nv+Tw)$. Die Lifts $(v,\beta v)$ für $v\in D\cap E_\beta$ liegen in $D\oplus D$. Weil Eigenräume zu verschiedenen Eigenwerten direkt summieren, folgt $\sum e_\beta\le2(m-9)$ (statt 2 in A9, also 2 bzw. 4). Damit trägt Filter E genau in der übertragenen Form

$$b_\beta:=\max(0,2\delta_\beta+\varepsilon_\beta-8),\qquad b_\beta\le m-9,\qquad \sum b_\beta\le2(m-9).\tag{E2 neu}$$

**hergeleitet (Prosa)** — A9 §1, Schlussabsatz (Grenzen und Defektwurzeln): Die A9-Schranken für gesättigte Vierer-Koränge und den einzigen Schlupfträger sind nicht unverändert gültig. Für A₁₀ ist die lokale Schranke $2\delta+\varepsilon\le9$: gesättigt $\delta\le4$, bei $\varepsilon=1$ ebenfalls $\delta\le4$, bei $\varepsilon=2$ nur $\delta\le3$. Unter diesen Schranken verbrauchen allein Klassen mit $(\delta,\varepsilon)=(4,1)$ je eine Einheit b; da Gesamtschlupf 2, ist die globale Schranke automatisch erfüllt. Anders als in A9 erzwingt $(4,12)$ kein Defekt-Eigenvektor. Die Zweiwurzel-Rechnung aus A9 gilt weiterhin für zwei verschiedene Eigenwerte, die auf dem gesamten eindimensionalen D Nullstellen von M sind, nicht pauschal für zwei gesättigte Vierer-Koränge.

Für A₁₁ gilt $\varepsilon=0$ überall und $2\delta\le10$, also $\delta\le5$. Allein $\delta=5$ kostet zwei Einheiten b. Drei solche Klassen würden $\sum\delta\ge15>14$ verlangen, weshalb auch hier die globale Schranke nach der lokalen redundant ist. Die eindimensionale Wurzelformulierung ersetzt FA §4.1: Zwei verschiedene Eigenwerte mit $M(\beta)D=M(\gamma)D=0$ erzwingen $T|_D=(\beta+\gamma)I_D$ und $N|_D=\beta\gamma I_D$ (Subtraktion der Gleichungen in **Charakteristik 2**, dann Rückeinsetzen). Das gilt nun für einen zweidimensionalen Raum. Diese Typbedingung ist keine zusätzliche Zahlenstreichung; sie wird nicht weiter untersucht.

### 1.3 Filter P: Ersatz für jede A9-spezifische Stelle in §2

**übernommen (Quelle)** — FA §4.2 überträgt die eingeschränkte Brent-Identität auf die A-Familie. Für $\chi\in H_\beta$ sei $\ell_s(\chi)=\chi(\beta q_s+p_s)$ für $s\in Y_\beta$. Wie in A9 §2 (P1) annihiliert in **Charakteristik 2** das Funktional $(\beta\chi,\chi)$ die Ω-Paare und die anderen Y-Eigenwertklassen (FA §3.3). Die entsprechende Einschränkung der Brent-Identität lautet

$$u\otimes\chi=\sum_{s\in Y_\beta}P_s(u)\ell_s(\chi)\Gamma_s,\quad u\in F^3,\ \chi\in H_\beta.\tag{P1}$$

Hier ist $H_\beta\subset W^*$ mit $\dim W=m$, nicht notwendig neun. Die Linksdimension drei ändert sich nicht; ebenso wenig die 3 in $3\delta_\beta$.

**hergeleitet (Prosa)** — A9 §2, Rangargument: P1 faktorisiert die Inklusion $F^3\otimes H_\beta$ durch die $m_\beta$ Zeilen $P_s\otimes\ell_s$, deren Rang daher genau $3\delta_\beta$ ist. Für eine Teilmenge I mit Rängen $r_P(I),r_\ell(I)$ folgt durch Abspalten der übrigen Zeilen

$$|I|\le r_P(I)r_\ell(I)+\varepsilon_\beta.\tag{P2}$$

Die Rangrechnung selbst ist charakteristikfrei. Die Punkt- und Geradenschranken $\delta+\varepsilon$ bzw. $2\delta+\varepsilon$ bleiben gültig; ebenso die Nichtkollinearität der drei Punkte einer gesättigten Dreierklasse. Die Basis-Aussage bei $\varepsilon=0$ gilt für jede Koranggröße. In A11 sind alle Klassen solche Basen. Der A9-Sonderfall $\delta=0$ hatte nur $m_\beta=1$; in A10 sind $m_\beta=1,2$ möglich und P2 ist für beide trivial, in A11 kann keine tatsächliche Nullkorangklasse auftreten.

**offen** — A9 §2 benutzt zusätzlich die konkrete lokale Formel $\beta q_s+p_s=P\otimes T_Ph_s$ für den A9-Block $X_P=P^2\otimes G_P$ und daraus $r_\ell(I)\le\dim G_P$ an einem gemeinsamen Punkt. Das Pluszeichen bzw. die Auslöschung $\beta+\beta=0$ ist charakteristikspezifisch. Der konkrete A9-Block und seine Einbettung in $F^3\otimes F^3$ dürfen bei m=10,11 nicht ohne eigene gemeinsame Blockaussage eingesetzt werden. Die zugelassene FA formuliert in §4.2 den allgemeinen P2-Rangfilter, nicht diese konkrete lokale Identifikation für jede Präsentation. Ein Ersatz für die stärkere Blockversion müsste eine entsprechende Faktorisierung der Auswertungen am gemeinsamen Punkt im m-dimensionalen rechten Raum liefern. Diese stärkere Version wird hier nicht angewendet; P2 selbst benötigt sie nicht. Insbesondere wird keine zusätzliche Schranke aus der Zahl von Zweierblöcken angenommen.

**hergeleitet (Prosa)** — A9 §2, abstrakte Rangkontrolle (34 Plätze/17 Punkte/größte Klasse zwölf): Für A10 sind die Ersatzwerte 38 Plätze, 19 Punkte, Klassenlänge höchstens 13; für A11 42 Plätze, 21 Punkte, Klassenlänge höchstens 15. Die folgenden abstrakten Produktsysteme zeigen, dass P2 für sich mit jedem E-überlebenden Zahlenprofil verträglich ist. Lege die Klassen hintereinander in $2(2m-1)$ Plätze, und identifiziere die Plätze i und i+$2m-1$ mit demselben Punkt. Da keine Klasse länger als $2m-1$ ist, hat sie nur verschiedene Punkte. Über einem unendlichen Körper der Charakteristik 2 wähle die $2m-1$ Punktformen etwa als $(1,t,t^2)$ mit verschiedenen t; je drei sind wegen der Vandermonde-Determinante unabhängig. Für jede Klasse mit Korang $\delta>0$ teile ihre $3\delta$ Pflichtstellen in $\delta$ Dreiergruppen und weise ihnen gruppenweise dieselbe Standardbasisform von $H_\beta^*$ zu. Die Produkte haben Rang $3\delta$; die Schlupfstellen können mit Nullformen aufgefüllt werden. Für $\delta=0$ sind alle Formen null. Damit erfüllt jedes dieser abstrakten Systeme sämtliche P2-Teilmenge-Ungleichungen; auch sind pro Punkt insgesamt nur zwei Stellen und je Klasse nur eine Stelle verwendet.

**offen** — Genau wie die abstrakte A9-Kontrolle ist dies kein gemeinsames SC/FE-Modell. Die $H_\beta$ und die lokalen Auswertungsformen werden dabei nur als abstrakte Klassenräume behandelt, nicht gemeinsam aus einem $W$, $T,N$, D und den Ω-Gleichungen realisiert. Eine zusätzliche, profilreine Streichung aus P2 mit konkreten geometrischen Rängen würde daher einen Satz über diese gemeinsamen Daten verlangen. Auch feldgrößenabhängige Einschränkungen werden nicht erfasst. Der Filter P in der Tabelle bedeutet folglich: kein weiterer Ausschluss durch die isolierte P2-Ungleichung auf Zahlenprofilen, nicht: tatsächliche Realisierbarkeit oder eine Prüfung aller Blockbedingungen. Beide allgemeinen Filter tragen konditional; die Abbruchregel verbietet keinen der beiden.

## 2. Teilfrage 2: Vollständige Aufzählung (E, dann P)

**hergeleitet (Prosa)** — A10: Gesamtkorang 12, Schlupf 2. Genau zwei disjunkte Möglichkeiten: (i) eine Klasse $(a,3a+2)$, $0\le a\le12$; (ii) zwei Klassen $(a,3a+1),(b,3b+1)$, $0\le a\le b$, $a+b\le12$. Die verbleibenden Klassen sind gesättigt, also $(d,3d)$ mit $d\ge1$, und entsprechen einer gewöhnlichen Partition von $12-a$ bzw. $12-a-b$. Für a=b werden zwei verschiedene Eigenwerte mit gleichem Zahlentyp gezählt, nicht eine einzige Klasse. Die Sortierung a≤b entfernt nur Permutationsdoppelzählungen. Eine gesättigte Nullkorangklasse ist ausgeschlossen, da $m_\beta>0$ für tatsächliche Eigenwerte. Das ist eine Bijektion zu allen verlangten Zahlenprofilen. Filter E lässt in (i) $a\le3$, in (ii) $b\le4$ und in beiden Fällen gesättigte Teile $d\le4$ zu. Die Summenbedingung ist nach §1.2 redundant.

**hergeleitet (Prosa)** — A11: Gesamtkorang 14, kein Schlupf. Die Profile sind genau die gewöhnlichen Partitionen von 14, jedes Teil d steht für $(d,3d)$. E lässt genau Teile $d\le5$ zu. Für beide m gilt die in §1.3 gegebene abstrakte P2-Kontrolle.

**gerechnet (Programm)** — Das Programm im Anhang implementiert diese Partitionserzeugung und kontrolliert sie durch eine zweite, direkte Multimengenaufzählung aller Paare $(\delta,\varepsilon)$ mit positiver Stellenzahl. Beide Mengen stimmen exakt überein; keine Doppelzählung. E wird mit beiden Schranken angewendet, und die vereinfachten lokalen Charakterisierungen werden für jedes Profil per Assertion kontrolliert. Für jedes E-überlebende Profil wird zusätzlich die kombinatorische Platzzuordnung der abstrakten P-Konstruktion geprüft; die Rangfolgerung ist die Prosa aus §1.3, keine konkrete Feld- oder Blockrechnung. Resultat: A10 streicht 456 von 797, A11 streicht 65 von 135. Die vollständige Rohausgabe (einschließlich der ausgeschlossenen Profile) folgt unverändert.

## 3. Abbruch

**offen** — Kein weiteres Profil wird angegriffen. Insbesondere werden weder die A9-Kubik-/Partnerargumente noch die Basispunktsektoren aus FA §6 noch konkrete gesättigte Klassen aus FA §7.1 untersucht. Die Zahlen 341 und 70 sind die überlebenden Zahlentypen unter genau den übertragenen allgemeinen Filtern und dem nur in Prosa vorliegenden Spektralbudget. Keine Statusänderung, kein Lean, keine Feldsuche. Für eine unabhängige Gegenlesung bleiben insbesondere die übernommenen FA-Eingänge in beiden Charakteristik-2-Zweigen und die genaue Grenze zwischen isoliertem P2 und blockgekoppeltem P zu prüfen.

## Anhang A: vollständiger Programmcode (Python 3)


```python
from collections import Counter, defaultdict

def parts(n, hi=None):
    if n == 0:
        yield ()
        return
    if hi is None:
        hi = n
    for d in range(min(n, hi), 0, -1):
        for p in parts(n-d, d):
            yield (d,) + p

def fmt(p):
    return ' '.join(str(d) + (f'^{c}' if c > 1 else '')
                    for d,c in sorted(Counter(p).items(), reverse=True)) or '-'

def profiles(m):
    S, L = 2*m-8, 24-2*m-2
    if L == 0:
        keys = [()]
    elif L == 2:
        keys = [((a,2),) for a in range(S+1)]
        keys += [((a,1),(b,1)) for a in range(S+1)
                 for b in range(a,S-a+1)]
    else:
        raise ValueError(L)
    for key in keys:
        for p in parts(S-sum(d for d,e in key)):
            yield key,p

def classify(m, key, p):
    D = m-9
    prof = tuple(sorted(key + tuple((d,0) for d in p)))
    assert all(3*d+e > 0 for d,e in prof)
    assert sum(d for d,e in prof) == 2*m-8
    assert sum(3*d+e for d,e in prof) == 2*(2*m-1)
    b = [max(0,2*d+e-8) for d,e in prof]
    ok = max(b) <= D and sum(b) <= 2*D
    if m == 10:
        assert ok == all(2*d+e <= 9 for d,e in prof)
    else:
        assert ok == all(d <= 5 for d,e in prof)
    return prof,ok

def abstract_P_certificate(m, prof):
    # Point labels for two rows; each class occupies consecutive slots.
    # Every three compulsory slots share one independent ell label.
    # Slack slots can have ell=0. Rank follows from the prose argument.
    half = 2*m-1
    start = 0
    point_counts = Counter()
    for d,e in prof:
        size = 3*d+e
        points = [(start+j) % half for j in range(size)]
        if len(set(points)) != size:
            return False
        for k in range(d):
            if len(set(points[3*k:3*k+3])) != 3:
                return False
        point_counts.update(points)
        start += size
    return start == 2*half and set(point_counts.values()) == {2}

# Independent enumeration as nondecreasing multisets of (delta, epsilon).
def direct(S,L):
    types = sorted((d,e) for d in range(S+1) for e in range(L+1)
                   if 3*d+e > 0)
    def walk(s,l,i):
        if s == l == 0:
            yield ()
            return
        for j in range(i,len(types)):
            d,e = types[j]
            if d <= s and e <= l:
                for tail in walk(s-d,l-e,j):
                    yield ((d,e),) + tail
    yield from walk(S,L,0)

for m in (10,11):
    groups = defaultdict(list)
    counts = Counter()
    seen = set()
    p_remaining = 0
    for key,p in profiles(m):
        prof,ok = classify(m,key,p)
        assert prof not in seen
        seen.add(prof)
        groups[key,ok].append(p)
        counts[ok] += 1
        if ok:
            assert abstract_P_certificate(m,prof)
            p_remaining += 1
    S,L=2*m-8,22-2*m
    independent=list(direct(S,L))
    assert len(independent)==len(set(independent))
    assert set(independent)==seen
    print(f'm={m}: total={len(seen)}, E_pass={counts[True]}, E_fail={counts[False]}, P_numeric_remaining={p_remaining}')
    print('Independent enumeration agrees.')
    for (key,ok),ps in groups.items():
        k=' '.join(f'({d},{e})' for d,e in key) or '-'
        print(f'slack={k}; E={"pass" if ok else "fail"}; n={len(ps)}: '+ '; '.join(map(fmt,ps)))
    print()
```

## Anhang B: unveränderte Rohausgabe

**gerechnet (Programm)** — Leseschlüssel: `slack=(a,e)` bezeichnet die Klasse `(delta,m_beta)=(a,3*a+e)`. Mehrere solche Paare stehen für mehrere Klassen. Jede durch Semikolon getrennte Partition nach dem Doppelpunkt ist ein Profil mit diesem Schlupfschlüssel; `4^2` bezeichnet zwei gesättigte Klassen `(4,12)`. `-` bezeichnet die leere Partition bzw. den leeren Schlupfschlüssel. `E=pass` listet sämtliche überlebenden Profile, `E=fail` sämtliche ausgeschlossenen. Die Ausgabe enthält keine Realisierbarkeitsaussage.

```text
m=10: total=797, E_pass=341, E_fail=456, P_numeric_remaining=341
Independent enumeration agrees.
slack=(0,2); E=fail; n=43: 12; 11 1; 10 2; 10 1^2; 9 3; 9 2 1; 9 1^3; 8 4; 8 3 1; 8 2^2; 8 2 1^2; 8 1^4; 7 5; 7 4 1; 7 3 2; 7 3 1^2; 7 2^2 1; 7 2 1^3; 7 1^5; 6^2; 6 5 1; 6 4 2; 6 4 1^2; 6 3^2; 6 3 2 1; 6 3 1^3; 6 2^3; 6 2^2 1^2; 6 2 1^4; 6 1^6; 5^2 2; 5^2 1^2; 5 4 3; 5 4 2 1; 5 4 1^3; 5 3^2 1; 5 3 2^2; 5 3 2 1^2; 5 3 1^4; 5 2^3 1; 5 2^2 1^3; 5 2 1^5; 5 1^7
slack=(0,2); E=pass; n=34: 4^3; 4^2 3 1; 4^2 2^2; 4^2 2 1^2; 4^2 1^4; 4 3^2 2; 4 3^2 1^2; 4 3 2^2 1; 4 3 2 1^3; 4 3 1^5; 4 2^4; 4 2^3 1^2; 4 2^2 1^4; 4 2 1^6; 4 1^8; 3^4; 3^3 2 1; 3^3 1^3; 3^2 2^3; 3^2 2^2 1^2; 3^2 2 1^4; 3^2 1^6; 3 2^4 1; 3 2^3 1^3; 3 2^2 1^5; 3 2 1^7; 3 1^9; 2^6; 2^5 1^2; 2^4 1^4; 2^3 1^6; 2^2 1^8; 2 1^10; 1^12
slack=(1,2); E=fail; n=29: 11; 10 1; 9 2; 9 1^2; 8 3; 8 2 1; 8 1^3; 7 4; 7 3 1; 7 2^2; 7 2 1^2; 7 1^4; 6 5; 6 4 1; 6 3 2; 6 3 1^2; 6 2^2 1; 6 2 1^3; 6 1^5; 5^2 1; 5 4 2; 5 4 1^2; 5 3^2; 5 3 2 1; 5 3 1^3; 5 2^3; 5 2^2 1^2; 5 2 1^4; 5 1^6
slack=(1,2); E=pass; n=27: 4^2 3; 4^2 2 1; 4^2 1^3; 4 3^2 1; 4 3 2^2; 4 3 2 1^2; 4 3 1^4; 4 2^3 1; 4 2^2 1^3; 4 2 1^5; 4 1^7; 3^3 2; 3^3 1^2; 3^2 2^2 1; 3^2 2 1^3; 3^2 1^5; 3 2^4; 3 2^3 1^2; 3 2^2 1^4; 3 2 1^6; 3 1^8; 2^5 1; 2^4 1^3; 2^3 1^5; 2^2 1^7; 2 1^9; 1^11
slack=(2,2); E=fail; n=19: 10; 9 1; 8 2; 8 1^2; 7 3; 7 2 1; 7 1^3; 6 4; 6 3 1; 6 2^2; 6 2 1^2; 6 1^4; 5^2; 5 4 1; 5 3 2; 5 3 1^2; 5 2^2 1; 5 2 1^3; 5 1^5
slack=(2,2); E=pass; n=23: 4^2 2; 4^2 1^2; 4 3^2; 4 3 2 1; 4 3 1^3; 4 2^3; 4 2^2 1^2; 4 2 1^4; 4 1^6; 3^3 1; 3^2 2^2; 3^2 2 1^2; 3^2 1^4; 3 2^3 1; 3 2^2 1^3; 3 2 1^5; 3 1^7; 2^5; 2^4 1^2; 2^3 1^4; 2^2 1^6; 2 1^8; 1^10
slack=(3,2); E=fail; n=12: 9; 8 1; 7 2; 7 1^2; 6 3; 6 2 1; 6 1^3; 5 4; 5 3 1; 5 2^2; 5 2 1^2; 5 1^4
slack=(3,2); E=pass; n=18: 4^2 1; 4 3 2; 4 3 1^2; 4 2^2 1; 4 2 1^3; 4 1^5; 3^3; 3^2 2 1; 3^2 1^3; 3 2^3; 3 2^2 1^2; 3 2 1^4; 3 1^6; 2^4 1; 2^3 1^3; 2^2 1^5; 2 1^7; 1^9
slack=(4,2); E=fail; n=22: 8; 7 1; 6 2; 6 1^2; 5 3; 5 2 1; 5 1^3; 4^2; 4 3 1; 4 2^2; 4 2 1^2; 4 1^4; 3^2 2; 3^2 1^2; 3 2^2 1; 3 2 1^3; 3 1^5; 2^4; 2^3 1^2; 2^2 1^4; 2 1^6; 1^8
slack=(5,2); E=fail; n=15: 7; 6 1; 5 2; 5 1^2; 4 3; 4 2 1; 4 1^3; 3^2 1; 3 2^2; 3 2 1^2; 3 1^4; 2^3 1; 2^2 1^3; 2 1^5; 1^7
slack=(6,2); E=fail; n=11: 6; 5 1; 4 2; 4 1^2; 3^2; 3 2 1; 3 1^3; 2^3; 2^2 1^2; 2 1^4; 1^6
slack=(7,2); E=fail; n=7: 5; 4 1; 3 2; 3 1^2; 2^2 1; 2 1^3; 1^5
slack=(8,2); E=fail; n=5: 4; 3 1; 2^2; 2 1^2; 1^4
slack=(9,2); E=fail; n=3: 3; 2 1; 1^3
slack=(10,2); E=fail; n=2: 2; 1^2
slack=(11,2); E=fail; n=1: 1
slack=(12,2); E=fail; n=1: -
slack=(0,1) (0,1); E=fail; n=43: 12; 11 1; 10 2; 10 1^2; 9 3; 9 2 1; 9 1^3; 8 4; 8 3 1; 8 2^2; 8 2 1^2; 8 1^4; 7 5; 7 4 1; 7 3 2; 7 3 1^2; 7 2^2 1; 7 2 1^3; 7 1^5; 6^2; 6 5 1; 6 4 2; 6 4 1^2; 6 3^2; 6 3 2 1; 6 3 1^3; 6 2^3; 6 2^2 1^2; 6 2 1^4; 6 1^6; 5^2 2; 5^2 1^2; 5 4 3; 5 4 2 1; 5 4 1^3; 5 3^2 1; 5 3 2^2; 5 3 2 1^2; 5 3 1^4; 5 2^3 1; 5 2^2 1^3; 5 2 1^5; 5 1^7
slack=(0,1) (0,1); E=pass; n=34: 4^3; 4^2 3 1; 4^2 2^2; 4^2 2 1^2; 4^2 1^4; 4 3^2 2; 4 3^2 1^2; 4 3 2^2 1; 4 3 2 1^3; 4 3 1^5; 4 2^4; 4 2^3 1^2; 4 2^2 1^4; 4 2 1^6; 4 1^8; 3^4; 3^3 2 1; 3^3 1^3; 3^2 2^3; 3^2 2^2 1^2; 3^2 2 1^4; 3^2 1^6; 3 2^4 1; 3 2^3 1^3; 3 2^2 1^5; 3 2 1^7; 3 1^9; 2^6; 2^5 1^2; 2^4 1^4; 2^3 1^6; 2^2 1^8; 2 1^10; 1^12
slack=(0,1) (1,1); E=fail; n=29: 11; 10 1; 9 2; 9 1^2; 8 3; 8 2 1; 8 1^3; 7 4; 7 3 1; 7 2^2; 7 2 1^2; 7 1^4; 6 5; 6 4 1; 6 3 2; 6 3 1^2; 6 2^2 1; 6 2 1^3; 6 1^5; 5^2 1; 5 4 2; 5 4 1^2; 5 3^2; 5 3 2 1; 5 3 1^3; 5 2^3; 5 2^2 1^2; 5 2 1^4; 5 1^6
slack=(0,1) (1,1); E=pass; n=27: 4^2 3; 4^2 2 1; 4^2 1^3; 4 3^2 1; 4 3 2^2; 4 3 2 1^2; 4 3 1^4; 4 2^3 1; 4 2^2 1^3; 4 2 1^5; 4 1^7; 3^3 2; 3^3 1^2; 3^2 2^2 1; 3^2 2 1^3; 3^2 1^5; 3 2^4; 3 2^3 1^2; 3 2^2 1^4; 3 2 1^6; 3 1^8; 2^5 1; 2^4 1^3; 2^3 1^5; 2^2 1^7; 2 1^9; 1^11
slack=(0,1) (2,1); E=fail; n=19: 10; 9 1; 8 2; 8 1^2; 7 3; 7 2 1; 7 1^3; 6 4; 6 3 1; 6 2^2; 6 2 1^2; 6 1^4; 5^2; 5 4 1; 5 3 2; 5 3 1^2; 5 2^2 1; 5 2 1^3; 5 1^5
slack=(0,1) (2,1); E=pass; n=23: 4^2 2; 4^2 1^2; 4 3^2; 4 3 2 1; 4 3 1^3; 4 2^3; 4 2^2 1^2; 4 2 1^4; 4 1^6; 3^3 1; 3^2 2^2; 3^2 2 1^2; 3^2 1^4; 3 2^3 1; 3 2^2 1^3; 3 2 1^5; 3 1^7; 2^5; 2^4 1^2; 2^3 1^4; 2^2 1^6; 2 1^8; 1^10
slack=(0,1) (3,1); E=fail; n=12: 9; 8 1; 7 2; 7 1^2; 6 3; 6 2 1; 6 1^3; 5 4; 5 3 1; 5 2^2; 5 2 1^2; 5 1^4
slack=(0,1) (3,1); E=pass; n=18: 4^2 1; 4 3 2; 4 3 1^2; 4 2^2 1; 4 2 1^3; 4 1^5; 3^3; 3^2 2 1; 3^2 1^3; 3 2^3; 3 2^2 1^2; 3 2 1^4; 3 1^6; 2^4 1; 2^3 1^3; 2^2 1^5; 2 1^7; 1^9
slack=(0,1) (4,1); E=fail; n=7: 8; 7 1; 6 2; 6 1^2; 5 3; 5 2 1; 5 1^3
slack=(0,1) (4,1); E=pass; n=15: 4^2; 4 3 1; 4 2^2; 4 2 1^2; 4 1^4; 3^2 2; 3^2 1^2; 3 2^2 1; 3 2 1^3; 3 1^5; 2^4; 2^3 1^2; 2^2 1^4; 2 1^6; 1^8
slack=(0,1) (5,1); E=fail; n=15: 7; 6 1; 5 2; 5 1^2; 4 3; 4 2 1; 4 1^3; 3^2 1; 3 2^2; 3 2 1^2; 3 1^4; 2^3 1; 2^2 1^3; 2 1^5; 1^7
slack=(0,1) (6,1); E=fail; n=11: 6; 5 1; 4 2; 4 1^2; 3^2; 3 2 1; 3 1^3; 2^3; 2^2 1^2; 2 1^4; 1^6
slack=(0,1) (7,1); E=fail; n=7: 5; 4 1; 3 2; 3 1^2; 2^2 1; 2 1^3; 1^5
slack=(0,1) (8,1); E=fail; n=5: 4; 3 1; 2^2; 2 1^2; 1^4
slack=(0,1) (9,1); E=fail; n=3: 3; 2 1; 1^3
slack=(0,1) (10,1); E=fail; n=2: 2; 1^2
slack=(0,1) (11,1); E=fail; n=1: 1
slack=(0,1) (12,1); E=fail; n=1: -
slack=(1,1) (1,1); E=fail; n=19: 10; 9 1; 8 2; 8 1^2; 7 3; 7 2 1; 7 1^3; 6 4; 6 3 1; 6 2^2; 6 2 1^2; 6 1^4; 5^2; 5 4 1; 5 3 2; 5 3 1^2; 5 2^2 1; 5 2 1^3; 5 1^5
slack=(1,1) (1,1); E=pass; n=23: 4^2 2; 4^2 1^2; 4 3^2; 4 3 2 1; 4 3 1^3; 4 2^3; 4 2^2 1^2; 4 2 1^4; 4 1^6; 3^3 1; 3^2 2^2; 3^2 2 1^2; 3^2 1^4; 3 2^3 1; 3 2^2 1^3; 3 2 1^5; 3 1^7; 2^5; 2^4 1^2; 2^3 1^4; 2^2 1^6; 2 1^8; 1^10
slack=(1,1) (2,1); E=fail; n=12: 9; 8 1; 7 2; 7 1^2; 6 3; 6 2 1; 6 1^3; 5 4; 5 3 1; 5 2^2; 5 2 1^2; 5 1^4
slack=(1,1) (2,1); E=pass; n=18: 4^2 1; 4 3 2; 4 3 1^2; 4 2^2 1; 4 2 1^3; 4 1^5; 3^3; 3^2 2 1; 3^2 1^3; 3 2^3; 3 2^2 1^2; 3 2 1^4; 3 1^6; 2^4 1; 2^3 1^3; 2^2 1^5; 2 1^7; 1^9
slack=(1,1) (3,1); E=fail; n=7: 8; 7 1; 6 2; 6 1^2; 5 3; 5 2 1; 5 1^3
slack=(1,1) (3,1); E=pass; n=15: 4^2; 4 3 1; 4 2^2; 4 2 1^2; 4 1^4; 3^2 2; 3^2 1^2; 3 2^2 1; 3 2 1^3; 3 1^5; 2^4; 2^3 1^2; 2^2 1^4; 2 1^6; 1^8
slack=(1,1) (4,1); E=fail; n=4: 7; 6 1; 5 2; 5 1^2
slack=(1,1) (4,1); E=pass; n=11: 4 3; 4 2 1; 4 1^3; 3^2 1; 3 2^2; 3 2 1^2; 3 1^4; 2^3 1; 2^2 1^3; 2 1^5; 1^7
slack=(1,1) (5,1); E=fail; n=11: 6; 5 1; 4 2; 4 1^2; 3^2; 3 2 1; 3 1^3; 2^3; 2^2 1^2; 2 1^4; 1^6
slack=(1,1) (6,1); E=fail; n=7: 5; 4 1; 3 2; 3 1^2; 2^2 1; 2 1^3; 1^5
slack=(1,1) (7,1); E=fail; n=5: 4; 3 1; 2^2; 2 1^2; 1^4
slack=(1,1) (8,1); E=fail; n=3: 3; 2 1; 1^3
slack=(1,1) (9,1); E=fail; n=2: 2; 1^2
slack=(1,1) (10,1); E=fail; n=1: 1
slack=(1,1) (11,1); E=fail; n=1: -
slack=(2,1) (2,1); E=fail; n=7: 8; 7 1; 6 2; 6 1^2; 5 3; 5 2 1; 5 1^3
slack=(2,1) (2,1); E=pass; n=15: 4^2; 4 3 1; 4 2^2; 4 2 1^2; 4 1^4; 3^2 2; 3^2 1^2; 3 2^2 1; 3 2 1^3; 3 1^5; 2^4; 2^3 1^2; 2^2 1^4; 2 1^6; 1^8
slack=(2,1) (3,1); E=fail; n=4: 7; 6 1; 5 2; 5 1^2
slack=(2,1) (3,1); E=pass; n=11: 4 3; 4 2 1; 4 1^3; 3^2 1; 3 2^2; 3 2 1^2; 3 1^4; 2^3 1; 2^2 1^3; 2 1^5; 1^7
slack=(2,1) (4,1); E=fail; n=2: 6; 5 1
slack=(2,1) (4,1); E=pass; n=9: 4 2; 4 1^2; 3^2; 3 2 1; 3 1^3; 2^3; 2^2 1^2; 2 1^4; 1^6
slack=(2,1) (5,1); E=fail; n=7: 5; 4 1; 3 2; 3 1^2; 2^2 1; 2 1^3; 1^5
slack=(2,1) (6,1); E=fail; n=5: 4; 3 1; 2^2; 2 1^2; 1^4
slack=(2,1) (7,1); E=fail; n=3: 3; 2 1; 1^3
slack=(2,1) (8,1); E=fail; n=2: 2; 1^2
slack=(2,1) (9,1); E=fail; n=1: 1
slack=(2,1) (10,1); E=fail; n=1: -
slack=(3,1) (3,1); E=fail; n=2: 6; 5 1
slack=(3,1) (3,1); E=pass; n=9: 4 2; 4 1^2; 3^2; 3 2 1; 3 1^3; 2^3; 2^2 1^2; 2 1^4; 1^6
slack=(3,1) (4,1); E=fail; n=1: 5
slack=(3,1) (4,1); E=pass; n=6: 4 1; 3 2; 3 1^2; 2^2 1; 2 1^3; 1^5
slack=(3,1) (5,1); E=fail; n=5: 4; 3 1; 2^2; 2 1^2; 1^4
slack=(3,1) (6,1); E=fail; n=3: 3; 2 1; 1^3
slack=(3,1) (7,1); E=fail; n=2: 2; 1^2
slack=(3,1) (8,1); E=fail; n=1: 1
slack=(3,1) (9,1); E=fail; n=1: -
slack=(4,1) (4,1); E=pass; n=5: 4; 3 1; 2^2; 2 1^2; 1^4
slack=(4,1) (5,1); E=fail; n=3: 3; 2 1; 1^3
slack=(4,1) (6,1); E=fail; n=2: 2; 1^2
slack=(4,1) (7,1); E=fail; n=1: 1
slack=(4,1) (8,1); E=fail; n=1: -
slack=(5,1) (5,1); E=fail; n=2: 2; 1^2
slack=(5,1) (6,1); E=fail; n=1: 1
slack=(5,1) (7,1); E=fail; n=1: -
slack=(6,1) (6,1); E=fail; n=1: -

m=11: total=135, E_pass=70, E_fail=65, P_numeric_remaining=70
Independent enumeration agrees.
slack=-; E=fail; n=65: 14; 13 1; 12 2; 12 1^2; 11 3; 11 2 1; 11 1^3; 10 4; 10 3 1; 10 2^2; 10 2 1^2; 10 1^4; 9 5; 9 4 1; 9 3 2; 9 3 1^2; 9 2^2 1; 9 2 1^3; 9 1^5; 8 6; 8 5 1; 8 4 2; 8 4 1^2; 8 3^2; 8 3 2 1; 8 3 1^3; 8 2^3; 8 2^2 1^2; 8 2 1^4; 8 1^6; 7^2; 7 6 1; 7 5 2; 7 5 1^2; 7 4 3; 7 4 2 1; 7 4 1^3; 7 3^2 1; 7 3 2^2; 7 3 2 1^2; 7 3 1^4; 7 2^3 1; 7 2^2 1^3; 7 2 1^5; 7 1^7; 6^2 2; 6^2 1^2; 6 5 3; 6 5 2 1; 6 5 1^3; 6 4^2; 6 4 3 1; 6 4 2^2; 6 4 2 1^2; 6 4 1^4; 6 3^2 2; 6 3^2 1^2; 6 3 2^2 1; 6 3 2 1^3; 6 3 1^5; 6 2^4; 6 2^3 1^2; 6 2^2 1^4; 6 2 1^6; 6 1^8
slack=-; E=pass; n=70: 5^2 4; 5^2 3 1; 5^2 2^2; 5^2 2 1^2; 5^2 1^4; 5 4^2 1; 5 4 3 2; 5 4 3 1^2; 5 4 2^2 1; 5 4 2 1^3; 5 4 1^5; 5 3^3; 5 3^2 2 1; 5 3^2 1^3; 5 3 2^3; 5 3 2^2 1^2; 5 3 2 1^4; 5 3 1^6; 5 2^4 1; 5 2^3 1^3; 5 2^2 1^5; 5 2 1^7; 5 1^9; 4^3 2; 4^3 1^2; 4^2 3^2; 4^2 3 2 1; 4^2 3 1^3; 4^2 2^3; 4^2 2^2 1^2; 4^2 2 1^4; 4^2 1^6; 4 3^3 1; 4 3^2 2^2; 4 3^2 2 1^2; 4 3^2 1^4; 4 3 2^3 1; 4 3 2^2 1^3; 4 3 2 1^5; 4 3 1^7; 4 2^5; 4 2^4 1^2; 4 2^3 1^4; 4 2^2 1^6; 4 2 1^8; 4 1^10; 3^4 2; 3^4 1^2; 3^3 2^2 1; 3^3 2 1^3; 3^3 1^5; 3^2 2^4; 3^2 2^3 1^2; 3^2 2^2 1^4; 3^2 2 1^6; 3^2 1^8; 3 2^5 1; 3 2^4 1^3; 3 2^3 1^5; 3 2^2 1^7; 3 2 1^9; 3 1^11; 2^7; 2^6 1^2; 2^5 1^4; 2^4 1^6; 2^3 1^8; 2^2 1^10; 2 1^12; 1^14

```
