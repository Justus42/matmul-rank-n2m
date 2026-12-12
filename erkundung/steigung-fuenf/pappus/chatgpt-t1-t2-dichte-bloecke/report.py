from check import pstr,vs,ids,COMMIT

def write_report(path,zz,alg):
 out=[]
 def w(s=''):out.append(s)
 w('Außerhalb der Stufen, ungeprüft, kein Status.')
 w('\n# T1/T2 – dichte Blöcke: lokale Codes und Stabilisatoralgebra\n')
 w('**Gerechnet:** T1 an allen sechs Zertifikaten; T2 zusätzlich am 133er-G2. Keine Beweisarbeit, kein Lean, keine Änderung im Repository.\n')
 w('Lesestand: [`'+COMMIT+'`](https://github.com/Justus42/matmul-rank-n2m/commit/'+COMMIT+'). Grundlage: `erkundung/steigung-fuenf/pappus/claude/fable-dichte-bloecke-codes.md`, §§2, 3, 7; Eckzeilen-Konvention aus `claude/fable-pappus-mechanismus.md`, §1. Alle sechs JSONs am festgelegten Commit vollständig über den GitHub-Connector gelesen. Die (2,2)-Terme wurden durch Rangrechnung in beiden Eingabefaktoren ausgewählt. Alle sind die ersten ℓ Produkte; nur diese wurden in die lokale Rechnung übertragen. Die Git-Blob-SHAs sind unten verzeichnet. Jeder übertragene Kernterm wurde mit einem separat auf den Quelldaten bestimmten FNV-1a-Fingerabdruck abgeglichen (kein kryptographischer Integritätstest); die ZIP enthält die Kerndaten und Fingerabdrücke. Keine neue Prüfung der Brent-Identitäten, da nicht beauftragt.\n')
 w('## 1. Zusammenfassung\n')
 w('| Zertifikat | ℓ | e | D | Σ codim N_c | codim M | Redundanz | Paarspalten Fehler / nichtleere Paare | Punkte außerhalb 𝔐 | dim W / U |')
 w('|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|')
 for z in zz:
  w(f"| {z['name']} | {z['ell']} | {z['e']} | {z['D']} | {z['C']} | {z['ell']-z['e']} | {z['red']} | {len(z['bad'])}/{len(z['pairs'])} | {len(z['outside'])} | {z['W']}/{z['U']} |")
 w('\n**Befund:** Die Prüfredundanz ergibt in allen sechs Fällen genau m; die allgemeine Paarbedingung N_c|_Γ + N_d|_Γ = K^Γ besteht überall. Die stärkere Spaltenbedingung scheitert ausschließlich am GF(3)-79er, der nicht in 𝔐 liegt. Beim GF(3)-74er und -79er ist der tatsächliche lokale Code an Kopplungspunkten größer als die Einschränkung von M. Dort darf die in 𝔐 formulierte Vorhersage nicht ungeprüft übertragen werden. Der binäre 79er liegt in 𝔐, hat aber mehrere verschiedene gefärbte Tripel auf derselben geometrischen Geraden; das ist für den Punktsatz relevant. Der 133er-G2 ist nach T2 in der getesteten Unterraumanordnung unzerlegbar (Stabilisatoralgebra nur Skalare).\n')
 w('## 2. Definitionen, Konventionen und Auswertung\n')
 w('Zu u=[g h], v=[ρ; s] nehmen wir die Eckpunkte g, h, g+h und Eckzeilen s, −ρ, ρ−s. Punkte sind je Farbe projektiv normiert (erste Nichtnullkoordinate 1); eine geometrische Gerade ist durch die entsprechend normierte Normale η=g×h identifiziert. Ein gefärbtes Tripel τ ist die geordnete Liste der drei Punkte. **Geometrische Gerade und gefärbtes Tripel sind nicht immer dasselbe.** Beide Zählungen werden getrennt ausgegeben. N_c ist der Nullraum der transponierten Eckzeilenmatrix am Punkt; M der Schnitt der Restriktionsbedingungen. A ist die durch RREF festgelegte Zeilenbasis von M, a_j ihre Spalte. W_τ=span(a_j:j∈τ). Für geometrische Geraden am Punkt wird über alle zugehörigen Tripel summiert. k=dim N_c, v=dim span(a_j:j∈Ω_c), δ=|Ω_c|−2k. Klasse 𝔐 genau dann, wenn k=v überall (Inklusion wird explizit geprüft).\n')
 w('B1(M) ist der Rang der a_j⊗η_j, mit Ziel 2v; B1(N) ist derselbe Rang mit den Spalten einer Basis des tatsächlichen N_c, Ziel 2k. Alle Paarprüfungen laufen über die nichtleeren Schnittmengen verschiedener Farben; leere Schnittmengen sind trivial. Die allgemeine Paarbedingung wird getrennt von der Spaltenversion gemessen. W- und U-Ränge sind direkt aus den Eckelementen und Q_j=g_j⊗ρ_j gemessen; alle sechs erfüllen Farbdirektheit, D=3ℓ−dim W, dim U=3m und dim W+ℓ=dim U. Kein Schluss über andere Verfahren.\n')
 w('Bei drei geometrischen Geraden wird T=W₁∩W₂∩W₃ durch Nullräume berechnet und K_ij als RREF-basiertes Komplement von T in W_i∩W_j gewählt. Geprüft wird, dass T und die drei K_ij direkt summieren und die drei W_i exakt rekonstruieren. Jede angegebene Basis ist in den Koordinaten von A. Bei zwei Geraden werden Gleichheit und δ=0 geprüft; bei vier oder mehr wird die gesamte Unterraumanordnung mit Basen, Normalen und Schnittdimensionen ausgegeben. Die gewählte Komplementbasis ist nicht kanonisch.\n')
 w('## 3. Einzelbefunde\n')
 for z in zz:
  f=z['f'];e=z['e'];ell=z['ell'];m=z['m'];pts=z['points'];name=z['name'];w(f'### {name}\n')
  w(f"Git-Blob `{z['sha']}`. GF({z['q']}), r={z['r']}, ℓ={ell}, e={e}, D={z['D']}, Farbränge {z['P']}, W={z['W']}, U={z['U']}, rechter Spannrang={z['R']}; δ gesamt={sum(a['delta'] for a in pts)}. Prüfredundanz {z['C']}−{ell-e}={z['red']}. Paarspalten: {len(z['pairs'])-len(z['bad'])}/{len(z['pairs'])} bestanden; allgemeine Paarbedingung: {len(z['pairs'])-len(z['bad_general'])}/{len(z['pairs'])}. Maximaler Paarumfang {max(len(j) for c,d,j,r in z['pairs'])}.\n")
  w('Gewichtsbasis A (Zeilen; Spalten in 1-basierter Produktreihenfolge):\n```text')
  for a in z['A']:w(' '.join(map(str,a)))
  w('```\n')
  w('In der Tabelle bezeichnet g/τ die Zahl geometrischer Geraden / gefärbter Tripel; a/r sind die Gruppengrößen/Ränge der Gewichtsspalten pro geometrischer Gerade in lexikographischer Normalenreihenfolge. B1: Rang(M)/Rang(N). K/T: tatsächliche Basen in derselben Geradenreihenfolge; `[]` bedeutet Nullraum.\n')
  w('| Punkt | Terme | k/v | δ | g/τ | a/r | B1 | K/T bzw. lokaler Typ |')
  w('|---|---|---:|---:|---:|---|---:|---|')
  for a in pts:
   ar=','.join(f'{len(jj)}/{len(S)}' for (_,jj),S in zip(a['gs'],a['ss']))
   detail=a['detail'].replace('True','ja').replace('False','nein')
   if a['d']==2:
    detail=f'W₁={vs(a["ss"][0])}; W₂={vs(a["ss"][1])}; gleich V: {a["ss"][0]==a["ss"][1]}; δ=0: {a["delta"]==0}'
   if a['d']==3:detail+=f'; δ=dim T: {a["delta"]==len(a["T"])}'
   if a['kv']!=a['k']:detail+='; **außerhalb 𝔐**'
   if not a['line_independent']:detail+='; **abhängige Spalten auf geometrischer Gerade**'
   w(f"| {pstr(a['c'])} | {ids(a['J'])} | {a['k']}/{a['kv']} | {a['delta']} | {a['d']}/{a['trips']} | {ar} | {a['b1']}/{a['bfull']} | {detail} |")
  w('\nGeraden und lokale Unterräume (jede Zeile gibt die Reihenfolge der W_i in der Tabelle an):\n')
  for a in pts:
   gs='; '.join(f"η={''.join(map(str,h))}: ({ids(jj)}) → {vs(S)}" for (h,jj),S in zip(a['gs'],a['ss']))
   w(f"- {pstr(a['c'])}: {gs}.")
  w('\nGefärbte Tripel an Punkten mit mindestens vier Tripeln (auch bei weniger als vier geometrischen Geraden):\n')
  for a in pts:
   if a['trips']>=4:
    w(f"- {pstr(a['c'])}: "+'; '.join(f"τ=({','.join(pstr(c) for c in t)}), η={''.join(map(str,h))}, Terme {ids(jj)}, Wτ={vs(S)}" for t,jj,S,h in a['colored'])+'.')
  if not any(a['trips']>=4 for a in pts):w('Keine.')
  w('\nBei genau drei gefärbten Tripeln: Kanten-/Triadenzerlegung (Tripel lexikographisch sortiert):\n')
  for a in pts:
   if a['colored_split'] is not None:
    ok,t,ks,T=a['colored_split'];w(f"- {pstr(a['c'])}: K12={vs(ks[0])}, K13={vs(ks[1])}, K23={vs(ks[2])}, T={vs(T)}; direkt={ok}, δ={a['delta']}, dim T={t}.")
  w('\nAbweichungen:\n')
  if not z['bad'] and not z['outside'] and not z['viol']:w('Keine Abweichung von den hier einschlägigen Vorhersagen.')
  for c,d,J,r in z['bad']:
   w(f"- Paar {pstr(c)}, {pstr(d)}: Terme {ids(J)}, Spalten {vs([z['cols'][j] for j in J])}, Rang {r} statt {len(J)}. Allgemeine Paarbedingung besteht.")
  for c in z['outside']:
   J,N=z['local'][c];w(f"- {pstr(c)}: Terme {ids(J)}; Basis N_c={vs(N)}; Basis M|_c={vs(f.basis([[a[j] for j in J] for a in z['A']],len(J)))}. Strikte Inklusion.")
  for a in pts:
   if a['ok'] is False:
    w(f"- {pstr(a['c'])}, Terme {ids(a['J'])}: k={a['k']}, v={a['kv']}, δ={a['delta']}; Geradenränge={a['dims']}, Spaltenanzahlen={[len(j) for h,j in a['gs']]}; "+(f"dim Dreifachschnitt={len(a['T'])}." if a['d']==3 else 'Zwei geometrische Geraden, δ ist nicht null.'))
  w()
 w('## 4. Einordnung der Abweichungen\n')
 w('**GF(3), 74 Produkte:** am Punkt 1:001 (Terme 4,5,6,12,13,14) ist k=3, v=2. Die drei W_i sind jeweils K² und haben Dreifachschnitt der Dimension 2, aber der tatsächliche δ ist 0. Die Kanten-/Triadenzerlegung selbst stimmt. Das ist eine Abweichung bei unbedingter Anwendung des Punktsatzes, kein Gegenbeispiel zur auf 𝔐 eingeschränkten Version.\n')
 w('**GF(3), 79 Produkte:** der Verbindungsterm 17 hat Gewichtsspalte 00. An 1:001 und 2:010 ist k=3 statt v=2. Das Paar (1:001,2:010) enthält 4,12,17 mit Rang 2; die zwei anderen Paare des Verbindungsterms haben Rang 0 bei Umfang 1. Die allgemeine Paarbedingung bleibt wahr. An 1:001 und 2:010 ergeben die drei geometrischen Geraden jeweils W_i=K², also dim Dreifachschnitt=2, aber δ=1. Die Geradenspalten sind nicht sämtlich unabhängig.\n')
 w('**GF(2), 79 Produkte:** Klasse 𝔐 gilt. An den drei Punkten der ersten Farbe liegen je vier gefärbte Tripel auf lediglich zwei geometrischen Geraden. Die Geraden tragen zusammen 6,5,6 Terme, jeweils mit Rängen 2 und 2; δ=2,1,2. Bei 1:010 zum Beispiel sind die zwei Gruppen {5,12,14} und {4,6,13} (siehe exakte Normalenliste oben); jede hat Rang 2 statt 3. Somit verletzt die geometrische Zusammenfassung die Voraussetzung „Spalten je Gerade unabhängig“. Für gefärbte Tripel sind die Spalten unabhängig; deren Normalen müssen aber nicht verschieden sein. Die pauschale Folgerung in Fables §3, jeder binäre Block in 𝔐 bestehe lokal nur aus Kanten und Triaden, trifft als Aussage über geometrische Geraden nicht auf diesen Kern zu. Der bedingte Punktsatz wird dadurch nicht widerlegt. Die lokalen Vier-Tripel-Typen und ihre Normalen sind oben vollständig aufgeführt.\n')
 w('## 5. T2 – G2 mit m=27 über GF(7)\n')
 z=zz[-1];w('W_τ in der oben ausgegebenen Gewichtsbasis (RREF-Basen):\n')
 w('| τ | Terme | dim | Basis Wτ |');w('|---|---|---:|---|')
 for t,jj in sorted(z['triples'].items()):
  W=z['WT'][t];w(f"| {', '.join(pstr(c) for c in t)} | {ids(jj)} | {len(W)} | {vs(W)} |")
 w('\nFür jedes a in einer Basis von Wτ und jedes b in einer Basis seines Annihilators wird die lineare Gleichung bᵀXa=0 in den 16 Matrixkoeffizienten aufgestellt. Rang des Systems 15, Nullraumdimension 1. Basis (zeilenweise Matrixkoeffizienten) ist I₄. Das Skript kontrolliert außerdem I₄ ∈ Algebra und multiplikative Abgeschlossenheit der Basisprodukte.\n')
 w(f"Vollständige Enumeration von {alg['count']} Elementen: genau {len(alg['idems'])} Idempotente, 0 und I₄. Kein nichttriviales Idempotent. Damit im Sinne des von Fable vorgegebenen T2-Kriteriums kein Zerfall dieser Unterraumanordnung, insbesondere keine verkleidete direkte Summe der beiden Blöcke m=13 und m=14. Keine Behauptung über andere Darstellungen oder andere Tensoralgorithmen.\n")
 w('## 6. Reproduktion und Abbruch\n')
 w('Python 3, nur Standardbibliothek. `check.py` enthält sämtliche Rang- und Nullraumrechnungen, `report.py` erzeugt diese Tabellen. `cores.txt` enthält die am Commit extrahierten Eingabefaktoren und Git-Blob-SHAs; `source-fnv.txt` die separat ermittelten Zeilenfingerabdrücke. `raw.txt` ist die unveränderte Konsolenausgabe. Optional `--json-dir PFAD` liest die sechs Originaldateien selbst, prüft die Git-Blob-SHAs und wählt die (2,2)-Terme durch Rang aus. Ohne Originaldateien sind alle beauftragten lokalen Rechnungen anhand des kompakten Eingangs reproduzierbar.\n')
 w('```sh\npython check.py --report nachgerechnet.md\n# alternativ mit den sechs Originaldateien:\npython check.py --json-dir /pfad/zu/pappus --report nachgerechnet.md\n```\n')
 w('Abbruch nach vollständigem T1 an allen sechs und unmittelbar anschließbarem T2. Die Entscheidung, sowohl geometrische Geraden als auch gefärbte Tripel auszugeben und die allgemeine Paarbedingung getrennt zu prüfen, wurde zur Klärung der Voraussetzungen getroffen. Kein neuer Beweis, kein Lean, keine Änderung im Repo.')
 path.write_text('\n'.join(out)+'\n')
