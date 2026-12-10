Außerhalb der Stufen, ungeprüft, kein Status.

# A₉, ρ=3: Eine Defektgerade in der Minimallage von (5,4,1)

| Schritt | Schluss ja/nein | Gebrauchte Bedingung |
|---|---|---|
| EH1: Blätter eliminieren | ja | derselbe T_out, t_X=a≠b, alle Blätter haben t=b |
| EH2: H-Normale im Spann der beiden Einzelkantennormalen | ja | Projektion modulo FX und gemeinsamer letzter Faktor ν_H |
| EH3: Beide Einzelkantengeraden meiden X | ja, X-Anteil muss null sein | zwei Normalenkontraktionen, Frobeniusorthogonalität |
| EH4: Eine Einzelkantengerade geht geometrisch durch X | ja, entfällt | Kontraktion mit X^[2]; A,B unabhängig |
| EH5: Minimallage | ja, entfällt konditional | bereits eine einzige H genügt; keine EP5-Bedingung erforderlich |

**hergeleitet (Prosa)** — Ergebnis: Die in ED4 beobachtete Nullstelle hat eine strukturelle Erklärung. Schon Schritt 4 für eine einzige H ist in der beauftragten Minimallage mit nichtnulligem X-Anteil unverträglich. Der Schluss benutzt keine Annahme dim G₁=2 oder dim U₁=1, keine Differenzmatrix, kein g aus EP2 und keine Suchstatistik. Er gilt in jeder Charakteristik-2-Körperkarte, auch bei Fernschnittpunkten. Ein etwas allgemeineres Sternträgerkriterium steht in EH5.

