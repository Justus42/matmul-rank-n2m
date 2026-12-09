Außerhalb der Stufen, ungeprüft, kein Status.

# A₉, ρ = 3: Gegenlesung von `chatgpt-a9-k4e-blatt-c.md` (BC1–BC3)

| Kontrollpunkt | Urteil | Korrektur oder fehlender Satz |
|---|---|---|
| 1. BC1 | trägt | Keine Korrektur. Die Wurzelregel an X, τ_{L,X} ∉ r_X, die kontrapositive Anwendung von TK5′(2) und der Inzidenzschluss stimmen. TK5′(2) gilt für jede Λ-Gerade, auch mit nichtskalarem Gegenende oder als Blatt: Es geht nur der E-Block der Geraden ein. Präzisierung: Die Verschiedenheit der E-Schnittpunkte braucht X ∉ E und die Verschiedenheit der Rohgeraden, sonst nichts. |
| 2. BC2 | trägt | Keine Korrektur. Komplemente, Zielparameter und gemiedener Wert δ stimmen in allen drei Zeilen. Das Zentrum ist C, B bzw. A, die drei Λ-Geraden sind AC, BC, CZ bzw. AB, BC, BD bzw. AB, AC, AD. Die Rechnung (§5) bestätigt die Tabelle Eintrag für Eintrag. Vereinfachung: Die Zeilen sind entbehrlich. Es genügt, dass das eigene Paar eine Zweiermenge aus {u,v,w} ist. Diese drei Zweiermengen sind genau r_A, r_B, r_C. |
| 3. Vollständigkeit | trägt | Die Einteilung nach δ ist erschöpfend. Alle vier Signaturen kommen vor, für jedes δ. Die Ergänzung in `opus-gegenlesung-a9-teilkollisionen.md` §4 streicht nur Varianten, die schon an TK3 scheitern, und fügt keine hinzu. BC2 benutzt weder Signaturen noch Sichtbarkeit im TK2-Quotienten. Die Reichweite bleibt konditional auf TC3 und TK3. |
| 4. BC3 | entbehrlich | Der Schluss benutzt BC3 nicht. Die Belegung, unter der BC3 formuliert ist, ist nach BC2 schon unmöglich. BC3 wurde inhaltlich nicht geprüft. |

**hergeleitet (Prosa)** — Gesamturteil: Ich finde keinen Fehler in BC1 und BC2. Der Ausschluss der Außenform K₄−e mit Blatt an C trägt im Rahmen TC3, TK3, TK5′(1)–(2) und EI. Er braucht weder Kontraktion noch Rückhebung noch BC3. Die tragende Kette ist kurz. TK3 und m_E ≤ 2 legen das eigene Paar als Zweiermenge aus {u,v,w} fest, also als r_X eines skalaren Zentrums vom Grad drei. BC1 verbietet genau das. Die symbolische Aufzählung (§5) bestätigt die Tabelle von BC2, die Signaturliste von TC3 und den Widerspruch in allen 270 Fällen mit genau zwei häufigen Werten, mit zwei unabhängigen Methoden.

**offen** — Ein Nebenbefund aus der Gegenprobe (§3, letzter Absatz) ist neu und stammt von mir allein. Er braucht eigene Gegenlesung. Für den Schluss ist er nicht nötig.

## 0. Lesestand, Offenlegung, Verbrauch

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, Zweig `main`, Commit `a42339e06ca5b924c1e090d1d979aa3baf1adb1a`. Gelesen (unter `erkundung/char2-allgemein/claude/`, außer CLAUDE.md):

| Kürzel | Datei | Umfang, Blob |
|---|---|---|
| Auftrag | `auftrag-opus-gegenlesung-a9-k4e-blatt-c.md` | ganz, `41af20b5` |
| — | `CLAUDE.md` | ganz, `1152cc52` |
| BC | `chatgpt-a9-k4e-blatt-c.md` | ganz, `6f01bfef` |
| TC | `chatgpt-a9-teilkollisionen.md` | ganz geöffnet, ausgewertet nur §1.3, `2188cbfd` |
| OC | `opus-gegenlesung-a9-teilkollisionen.md` | Übersicht, §4, `7e8f7088` |
| GT | `chatgpt-gegenlesung-a9-tk5-strich.md` | ganz geöffnet, ausgewertet §1, `de5f86ca` |
| OT | `opus-gegenlesung-a9-tau-kollisionen.md` | §3, §5, `9067a62e` |
| SE | `chatgpt-a9-sechs-drei-eins.md` | ganz, `1e95031b` |

