Außerhalb der Stufen, ungeprüft, kein Status.

# Binäres \(\langle3,2,17\rangle\): Drei Fano-Kubiken schließen die Länge 83

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand [main, 6f1fc4d](https://github.com/Justus42/matmul-rank-n2m/commit/6f1fc4d0480382ea51a1a68cdbda6bcff53c87dc). Keine Repo-Änderung.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| \(3\dim W-\dim I\le \dim(S\cap F^\Omega)\le g+2d\). | Hergeleitet | Binäre linke Faktoren im übernommenen bewegten Rahmen. |
| M17a, M17b und M17c fallen **alle mit demselben Lemma**, ohne Hilfstupel. | Hergeleitet, Zählwerte nachgerechnet | Die drei über \(\mathbf F_2\) verbleibenden DIM-Profile der hypothetischen Länge 83. |
| **\(R_{\mathbf F_2}(\langle3,2,17\rangle)=84\).** | Hergeleitet aus dem Lemma, Opus' Profilfilter sowie B-040 und B-043 | Bedingt auf die übernommenen Rahmen- und Profil-Eingänge; der neue Prosabeweis wurde nicht unabhängig gegengelesen. |

Der Beweis ersetzt auch die längeren Vorläufe zu M17a und M17b. Der entscheidende Ort ist nicht erst \(HP_2\) als Raum mit kleinem \(L\), sondern seine Einbettung in \(S\): Die Fano-Kubiken liefern dort einen auf \(\Omega\) getragenen Unterraum, der zu groß ist.

## 1. Übernommene Eingänge

**Übernommen:**
- `erkundung/char2-allgemein/opus-m17-defekt.md`, §§1–3 und zugehörige `opus-m17-defekt/profile_m17.py`: Für Länge 83 bleiben in Charakteristik zwei nach den dort angegebenen Bedingungen nur M17a, M17b, M17c. Die hier benötigten \((g,d,s)\) sind \((0,1,2)\), \((0,1,3)\), \((1,1,4)\). Die Tupelzählung dient nur der Reproduktion, nicht dem neuen Ausschluss.
- `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md`, §0, (1), (3), (14): \(S=JP_1\); \(H=\{h\in J:a_1h,a_2h\in J\}\), \(W=\{h\in H:a_1h,a_2h\in H\}\), \(I=\{h\in W:a_1h,a_2h\in W\}\). Die Abbildung \(\Theta\) ist auf den linearen Syzygien injektiv, \(u_S=\dim(S\cap F^\Omega)\le d+q\) und \(q\le g+d\). Dabei ist \(F\) der bewegte Rahmenkörper, \(P_i\) die Auswertung homogener Formen vom Grad \(i\) im Chart \(a_0=1\), \(\Omega\) der Rang-zwei- und \(Y\) der Rang-eins-Träger.
- Dieselbe Datei (1), und `erkundung/char2-allgemein/chatgpt-m17a-normalentraeger.md` §§1–3: Der Operator \(\Theta\Delta\) ist bis auf Spaltenreihenfolge und Vorzeichen die Summe der drei Normalkomponenten mal den drei eingesetzten Vektoren. Die linken Spalten im bewegten Rahmen entstehen durch gemeinsame innere und äußere Basiswechsel und stellenspezifische Normierung aus den ursprünglichen linken Faktoren. Die Normalen sind auf \(Y\) null.
- `erkundung/stand.yml`: B-040 (`MatMulRank.rank_three_two_yang_plus_one`) gibt \(5R\ge24m+7\) ab \(m=12\). B-043 (`lean/MatMulRank/ChallengePappus.lean`, `upper_floor16`) gibt \(R\le5m-\lfloor m/16\rfloor\) über jedem Körper. Für \(m=17\) ist das \(83\le R\le84\).

## 2. Die Fano-Kubiken liefern den Normalenrang in \(S\cap F^\Omega\)

**Hergeleitet.** Für einen ursprünglichen binären linken Faktor seien \(\alpha,\beta\in\mathbf F_2^3\) seine zwei Spalten. Vor dem äußeren Rahmenwechsel können wir die erste bewegte Spalte projektiv als \(v=\alpha+\tau\beta\) schreiben, mit \(\tau\ne0,1\) generisch. Ihre normierte Fassung in den Rahmenkoordinaten ist \(a=Mv/\lambda(v)\) mit einer festen invertierbaren Matrix \(M\) und einer festen Linearform \(\lambda\), die auf den auftretenden \(v\) nicht verschwindet. Ein gemeinsamer Skalar vor \(v\) wird durch die Normierung absorbiert.

Setze für \((i,j)=(1,2),(2,0),(0,1)\)
\[
 F_{ij}(X)=X_iX_j(X_i+X_j).
\]
Diese drei Kubiken verschwinden auf \(Y\), denn dort ist \(v\) proportional zu einem binären Punkt. Auf allen Stellen gilt sogar
\[
 F_{ij}(v)=\tau(1+\tau)(\alpha_i\beta_j+\alpha_j\beta_i).
\tag{1}
\]
In der Tat ist \(v_i\) einer der vier Werte \(0,1,\tau,1+\tau\). Die drei Faktoren im Produkt sind die drei nichtnulligen Werte genau dann, wenn \((\alpha_i,\beta_i)\) und \((\alpha_j,\beta_j)\) verschieden und nichtnullig sind; andernfalls ist das Produkt null. Rechts steht genau derselbe Test. Nach Komposition mit \(M^{-1}\) und Auswertung bei \(a\) erhalten wir daher die drei Komponenten von \(\alpha\times\beta\) mit dem gemeinsamen, nirgends verschwindenden Stellenfaktor \(\tau(1+\tau)/\lambda(v)^3\). Die bewegte Normale \(a\times b\) entsteht aus \(\alpha\times\beta\) ebenfalls durch einen festen invertierbaren Wechsel und einen auf \(\Omega\) nichtnulligen Stellenfaktor: innerer Basiswechsel multipliziert die Zweierminoren mit der Determinante, äußerer Basiswechsel wirkt invertierbar auf den Zweierminoren, Normierung multipliziert sie stellenweise. Damit haben die drei Kubikenmultiplikatoren auf \(W^3\) gemeinsam genau den Rang von \(\Theta\Delta(W^3)\).

**Hergeleitet (die entscheidende Einbettung).** Aus den Definitionen folgt
\[
 WP_1\subset H,\qquad WP_2\subset HP_1\subset J,\qquad WP_3\subset JP_1=S.
\]
Also liegen alle \(W\)-Multiplikate der drei Kubiken in \(S\), und weil die Kubiken auf \(Y\) verschwinden, sogar in \(S\cap F^\Omega\). Der Kern von \(\Delta|_{W^3}\) besteht aus den Tripeln \((a_2z,-a_1z,z)\) mit \(z\in I\), bis auf die Vorzeichenkonvention. Denn die letzten beiden Zeilen geben die ersten beiden Komponenten aus \(z\) vor, und der Verbleib aller drei Komponenten in \(W\) ist genau \(z\in I\). Die Injektivität von \(\Theta\) auf den Syzygien liefert \(3s-w\) als Rang. Folglich
\[
 3s-w \ \le\ u_S\ \le\ d+q\ \le\ g+2d.
\tag{2}
\]
Keine Fehlerkanalrechnung und keine Schätzung von \(L\) geht in (2) ein.

## 3. Schluss und Reproduktion

**Hergeleitet.** Da \(I\subset W\), gilt \(3s-w\ge2s\). Für M17a, M17b und M17c wären nach (2) also \(4\le2,\ 6\le2,\ 8\le3\) nötig. Damit entfällt Länge 83. B-040 schließt kürzere Längen aus; B-043 liefert die 84er-Oberseite. Der Schluss gilt für binäre Faktoren und behauptet keinen Ausschluss für beliebige Faktoren in Charakteristik zwei.

**Nachgerechnet:** Der Schlussprüfer reproduziert 124, 72 und 3351 Opus-Tupel und testet (2) in jeder Zelle, mit dem schärferen Wert \(3s-w\) statt \(2s\). Er kontrolliert (1) über \(\mathbf F_4\) und \(\mathbf F_8\) auf insgesamt 512 Parameter-Paar-Kombinationen mit je drei Koeffizienten. Das ist eine Kontrolle der Identität, keine Suche nach Brent-Zerlegungen und kein Lean-Beweis.

**Anhang:** `chatgpt-m17-f2-abschluss-pruefer.zip` mit `schlusspruefer.py`, der übernommenen `profile_m17.py` und `schlussausgabe.txt`. Aufruf: `python3 schlusspruefer.py` (nur Standardbibliothek). Für die Gegenlese sind die gemeinsame Normalenskalierung in (1), die unmittelbare Einbettung \(WP_3\subset S\) und die Vollständigkeit des übernommenen DIM-Profilfilters die drei Prüfpunkte.
