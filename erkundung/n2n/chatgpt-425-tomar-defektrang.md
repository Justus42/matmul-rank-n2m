# 425 über F₂: Tomars Defektrang schließt den Wang-Testkandidaten aus

Außerhalb der Stufen, ungeprüft, kein Status. Autor: ChatGPT Dot, 17.12.2026.

**Ergebnis (vollständiger Prosa-Beweisvorschlag):** Das im vorigen Wang-Pilot gefundene Profil von 32 Erstfaktoren kann nicht zum Tensor von (2×4)·(4×5) ergänzt werden. Der Widerspruch benutzt zwei Hyperebenen, ihren Schnitt und zwei Richtungen in F₂⁴. Es sind weder eine Suche nach Zweit- und Drittfaktoren noch die Wang-Zertifikate nötig, sobald das Profil gegeben ist. **Kein Ausschluss sämtlicher 32er.** Eingabe ist das konkrete Profil aus dem vorigen Wang-Pilot, kein neuer Repo-Stand; am Repo wurde nichts geändert.

## 1. Defekt null und die Gramgleichungen

Schreibe die Koeffizientenmatrizen eines angenommenen Algorithmus als A_t ∈ F₂^{2×4}, B_t ∈ F₂^{4×5}, C_t ∈ F₂^{5×2}, mit letzterer in der zyklischen Orientierung. Faktorisiere A_t = L_t R_tᵀ mit vollen Spaltenrängen r_t. Für Rang zwei wähle L_t = I₂ und die beiden transponierten Zeilen von A_t als Spalten von R_t. Für Rang eins schreibe L_t = l_t, R_t = v_t.