**hergeleitet (Prosa)** — Offenlegung: Die Werkzeugausgabe hat TC und GT jeweils ganz angezeigt. Ausgewertet habe ich nur die genannten Abschnitte. Bei TC habe ich die Definition von m(t) aus §1 (erster Absatz) zur Kenntnis genommen. Keine gesperrte Datei geöffnet, auch keine Datei `pruefung-*.md`. Außer CLAUDE.md war kein Projektgedächtnis eingeblendet. Verbrauch: keine Subagenten, keine Fremdmodelle, ein Rechenblock von unter einer Sekunde (§5).

**übernommen (Quelle)** — Eingänge, nicht erneut kontrolliert: EI (SE §0, GT §1). Die Markierungsrichtung einer Λ-Geraden am Punkt P hat das Eigenpolynom (x+τ_Q)(x+τ_R) mit den beiden anderen Markierungsparametern. Das gilt pro Richtung, auch am nichtskalaren Grad-2-Block und am Blatt (OT §3). TK1 (OT §3) und TK3 (TC §1, erster Absatz). TK5′(1)–(3) (OT §5, GT §1). SE1 mit den skalaren Zentren A, B, C bei K₄−e mit Blatt an C. SE §1.1: Jede Λ-Gerade markiert genau einmal auf E, die Rohgeraden sind verschieden. TC3 (TC §1.3, OC §4).

## 1. Kontrollpunkt 1: BC1

**hergeleitet (Prosa)** — Wurzelregel. X ist ein skalarer Zweierblock außerhalb E, also M_X(x) = π_X(x)·I mit einem monischen Quadratpolynom π_X. Jede an X markierende Λ-Richtung ist Eigenrichtung mit dem EI-Polynom (x+τ_{L,Y})(x+τ_{L,Q}). Das muss π_X sein, also r_X = {τ_{L,Y}, τ_{L,Q}}. Die drei Parameter auf L sind paarweise verschieden, also τ_{L,X} ∉ r_X. Das Außenpaar {τ_{L,X}, τ_{L,Y}} enthält τ_{L,X} und ist daher ≠ r_X. Ist r_X = {β,γ}, gilt das für jede an X markierende Λ-Gerade. **Charakteristik 2:** Die Faktoren lauten (x+τ). Sonst ist der Schritt körperunabhängig. Trägt.

**hergeleitet (Prosa)** — Kontrapositive Anwendung von TK5′(2). TK5′(2) entsteht so: Die E-Markierung Q von L liegt auf L∩E. Liegt Q nicht in {P_β,P_γ}, so ist Q nach TK5′(1) ein Einerblock mit M_Q(x) = (x+β)(x+γ). Die L-Richtung dort hat nach EI das Polynom (x+τ_{L,X})(x+τ_{L,Y}). Vergleich der monischen Polynome mit verschiedenen Wurzeln liefert Außenpaar = {β,γ}. Eingang sind nur EI am E-Block Q und TK5′(1). Die Art der Außenblöcke X und Y geht nicht ein. Die Kontraposition gilt daher für jede Λ-Gerade, auch mit nichtskalarem Gegenende (AD, BD am D-Block) und für das Blatt CZ. GT §1.2 sagt dasselbe („weder die Skalarität der Außenknoten noch … Dreierpalette“). An X selbst braucht BC1 die Skalarität, am Gegenende nicht. **Charakteristik 2:** Hier gehen TK5′(1) und damit (a), (b) aus GT §1.1–1.2 ein: der Quartikrang, D_P ⊆ X_P wegen n_E(P)² = 0 und die Frobeniusinjektivität. Trägt.

**hergeleitet (Prosa)** — Verschiedene E-Schnittpunkte. Haben zwei verschiedene Λ-Geraden durch X denselben Punkt Q auf E, so enthalten beide X und Q. Wegen X ∉ E ist X ≠ Q, also fallen die Geraden zusammen. Das widerspricht der Verschiedenheit der Rohgeraden. Damit treffen höchstens zwei an X markierende Λ-Geraden E in {P_β,P_γ}, je eine in jedem Punkt. Bei mindestens drei Markierungen und r_X = {β,γ} entsteht ein Widerspruch. Dazu sind weder die Kapazität zwei aus TK5′(3) noch die Unterscheidung zwischen eigenem Einer- und Zweierblock nötig. Die Bemerkung in BC, eine Doppelbelegung rette nichts, stimmt. Trägt.