## 0. Lesestand

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, `main`, Commit [`5505290b7064fc1bca3912ce3b58f1a04a6a6487`](https://github.com/Justus42/matmul-rank-n2m/commit/5505290b7064fc1bca3912ce3b58f1a04a6a6487). Auftrag `auftrag-chatgpt-a9-eine-h-minimal.md` zuerst, ganz. Positivliste (unter `erkundung/char2-allgemein/claude/`, außer CLAUDE.md): `CLAUDE.md` (ganz, 1152cc52), ED `chatgpt-a9-ep5.md` (ganz, 7e2f5aee), EP `chatgpt-a9-endpunkte.md` (EP2 und EP4, e763c93d), CC `claudecode-a9-ed4.md` (Tabellen, Kurzfassung, §§3–4 zu Befunden und Dimensionsansatz, ohne Code, 97727d11). Keine weitere oder gesperrte Datei ausgewertet. Früherer Gesprächskontext eingeblendet, kein zusätzlicher mathematischer Eingang. Die spezielle Lieferform geht der allgemeinen PR-Anweisung vor. Keine Rechnung im Sinne eines Rechenblocks, keine Feldsuche, Profilarbeit, externe Recherche oder Repository-Änderung. Die Gegenlesestände stammen aus dem Auftrag.

**übernommen (Quelle)** — CC §4: In rund 3,4·10⁷ Kandidaten der untersuchten Karten und Dimensionstypen wurde keine zulässige Lage mit einer H gefunden. Wo ein zusätzlicher Vektor mit den benötigten Blattquotienten auftrat, war der X-Anteil des u-Vektors null. CC bezeichnet dies ausdrücklich als Hinweis, nicht als allgemeinen Satz. Die naive Dimensionsbilanz aus CC §3 setzt unabhängige Bedingungen voraus; sie ist nicht an einer zulässigen Lage mit einer H bestätigt.

**übernommen (Quelle)** — Notation aus ED4, EP2/EP4: F hat Charakteristik 2. Die gemeinsame Außenzerlegung ist Y=F³⊗F³=⊕_P Y_P, Y_P=n_E(P)P⊗G_P, G_P⊆(P^[2])⊥. Hier und unten bedeutet [2] koordinatenweises Quadrat, die Paarung zwischen Normalen und Punkten ist die gewöhnliche duale Paarung. Alle acht Außenpunkte liegen außerhalb E und in K. Der Zweierblock ist X; die drei Blätter sind B₁,B₂,B₃, ihre Λ-Geraden gehen durch X. Die beiden übrigen Λ-Geraden L₄,L₅ haben jeweils zwei eigene Einerblock-Enden; ihre Normalen heißen n₄,n₅. Es ist nicht vorausgesetzt, dass diese Geraden X geometrisch meiden, nur dass sie dort nicht markieren. Alle fünf Λ und H sind verschiedene Geraden. H hat Normale n=n_H, ν=n^[2] und meidet sämtliche Außenpunkte, insbesondere n(X)≠0. Schreibe ν_i=n_i^[2]. Der feste Operator T=T_out multipliziert Y_X mit a und alle drei Blattblöcke mit b (ED4, Schritt 2; dies sind T-Eigenwerte, nicht die eigenen Markierungsparameter); a,b≠0, a≠b. An den vier Einzelkanten-Enden hat T die jeweiligen skalaren EI-Werte. Die H-Bedingung aus ED4, Schritt 4, lautet

    Z=Σ_P K_P/n(P)=A⊗ν,    TZ=B⊗ν,
    A,B∈ker n,    A,B unabhängig.

**übernommen (Quelle)** — Dabei K_P=n_E(P)P⊗g_P, g_P∈G_P\{0}. Insbesondere Z_X≠0. ED4 fordert zusätzlich e₀(A)≠0, n_E(A)≠0, n_E(B)=0; diese weiteren Bedingungen werden für den folgenden Ausschluss nicht benötigt. Wegen der direkten Außenzerlegung sind Blockkomponenten eindeutig.

## 1. Teilfrage 1: Die Identität

**hergeleitet (Prosa)** — (EH1) Setze C=B+bA und U=(T+bI)Z=C⊗ν. **Charakteristik 2:** Das Plus löscht den b-Anteil. C ist nicht null und liegt in ker n, da A,B unabhängig sind. Jeder Blattanteil von U ist null, und U_X=(a+b)Z_X ist nichtnullig. Schreibe U_X=X⊗w, mit w∈G_X, w≠0 (der Faktor n_E(X) ist in w aufgenommen). Jede der beiden Einzelkanten L_i, i=4,5, trägt ihre beiden Außenrichtungen P⊗ν_i und Q⊗ν_i, die im ersten Faktor in ker n_i liegen. Diese Ebene ist T-invariant, da beide Endrichtungen EI-Eigenlinien sind. Also gilt die exakte Darstellung

    C⊗ν = X⊗w + V₄⊗ν₄ + V₅⊗ν₅,    V_i∈ker n_i.       (EH1)

**hergeleitet (Prosa)** — Ferner gilt ⟨X^[2],w⟩=0 wegen der Blockorthogonalität. Gemeinsame Bedingung: U ist die Differenz aus zwei Rang-eins-Tensoren mit *demselben* letzten Faktor; nicht ein frei gewählter Restvektor pro Kante. Das Auslöschen sämtlicher Blätter geschieht durch denselben Wert b und erhält die Linienbedingungen der beiden restlichen ersten Faktoren.

**hergeleitet (Prosa)** — (EH2) Setze W=⟨ν₄,ν₅⟩; dim W=2 wegen der verschiedenen Geraden und Frobeniusinjektivität. Projiziere EH1 im ersten Faktor modulo FX und im letzten Faktor modulo W. Die rechte Seite verschwindet. Da n(X)≠0 und 0≠C∈ker n, ist das Bild von C modulo FX nicht null. Das Tensorprodukt zweier nichtnulliger Vektoren ist nicht null. Daher liegt ν∈W. Die 3×3-Determinante der drei Normalen quadriert sich beim Frobeniusübergang (**Charakteristik 2**); also n∈⟨n₄,n₅⟩ auch über nichtperfekten Körpern. Weil H von L₄,L₅ verschieden ist, sind beide Koeffizienten der Normalenrelation nichtnullig. Durch Skalierung von n₄,n₅ (mit entsprechend inverser quadratischer Skalierung der V_i) darf man schreiben

    n=n₄+n₅,    ν=ν₄+ν₅.                                (EH2)

**hergeleitet (Prosa)** — Eine Projektion von EH1 nur im letzten Faktor modulo W zeigt nun w∈W. Schreibe w=c₄ν₄+c₅ν₅. Der Koeffizientenvergleich in den unabhängigen ν₄,ν₅ ergibt V_i=C+c_i X. Aus V_i∈ker n_i folgt n_i(C)=c_i n_i(X). Weil n(C)=0, gilt mit p=n₄(X), q=n₅(X)

    c₄p=c₅q,    p+q=n(X)≠0.                             (I)

**hergeleitet (Prosa)** — (EH3) Die Frobeniusorthogonalität von w zu X gibt dagegen

    c₄p²+c₅q²=0.                                        (II)

**hergeleitet (Prosa)** — **Charakteristik 2:** ⟨X^[2],n_i^[2]⟩=n_i(X)². Setze h=c₄p=c₅q. Dann lautet (II) h(p+q)=0. Da n(X)≠0, ist h=0. Also

    c₄p=c₅q=0.                                          (EH3)

**hergeleitet (Prosa)** — Falls beide Einzelkantengeraden X geometrisch meiden (p,q≠0), folgt c₄=c₅=0, also w=0. Das erzwingt U_X=0 und wegen a+b≠0 auch Z_X=0 und (TZ)_X=0. Genau dies widerspricht dem nichtnulligen X-Anteil in ED4. Es wurden weder die Blattpunkte als nichtkollinear vorausgesetzt noch die übrigen T-Werte als paarweise verschieden verwendet. Gemeinsame Bedingung: (I) und (II) beziehen sich auf *dieselben* Koeffizienten c_i des einen X-Blocks. Die erste Gleichung stammt aus der gemeinsamen H-Richtung im ersten Faktor, die zweite aus der tatsächlichen Blockorthogonalität im letzten Faktor. Diese Einsparungen sind nicht unabhängig.

**hergeleitet (Prosa)** — (EH4) Es bleibt geometrisch p=0 oder q=0; beides zugleich ist wegen p+q≠0 unmöglich. Sei p=0, q≠0. Benutze jetzt die beiden ursprünglichen Gleichungen Z=A⊗ν, TZ=B⊗ν, nicht bloß EH1. Kontrahiere jeweils den letzten Faktor mit X^[2]. Alle X- und Blattanteile verschwinden: am X wegen G_X⊆(X^[2])⊥, an jedem Blatt wegen der Normale seiner Zentrumskante durch X. Auch alle L₄-Anteile verschwinden, da p=0. Die einzigen verbleibenden Anteile kommen von L₅; ihr erster Faktor liegt in ker n₅, sowohl vor als auch nach T. Auf der linken Seite entstehen n(X)²A und n(X)²B, beide mit nichtnulligem Skalar. Daher A,B∈ker n₅. Zugleich liegen beide in ker n. Da H≠L₅, ist ker n∩ker n₅ eindimensional. Dies widerspricht ihrer Unabhängigkeit. Für q=0 gilt der symmetrische Schluss. **Charakteristik 2:** Frobeniuspaarung. Gemeinsame Bedingung: derselbe letzte Faktor ν und die T-invariante verbleibende Kantenebene; man kann nicht zwei verschiedene Schnittrichtungen auf H wählen.

**hergeleitet (Prosa)** — Damit schließt Teilfrage 1 für alle zulässigen projektiven Lagen der einen H. In der üblichen Lage p,q≠0 ist es exakt die von CC beobachtete verschwindende X-Komponente von u=TZ. Bei einer geometrischen Zusatzinzidenz der Einzelkante mit X scheitert stattdessen bereits die Unabhängigkeit der beiden Rahmenvektoren. Eine bloße Zählung unabhängiger Gleichungen konnte diese bedingte Tensoridentität nicht abbilden. Die Herleitung benötigt keine Aussage über die Dimension der von CC berechneten Räume G₁,U₁; insbesondere bleiben auch deren mögliche höhere Dimensionen nicht als Ausnahme übrig.

## 2. Teilfrage 2: Folgerung und Reichweite

**hergeleitet (Prosa)** — (EH5) Die beauftragte Minimallage von (5,4,1) entfällt konditional, da jede ihrer vier H einzeln die Voraussetzungen von EH1–EH4 erfüllen müsste. Keine gemeinsame Suche nach vier H, keine EP5-Differenzmatrix, keine Paarrelationsdimension und keine weiteren RE1-Bedingungen erforderlich. Insbesondere braucht dieser Ausschluss weder einen Rangtest für g noch eine Erweiterung von KK1. Die rechnerische Beobachtung wird nicht als mathematischer Eingang verwendet.

**hergeleitet (Prosa)** — Allgemeiner Sternträgerfilter (genaue hinreichende Hypothesen): Es genügen ein von H gemiedener äußerer Zweierblock X mit T_X=aI, nichtnulligem Z_X und a≠b, und eine Zerlegung der übrigen Anteile von Z in (i) Richtungen, auf denen T=bI gilt und deren letzte Faktoren X^[2] annihilieren, sowie (ii) Anteile in höchstens zwei von T erhaltenen Ebenen ker n_i⊗F n_i^[2] verschiedener Nicht-H-Geraden. Die Anteile in (i),(ii) sind außerhalb X getragen; es gibt keine zusätzliche unkontrollierte Restkomponente. Bei zwei Ebenen läuft EH1–EH4 unverändert, auch bei geometrischen Zusatzinzidenzen; bei höchstens einer Ebene genügt die Kontraktion mit X^[2] in Z und TZ: Sie liefert entweder null gegen n(X)²A≠0 oder A,B in derselben Schnittgeraden des ersten Faktorraums. Der Filter verlangt keine Anzahl von Blattblöcken und keine Kollinearität der Blätter. Er braucht nur die genannte gemeinsame Außenzerlegung und das eine Rahmenpaar A,B auf H.

**hergeleitet (Prosa)** — Anwendung innerhalb (5,4,1): Erfasst werden auch Außenlagen mit mehr als einem Zweierblock, sofern ein Zentrum X mindestens drei gute Λ-Kanten mit demselben Markierungsparameter am X besitzt, T_X=aI, und alle von X verschiedenen benötigten Blockrichtungen durch die Markierungen dieser Sternkanten und der höchstens zwei übrigen Λ aufgespannt werden. Die Sternkanten haben dann an ihren anderen Außenenden den gemeinsamen EI-Eigenwert b (EP2/EK4 wie in ED4); der volle X-Anteil wird getrennt, und die übrigen markierten Richtungen bilden die zwei invarianten Restebenen bzw. deren außerhalb X liegende Teile. Auch ein zweiter Zweierblock ist zulässig, wenn seine benötigten Richtungen so zerlegt werden können (etwa eine Sternrichtung und eine unabhängige übrige Λ-Richtung). Dies ist ein einheitliches Kriterium, keine Aufzählung oder ein Ausschluss sämtlicher solcher Graphen ohne Prüfung der Hypothesen. Ein unmarkierter isolierter Block mit nichtnulligem Z-Anteil, ein nichtnulliger unaufgespannter Zweierblockanteil, verschiedene Sternzielparameter oder k_X=0 sind nicht automatisch erfasst. Insbesondere wird die Lage mit vier Zentrumskanten und einem zusätzlichen unkontrollierten isolierten Einerblock nicht stillschweigend mit ausgeschlossen. Keine Aussage über andere Tripel.

**offen** — Unabhängige Gegenlesung erforderlich, insbesondere EH2 (Projektionsargument und Normalenskalierung), EH3 (gleichzeitige lineare und Frobeniusorthogonalität) sowie EH4 (Zusatzinzidenz). Die angegebenen Reichweiten außerhalb der Minimallage sind hinreichende Bedingungen, keine Vollständigkeitsbehauptung. Beide Teilfragen abgearbeitet, Abbruch am Ende des verlangten Ziels. Keine Feldsuche, keine Profilarbeit, keine andere Lage einzeln untersucht, keine Repository-Änderung und kein Statuswechsel.