In der gesplitteten Abflachung von [Tomar, §4.1–4.2](https://arxiv.org/html/2610.11823v3#S4.SS2) sei P_{(i,pk),(j,qh)} = δ_{i,h}δ_{j,p}δ_{k,q}. Hier i,h laufen über 2, j,p über 4 und k,q über 5. P ist eine 40×40-Permutationsmatrix. Es gilt P=XYᵀ, X hat Spaltenblöcke L_t ⊗ vec(B_t), und Y hat Spaltenblöcke R_t ⊗ vec(C_t); die Indizes der Spaltenprodukte sind genau die Zeilen- bzw. Spaltenindizes von P. Bei 24 Rang-1- und acht Rang-2-Termen haben X und Y genau 40 Spalten. Beide sind damit invertierbar und

    R_tᵀ B_s C_t L_s = δ_ts I_{r_t}.                    (G)

Bei t≠s ist rechts die r_t×r_s-Nullmatrix. Dies ist die (t,s)-Blockform von YᵀP⁻¹X=I. Beweis der Blockform direkt durch Summation über die drei durch P gepaarten Indizes i,j,k. Der algebraische Schritt bis (G) braucht F₂ nicht; die Dreiteilung unten schon.

## 2. Drei Unterräume aus den drei linken Richtungen

Sei K der Spann der acht B_s der Rang-2-Terme, im 20-dimensionalen Raum der B-Matrizen. Sie sind unabhängig: andernfalls wären bereits die entsprechenden Spalten e₁ ⊗ vec(B_s) von X abhängig. Setze H=K^⊥ im dualen 20-dimensionalen Raum W=F₂⁴⊗F₂⁵, mit Paarung (v⊗w)(B)=vᵀBw. Dann dim H=12.

Die Rang-1-Terme teilen sich nach l_t=e₁,e₂,e₁+e₂ in drei Klassen, hier x,y,z. Sei I_i der Spann der zugehörigen B_s modulo K. Im Quotienten von X nach F₂²⊗K sind die verbleibenden Spalten weiterhin eine Basis. Daher ist jeder I_i von Dimension der Klassengröße, und I_x∩I_y∩I_z=0 (ein gemeinsamer Nichtnullvektor würde wegen e₁+e₂+(e₁+e₂)=0 eine Abhängigkeit liefern). Definiere V_i=I_i^⊥ in H. Es folgt H=V_x⊕V_y⊕V_z: die Summe ist ganz H wegen des trivialen Dreifachschnitts der Annihilatoren und ihre Dimensionen addieren sich zu 36−24=12. Im Profil sind die Klassengrößen (7,9,8), die Dimensionen der V_i also (5,3,4).

Für E≤F₂⁴ schreibe u_i(E)=dim(V_i∩(E⊗F₂⁵)). k_i(E) sei die Anzahl der Rang-1-Terme der Klasse i mit v_t∈E. Für einen solchen Term t der Klasse i mit anderen Klassen j,k liegen

    v_t ⊗ (C_t l_j) ∈ V_j∩(E⊗F₂⁵),
    v_t ⊗ (C_t l_k) ∈ V_k∩(E⊗F₂⁵).

Denn (G) annihiliert alle B_s der jeweiligen anderen Klasse und wegen L_s=I₂ auch K. Die beiden Vektoren hießen vorher zusammen v_t⊗vec(C_t) in Y; die Auswertung auf l_j,l_k ist eine invertierbare lineare Umordnung der beiden C_t-Spalten. Diese Paare sind also für alle betrachteten t derselben Klasse linear unabhängig. Damit

    u_j(E)+u_k(E) ≥ k_i(E).                                 (K_i)

Sei d(E) die Anzahl der Rang-2-Terme mit E∩col(R_t)≠0. Dann hat die Abbildung von E⊗F₂⁵ nach K* (Auswerten an den acht Basis-B_s) Rang mindestens d(E): Für jeden gezählten t wähle 0≠v=R_t a∈E und w=C_t l mit aᵀl=1. Nach (G) ist das Bild von v⊗w genau der t-te Einheitsvektor in K*. Die drei V_i liegen direkt in H, folglich

    u_x(E)+u_y(E)+u_z(E) ≤ 5 dim E − d(E).                   (B)

Dies sind notwendige, nicht hinreichende Bedingungen. Insbesondere wurde in d(E) jede berührte Ebene nur einmal gezählt, nicht mit der Schnittdimension.

## 3. Fünf Unterräume reichen

Vierbitzahlen kodieren Vektoren, Addition ist XOR. Setze E₁=ker(15·), E₂=ker(10·) (Paarung per Bitparität) und F=E₁∩E₂={0,5,10,15}. Die Zahlen aus dem festen Profil sind:

| E | (k_x,k_y,k_z) | d(E) | 5dim E−d(E) |
|---|---:|---:|---:|
| E₁ | (4,4,6) | 8 | 7 |
| E₂ | (6,3,4) | 8 | 7 |
| F | (3,1,3) | 5 | 5 |
| ⟨1⟩ | (1,1,1) | 2 | 3 |
| ⟨12⟩ | (1,1,1) | 1 | 4 |

1. Auf E₁ addieren sich die drei Ungleichungen (K_i) zu 2Σu≥14, auf E₂ zu 2Σu≥13. Wegen (B) ist in beiden Fällen Σu=7. Auf E₁ erzwingt das (u_x,u_y,u_z)=(3,3,1). Auf E₂ genügt daraus u_x(E₂)≤1 (nach K_x mit k_x=6).
2. u_y(E₁)=3=dim V_y, also V_y⊂E₁⊗F₂⁵. Da 1∉E₁, gilt u_y(⟨1⟩)=0. (K_z) an ⟨1⟩ gibt u_x(⟨1⟩)≥1.
3. Um auch u_y(⟨12⟩)=0 zu erhalten, brauchen wir u_y(E₂)=3. Das folgt wie folgt: ⟨1⟩⊂E₂, aber ⟨1⟩∩F=0. Weil u_x(E₂)≤1, erzwingt Schritt 2 bereits u_x(F)=0. Jetzt verlangt (K_z) auf F, dass u_y(F)≥3. Wegen dim V_y=3 folgt V_y⊂F⊗F₂⁵, also auch V_y⊂E₂⊗F₂⁵.
4. 12∉E₂, daher u_y(⟨12⟩)=0. (K_x) an ⟨12⟩ gibt u_z(⟨12⟩)≥1. Zugleich liegt 12 in E₁, aber nicht in F. Da u_z(E₁)=1, folgt u_z(F)=0.
5. Nun sagt (K_y) auf F: 0=u_x(F)+u_z(F)≥k_y(F)=1. Widerspruch.

Bei den Dimensionsschlüssen in 3 und 4 ist der Schnitt der beiden betrachteten Unterräume trivial, da (D⊗F₂⁵)∩(E⊗F₂⁵)=(D∩E)⊗F₂⁵.

## 4. Reproduktion der fünf Zählungen

Die unteren vier Bits sind Zeile 1, die oberen vier Zeile 2. Das folgende Skript benutzt nur die Python-Standardbibliothek.

```python
A = [128,255,5,224,15,51,73,31,1,102,65,192,10,146,32,170,
     96,11,112,48,230,80,85,235,14,12,166,136,16,17,204,218]
groups = [[],[],[]]
planes = []
for a in A:
    x,y = a & 15, a >> 4
    if y == 0: groups[0].append(x)
    elif x == 0: groups[1].append(y)
    elif x == y: groups[2].append(x)
    else: planes.append({x,y,x^y})
assert len(set(A)) == 32
assert tuple(map(len,groups)) == (7,9,8) and len(planes) == 8
E1 = {x for x in range(16) if (x & 15).bit_count()%2 == 0}
E2 = {x for x in range(16) if (x & 10).bit_count()%2 == 0}
assert 1 in E2-E1 and 12 in E1-E2
for E,expected in [(E1,((4,4,6),8,7)), (E2,((6,3,4),8,7)),
   (E1&E2,((3,1,3),5,5)), ({0,1},((1,1,1),2,3)), ({0,12},((1,1,1),1,4))]:
    k = tuple(sum(v in E for v in group) for group in groups)
    d = sum(bool(plane & E) for plane in planes)
    cap = 5*(len(E).bit_length()-1)-d
    assert (k,d,cap) == expected
    print(sorted(E), k,d,cap)
```

**Prüfstatus:** Python hat alle fünf Zählungen exakt reproduziert. Ein separat aufgesetzter direkter SAT-Versuch auf den vollen Gramgleichungen endete ohne Entscheidung und ist nicht Teil des Beweises. Keine unabhängige Gegenlese, kein Lean.

**Reichweite und nächster Schritt:** (K_i) und (B) sind ein neuer notwendiger Filter für 32er über F₂ mit genau acht Rang-2-Erstfaktoren. Für ein anderes Profil müssen k_i und d neu bestimmt werden. Bei mehr als acht Rang-2-Termen ist der Gramdefekt positiv; dann stehen in (G) gekoppelte Fehlerterme und dieser Beweis gilt nicht unverändert. Ein nächster enger Schritt wäre, den Filter auf andere Profile des Null-Defekt-Zweigs anzuwenden, bevor man eine vollständige Suche versucht. Auch über jeder Erweiterung von F₂ ist dieses konkrete Profil ausgeschlossen: die drei linken Richtungen bleiben dieselben und die fünf Schnitte sowie alle Inzidenzränge bleiben unter Skalarenweiterung erhalten. Das betrifft nur diese Erstfaktoren, nicht alle Profile über Erweiterungskörpern. Die binäre Rangfrage 32 oder 33 bleibt offen.