**hergeleitet (Prosa)** — Zwei Präzisierungen ohne Korrektur. (i) An einem Zweierblock außerhalb E mit drei Λ-Markierungen ist die Skalarität keine Zusatzannahme. Sie folgt aus SE1: drei verschiedene Eigenlinien in Dimension zwei, verschieden durch Frobeniusinjektivität (**Charakteristik 2**). (ii) BC1 braucht genau zwei eigene Markierungen mit β ≠ γ, sonst ist TK5′ nicht anwendbar. Im Rahmen von BC2 liefern TK3 und m_E ≤ 2 das.

## 2. Kontrollpunkt 2: BC2

**übernommen (Quelle)** — TC3: r_A = {u,v}, r_B = {u,w}, r_C = {v,w}.

**hergeleitet (Prosa)** — Innere Kanten nach TK1 (r_X ∩ r_Y = {τ_M}, τ_{L,X} = r_Y∖{τ_M}). AB hat E-Parameter u, τ_{AB,A} = w und τ_{AB,B} = v, also das Außenpaar {v,w}. AC hat E-Parameter v und Außenpaar {w,u}. BC hat E-Parameter w und Außenpaar {v,u}. Jeder Wert aus {u,v,w} kommt zweimal vor. Für AD gilt r_A = {p_A, τ_{AD,E}} mit p_A ∈ {u,v}, und a ∉ {u,v}. Für BD gilt p_B ∈ {u,w}, b ∉ {u,w}. Für CZ gilt p_C ∈ {v,w}, c ∉ {v,w}. Der E-Parameter ist jeweils die andere Wurzel. Am D-Block wird nichts vorausgesetzt. Das stimmt mit der Tabelle in BC §1.2 überein.

**hergeleitet (Prosa)** — Gemiedener Wert. Die Komplemente liegen in {u,v,w}. Neue Werte erscheinen nur auf den Zielplätzen a, b, c. Die Menge der Komplementwerte hat mindestens zwei Elemente, weil r_A ∩ r_B ∩ r_C = ∅ ist. Hat sie drei, so sind u, v, w alle häufig, und TK3 scheitert. Also hat sie genau zwei Elemente. Diese sind häufig, nach TK3 eigen, und wegen m_E ≤ 2 bilden sie das ganze eigene Paar. δ ist der dritte Wert. Auf einem Zielplatz würde er häufig, also ist er dort ausgeschlossen. Zeilenweise:

| δ | AD (p_A, a) | BD (p_B, b) | CZ (p_C, c) | Zentrum, r_X | drei Λ-Geraden, Außenpaare |
|---|---|---|---|---|---|
| u | (v, w/neu) | (w, v/neu) | (v/w, neu) | C, {v,w} | AC {u,w}, BC {u,v}, CZ {c,p_C} mit c ∉ {v,w} |
| v | (u, w/neu) | (u/w, neu) | (w, u/neu) | B, {u,w} | AB {v,w}, BC {u,v}, BD {b,p_B} mit b ∉ {u,w} |
| w | (u/v, neu) | (u, v/neu) | (v, u/neu) | A, {u,v} | AB {v,w}, AC {u,w}, AD {a,p_A} mit a ∉ {u,v} |

**hergeleitet (Prosa)** — Die Tabelle stimmt Eintrag für Eintrag mit BC überein. In jeder Zeile hat das Zentrum Grad drei und r_X gleich dem eigenen Paar. BC1 liefert den Widerspruch. Die drei Außenpaare in der letzten Spalte sind jeweils ≠ r_X. Das folgt schon aus BC1, die Spalte prüft es nur nach. Trägt.

**hergeleitet (Prosa)** — Vereinfachung. Das eigene Paar ist nach dem vorigen Absatz eine Zweiermenge aus {u,v,w}. Die drei Zweiermengen von {u,v,w} sind genau r_A, r_B, r_C. Nach SE1 haben A, B, C je drei Λ-Markierungen. BC1 schließt jede Lage aus. Die Zielparameter, der Ausschluss von δ auf den Zielplätzen und die Häufigkeit neuer Werte werden dafür nicht gebraucht. Die Zeilenanalyse von BC zeigt nur, welches Zentrum zu welchem δ gehört.

## 3. Kontrollpunkt 3: Vollständigkeit

**hergeleitet (Prosa)** — Einteilung. Nach TC3 bleiben bei K₄−e mit Blatt an C nur Verteilungen mit dem Dreieckstyp und genau zwei häufigen Werten. Null oder ein häufiger Wert kommen wegen der Komplemente nicht vor. Drei verwirft TK3. Bei genau zwei ist δ eindeutig bestimmt (§2). Die drei Teilklassen δ = u, v, w sind also disjunkt und erschöpfend.

**hergeleitet (Prosa)** — Signaturen. Bei δ = u gilt m(v) = 3 + [p_C = v] + [b = v] und m(w) = 3 + [p_C = w] + [a = w]. Für p_C = v entstehen (4,3), (4,4), (5,3), (5,4), für p_C = w die Spiegelbilder. Die Fälle δ = v, w sind symmetrisch. Jede Teilklasse liefert also alle vier Signaturen (3,4), (3,5), (4,4), (4,5). Die Zeile „alle vier Signaturen entfallen“ im Kopf von BC stimmt. BC2 benutzt die Signaturen nicht, die Signaturlage ist für den Schluss gleichgültig.

**hergeleitet (Prosa)** — Ergänzung aus OC §4. Sie betrifft die ganze Viererkomponente. Die Varianten „keine innere Kante gelöscht“ und „AB gelöscht“ ergeben die Vollkollision mit drei häufigen Werten und scheitern schon an TK3. Übrig bleiben AD beidseitig unsichtbar, BD beidseitig unsichtbar und die Teilkomponente ABC. Alle drei haben den Dreieckstyp, der Fall ABD scheitert schon in TC3. Die Ergänzung legt höchstens zusätzliche Gleichheiten fest, etwa AB = BC an B. Sie verkleinert die Wahlmenge und erzeugt keinen neuen Fall. BC2 deckt die ganze Wahlmenge ab und benutzt die Sichtbarkeit im TK2-Quotienten nicht. Eine im Quotienten unsichtbare Kante markiert trotzdem und geht über EI in BC1 ein. Die Bemerkung in BC §1.2 dazu stimmt. Trägt.

**übernommen (Quelle)** — Bedingte Reichweite: Der Ausschluss gilt nur, soweit TC3 alle Quotiententypen dieser Form auf den Dreieckstyp führt und TK3 gilt. Beides ist hier Eingang, gelesen in TC §1.3 und OC §4.

**hergeleitet (Prosa)** — Nebenbefund, für den Schluss nicht nötig. BC1 ist der Fall „Grad drei“ einer allgemeineren Inzidenzregel. Bei m_E = 2 und eigenem Paar {β,γ} treffen alle Λ-Geraden mit Außenpaar ≠ {β,γ} die Gerade E in P_β oder P_γ (TK5′(2)). Zwei solche Geraden mit gemeinsamem Außenblock treffen E in verschiedenen Punkten. Im Außengraphen bilden diese Geraden daher zwei Paarungen: höchstens Grad zwei und kein ungerader Kreis. Beim Sterntyp r_C = {u,s} haben die drei Dreieckskanten die Außenpaare {v,w}, {s,v}, {s,w}. Für jedes eigene Paar sind mindestens zwei davon betroffen. Liegt u oder ein neuer Wert im eigenen Paar, so sind alle drei betroffen, und das Dreieck ist ein ungerader Kreis. Bei {v,w} trifft es AC und BC und zusätzlich CZ, denn p_C ∈ {u,s}. Bei {s,v} trifft es AB, BC und BD, denn p_B ∈ {u,w}. Bei {s,w} trifft es AB, AC und AD. In jedem Fall hat ein Knoten Grad drei. Also scheitert auch der Sterntyp an C mit genau zwei häufigen Werten allein an der Inzidenz. Die Rechnung bestätigt das (§5, Kontrolllauf, Methode 2: 498 von 498). Damit hängt der Schluss von TC3 schwächer ab als in BC §2 angegeben. TC3 wird nur noch gebraucht, um beim Sterntyp die Fälle mit höchstens einem häufigen Wert auszuschließen. Neu und von mir allein, ohne Gegenlesung.

## 4. Kontrollpunkt 4: BC3

**hergeleitet (Prosa)** — Der Widerspruch in BC2 benutzt nur BC1, TC3, TK3 und m_E ≤ 2. BC3 und TK5′(3) gehen nicht ein. Auch §2 von BC (keine Rückhebung) stützt sich nur auf BC2. BC3 ist eine Folgerung aus einer Belegung, die BC2 schon ausschließt. Für den Schluss ist BC3 entbehrlich. BC sagt das selbst. Den Inhalt von BC3 habe ich auftragsgemäß nicht kontrolliert. Er gilt nicht als gegengelesen.

## 5. Rechenblock

**hergeleitet (Prosa)** — Das Skript `bccheck.py` (Anhang A) zählt symbolisch alle TK1-zulässigen Wahlen auf. Für AD, BD, CZ werden Komplement und Zielparameter gewählt, mit den Werten u, v, w und drei neuen Symbolen. Das deckt jedes Gleichheitsmuster der drei Zielplätze ab. Danach bildet es die Häufigkeiten in den sechs Außenpaaren und wendet TK3 an. Bei genau zwei häufigen Werten prüft es zweierlei:

- Methode 1 ist die BC1-Regel: ein Zentrum X mit r_X gleich dem eigenen Paar und drei Geraden, deren Außenpaar ungleich dem eigenen Paar ist.
- Methode 2 ist unabhängig davon eine Rückwärtssuche nach E-Punkten für die sechs Geraden. Zur Wahl stehen zwei eigene Punkte und sechs transversale Punkte. Verwendet werden nur TK5′(2) und die Inzidenzregel „gemeinsamer Außenblock ⇒ verschiedener E-Punkt“, ohne Kapazitätsschranke und ohne Bedingung am D-Block.

Gegenproben: (i) Methode 2 ohne Inzidenzregel. (ii) Ein Lauf mit dem Sterntyp r_C = {u,s}, den TC3 ausschließt. Dort muss Methode 1 in vielen Fällen schweigen.

**hergeleitet (Prosa)** — Ergebnis (Anhang B). Für den Dreieckstyp gibt es 270 Fälle mit zwei und 242 mit mindestens drei häufigen Werten, keinen mit höchstens einem. Die Signaturen sind genau (3,4), (3,5), (4,4), (4,5). Methode 1 und Methode 2 finden in allen 270 Fällen den Widerspruch, ohne Abweichung. Die Tabelle nach δ stimmt Eintrag für Eintrag mit BC §1.2 überein, ebenso die Zuordnung der Zentren C, B, A. Gegenprobe (i): Ohne Inzidenzregel sind alle 270 Fälle lösbar, der Widerspruch kommt also aus der Inzidenz. Gegenprobe (ii): Methode 1 greift nur in 63 von 498 Fällen, ist also nicht leer. Methode 2 greift in allen 498 Fällen (Nebenbefund in §3). Die Rechnung prüft die Kombinatorik von BC2 auf der Ebene TK1, TK3, TK5′(2) und Inzidenz. EI, TK5′ und TC3 selbst prüft sie nicht.

## 6. Bilanz

**hergeleitet (Prosa)** — BC1 und BC2 tragen ohne Korrektur. Die Teilklassen sind vollständig, auch mit der Ergänzung aus OC §4. BC3 ist entbehrlich. Für den Ausschluss von K₄−e mit Blatt an C genügt die Kette TC3 → zwei häufige Werte in {u,v,w} → eigenes Paar = r_X eines Zentrums vom Grad drei → BC1. **Charakteristik 2** steckt nur in den Eingängen: EI mit den Faktoren (x+τ), TK5′(1) mit Quartikrang und D_P ⊆ X_P, und die Frobeniusinjektivität für die Skalarität von A, B, C. Der Inzidenzschritt selbst ist körperunabhängig.

**offen** — Die Reichweite ist konditional auf TC3 und TK3, deren Gegenlesungen hier nicht Gegenstand sind. Der Nebenbefund in §3 (allgemeine Inzidenzregel, Sterntyp) ist ungeprüft und neu. Keine Aussage über andere Außenformen, keine Realisierbarkeitsaussage, kein Statuswechsel.

## Anhang A: Code `bccheck.py`

```python
#!/usr/bin/env python3
# Symbolic enumeration for BC2 (K4-e, leaf at C, missing edge CD) under the
# TC3 triangle type r_A={u,v}, r_B={u,w}, r_C={v,w}.
# Method 1: TK3 filter + BC1 rule (pigeonhole at a scalar centre).
# Method 2 (independent): backtracking over E-points of the six lines with
#   only TK5'(2) and the incidence rule "two lines through a common outer
#   block meet E in different points".
# Control runs: (i) method 2 without the incidence rule, (ii) star type for C.
from itertools import product
from collections import Counter

BASE = ['u', 'v', 'w']
NEW = ['n1', 'n2', 'n3']          # enough for every equality pattern of three targets

def one(S):
    assert len(S) == 1
    return next(iter(S))

def cases(rA, rB, rC):
    VALS = sorted(rA | rB | rC) + NEW
    """All TK1-admissible parameter choices for AD, BD, CZ.
    Each line: dict with outer blocks, outer parameters, E-parameter."""
    for pA, pB, pC in product(sorted(rA), sorted(rB), sorted(rC)):
        for a, b, c in product(VALS, VALS, VALS):
            if a in rA or b in rB or c in rC:
                continue          # target at a scalar centre lies outside r_X
            eA = one(rA - {pA}); eB = one(rB - {pB}); eC = one(rC - {pC})
            yield dict(pA=pA, a=a, pB=pB, b=b, pC=pC, c=c, eA=eA, eB=eB, eC=eC)

def lines(rA, rB, rC, cs):
    """Six Lambda-lines: name -> (outer block 1, outer block 2, outer pair, E-param)."""
    def edge(X, Y, rX, rY):
        m = rX & rY; assert len(m) == 1
        tE = one(m)
        tX = one(rY - {tE}); tY = one(rX - {tE})
        assert len({tX, tY, tE}) == 3
        return (X, Y, frozenset({tX, tY}), tE)
    L = {
        'AB': edge('A', 'B', rA, rB),
        'AC': edge('A', 'C', rA, rC),
        'BC': edge('B', 'C', rB, rC),
        'AD': ('A', 'D', frozenset({cs['a'], cs['pA']}), cs['eA']),
        'BD': ('B', 'D', frozenset({cs['b'], cs['pB']}), cs['eB']),
        'CZ': ('C', 'Z', frozenset({cs['c'], cs['pC']}), cs['eC']),
    }
    return L

def freq(L):
    m = Counter()
    for (_, _, pair, _) in L.values():
        for t in pair:
            m[t] += 1
    return m

def method1(L, own, r):
    """BC1: a scalar centre X with r_X = own and >=3 marking lines, all with
    outer pair != own, gives a contradiction."""
    hits = []
    for X, rX in r.items():
        if rX != own:
            continue
        through = [n for n, (P, Q, pair, _) in L.items() if X in (P, Q)]
        bad = [n for n in through if L[n][2] != own]
        if len(bad) >= 3:
            hits.append((X, tuple(sorted(bad))))
    return hits

def method2(L, own, incidence=True):
    """Search an assignment of E-points. Points: own points 'P:'+sigma and six
    transversal points 'T1'..'T6'. TK5'(2): outer pair != own -> own point.
    Incidence: lines sharing an outer block get different E-points."""
    names = list(L)
    pts = ['P:' + s for s in sorted(own)] + ['T%d' % i for i in range(1, 7)]
    def allowed(n):
        return pts[:2] if L[n][2] != own else pts
    assign = {}
    def ok(n, p):
        if not incidence:
            return True
        for m, q in assign.items():
            if q == p and ({L[n][0], L[n][1]} & {L[m][0], L[m][1]}):
                return False
        return True
    def bt(i):
        if i == len(names):
            return dict(assign)
        n = names[i]
        for p in allowed(n):
            if ok(n, p):
                assign[n] = p
                r = bt(i + 1)
                if r:
                    return r
                del assign[n]
        return None
    return bt(0)

def run(label, rA, rB, rC, verbose=True):
    r = {'A': frozenset(rA), 'B': frozenset(rB), 'C': frozenset(rC)}
    stats = Counter(); sigs = set(); rows = {}
    feasible2 = 0; feasible_noinc = 0; mismatch = 0
    for cs in cases(r['A'], r['B'], r['C']):
        L = lines(r['A'], r['B'], r['C'], cs)
        m = freq(L)
        F = frozenset(t for t in m if m[t] >= 3)
        if len(F) >= 3:
            stats['>=3 frequent (TK3)'] += 1; continue
        if len(F) <= 1:
            stats['<=1 frequent'] += 1; continue
        stats['2 frequent'] += 1
        own = F
        sigs.add(tuple(sorted(m[t] for t in F)))
        h1 = method1(L, own, r)
        sol = method2(L, own, True)
        if h1: stats['method1 contradiction'] += 1
        if sol is None: stats['method2 infeasible'] += 1
        else: feasible2 += 1
        if (not h1) != (sol is not None): mismatch += 1
        if method2(L, own, False) is not None: feasible_noinc += 1
        delta = (set(BASE) - own)
        key = ''.join(sorted(delta)) if len(delta) == 1 else 'own∉{u,v,w}:' + ','.join(sorted(own))
        rw = rows.setdefault(key, {'centre': set(), 'AD': set(), 'BD': set(), 'CZ': set()})
        rw['centre'].update(X for X, _ in h1)
        nv = lambda t: 'neu' if t in NEW else t
        rw['AD'].add((cs['pA'], nv(cs['a']))); rw['BD'].add((cs['pB'], nv(cs['b'])))
        rw['CZ'].add((cs['pC'], nv(cs['c'])))
    print('==', label, ' r_A=%s r_B=%s r_C=%s' % (sorted(rA), sorted(rB), sorted(rC)))
    for k in sorted(stats): print('  %-26s %d' % (k, stats[k]))
    print('  signatures (2 frequent):', sorted(sigs))
    print('  method2 feasible:', feasible2, ' cases method1 silent, method2 infeasible:', mismatch)
    print('  control (no incidence rule) feasible:', feasible_noinc)
    if not verbose:
        return
    for k in sorted(rows):
        rw = rows[k]
        print('  delta=%s centre=%s' % (k, sorted(rw['centre'])))
        for e in ('AD', 'BD', 'CZ'):
            print('     %s (complement,target): %s' % (e, sorted(rw[e])))

run('TC3 triangle type', {'u', 'v'}, {'u', 'w'}, {'v', 'w'})
# control: star type at C (excluded in TC3 by TC2, run only to see that the
# BC1 test is not vacuous when the own pair is no root pair of a degree-3 centre)
run('control: star type at C', {'u', 'v'}, {'u', 'w'}, {'u', 's'}, verbose=False)
```

Aufruf: `python3 -I bccheck.py`, Laufzeit unter einer Sekunde.

## Anhang B: Rohausgabe

```
== TC3 triangle type  r_A=['u', 'v'] r_B=['u', 'w'] r_C=['v', 'w']
  2 frequent                 270
  >=3 frequent (TK3)         242
  method1 contradiction      270
  method2 infeasible         270
  signatures (2 frequent): [(3, 4), (3, 5), (4, 4), (4, 5)]
  method2 feasible: 0  cases method1 silent, method2 infeasible: 0
  control (no incidence rule) feasible: 270
  delta=u centre=['C']
     AD (complement,target): [('v', 'neu'), ('v', 'w')]
     BD (complement,target): [('w', 'neu'), ('w', 'v')]
     CZ (complement,target): [('v', 'neu'), ('w', 'neu')]
  delta=v centre=['B']
     AD (complement,target): [('u', 'neu'), ('u', 'w')]
     BD (complement,target): [('u', 'neu'), ('w', 'neu')]
     CZ (complement,target): [('w', 'neu'), ('w', 'u')]
  delta=w centre=['A']
     AD (complement,target): [('u', 'neu'), ('v', 'neu')]
     BD (complement,target): [('u', 'neu'), ('u', 'v')]
     CZ (complement,target): [('v', 'neu'), ('v', 'u')]
== control: star type at C  r_A=['u', 'v'] r_B=['u', 'w'] r_C=['s', 'u']
  2 frequent                 498
  <=1 frequent               159
  >=3 frequent (TK3)         343
  method1 contradiction      63
  method2 infeasible         498
  signatures (2 frequent): [(3, 3), (3, 4), (3, 5), (4, 4), (4, 5)]
  method2 feasible: 0  cases method1 silent, method2 infeasible: 435
  control (no incidence rule) feasible: 498
```
