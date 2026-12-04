Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zur kubischen Restrelation

**hergeleitet (Prosa)** — Gelesener Stand von `Justus42/matmul-rank-n2m` auf `main` ist `f4781c01d89ce85896d92c91960d7cde5f200587`. Der eigene Zweig heißt `kubische-relation-quotient`. Die [Herleitung](m10-fall1.md) benutzt das lineare Büschel auf dem konstanten Raum $C_J$ und den rechten Eingaberaum des Matrixprodukts. Der Teilausschluss zählt Rohsteigungen über alle Y-Fasern hinweg. Die Prosa-Rechnung erfolgte ohne Fremdmodell.

**übernommen (Quelle)** — Die Lektüre beschränkte sich auf C13 B1–B2, C16 §§1–3, C17 §§2–5, C22 §§0, 1, 2, C23 §§0–4, C24 §1, C27 §3, C28 §§1–3 und die Brent- und Rohrahmenidentitäten der Übergabe §§1, 5.1. Die vollständigen Dateinamen und SHA-256-Werte stehen unten. Für die verwendeten Graphidentitäten sind C17 (17.8)–(17.9) und C22 (22.11)–(22.12) maßgeblich. [C17 §5](../steigung-150-31/quadratisch/chatgpt-17-m10-inzidenzen-richtungsabschluss.md) · [C22 §1.4](../steigung-150-31/quadratisch/chatgpt-22-m10-fall1-haushalte.md)

**hergeleitet (Prosa)** — Abruf und Aufbau der separaten Arbeitskopie erfolgten mit folgenden Befehlen, jeweils Exitcode 0. Das Arbeitsverzeichnis für die Befehle nach dem Klonen war `work/fall`.
```bash
git ls-remote https://github.com/Justus42/matmul-rank-n2m.git refs/heads/main
git clone --quiet --single-branch --branch main --no-checkout https://github.com/Justus42/matmul-rank-n2m.git work/fall
git sparse-checkout init --no-cone
git sparse-checkout set --no-cone /erkundung/steigung-150-31/quadratisch/chatgpt-{13,16,17,22,23,24,27,28}'-*.md' '/erkundung/steigung-150-31/uebergabe-chatgpt.md' '/erkundung/sol-m11/herleitung.md'
git switch -c kubische-relation-quotient origin/main
git rev-parse HEAD
git sparse-checkout add '/erkundung/astra-lage-8/m10-fall1.md' '/erkundung/astra-lage-8/bericht.md'
```

**hergeleitet (Prosa)** — Die Fundstellen wurden mit `rg -n`, `nl -ba`, `sed -n` und `cat` auf den ausgewählten Quellen gelesen. Beim Hinzufügen des Zielordners gab der erste Aufruf von `git sparse-checkout add --no-cone` Exitcode 129. Der Unterbefehl übernimmt den bereits eingestellten Modus. Der letzte Befehl oben ist die verwendete Fassung.

**hergeleitet (Prosa)** — Die unabhängige Zahlenkontrolle enumeriert alle ungeordneten Partitionen von 38 und wendet nur die hergeleitete Ganzzahlbedingung an. Der Aufruf `timeout 30m python3 -I -B ../rohsteigungen.py` hatte Exitcode 0. Die Ausgabe in der Reihenfolge $t$, Summe der Kerndimensionen, überzählige Stellen, größte Gruppenzahl war `8 12 2 14` und `9 11 5 16`. Das temporäre Skript außerhalb des Repositorys lautete
```python
def partitionen(rest, kleinster=1):
    if rest == 0:
        yield ()
    for n in range(kleinster, rest + 1):
        for folge in partitionen(rest - n, n):
            yield (n,) + folge

listen = list(partitionen(38))
for t in (8, 9):
    maximum = max(len(p) for p in listen if sum(n // 3 for n in p) >= 20 - t)
    print(t, 20 - t, 38 - 3 * (20 - t), maximum)
    assert maximum == {8: 14, 9: 16}[t]
```

**hergeleitet (Prosa)** — Für die SHA-256-Werte diente der folgende Befehl (Exitcode 0). Der Hash des Berichts selbst steht in der PR-Beschreibung.
```bash
sha256sum ../rohsteigungen.py erkundung/astra-lage-8/m10-fall1.md \
  erkundung/steigung-150-31/uebergabe-chatgpt.md \
  erkundung/steigung-150-31/quadratisch/chatgpt-{13,16,17,22,23,24,27,28}-*.md
```

**hergeleitet (Prosa)** — Die Ausgabe lautet
```text
9105559a92c1ff40ab41cd9d448a9ada566f257560c9486487e253393c987de5  ../rohsteigungen.py
3668a7d9550bd25039192518fce37d8eb6f73adc4b81b3e8bd7ad5c05958d224  erkundung/astra-lage-8/m10-fall1.md
4540e6bb5cd81e97adcf6ec465e9af1e120cfbb4bb6621443c25d44155ee2624  erkundung/steigung-150-31/uebergabe-chatgpt.md
022db3d73039041de092b06fb194981aa5f9cd1a3faae8f36a651f393fe376b7  erkundung/steigung-150-31/quadratisch/chatgpt-13-m16-m10-restfaelle.md
f7b5630e0f4686f0532fbce7048d04df794c2fafbef391c84241be0ddcf21aa4  erkundung/steigung-150-31/quadratisch/chatgpt-16-m10-kubische-relation-y-transfer.md
5edd3a3f402d2ae09e14b35c3aacba61db21bc6ee3e1b293c8d8c275d93a424a  erkundung/steigung-150-31/quadratisch/chatgpt-17-m10-inzidenzen-richtungsabschluss.md
c89c498cfc9bf14ee4103cfcc52671c9e0b6329591e06e7216ea43ddc5196a92  erkundung/steigung-150-31/quadratisch/chatgpt-22-m10-fall1-haushalte.md
81dbf99140fa91e8c4afbac4f4175bc8640ee5b00ae102b4ef8a6784c6ad493a  erkundung/steigung-150-31/quadratisch/chatgpt-23-m10-fall1-zweidimensionale-fasern.md
9c82d24b6d260df11f05bf55320f841a5edf29ed507c32788e8d6cb6d8106ba3  erkundung/steigung-150-31/quadratisch/chatgpt-24-m11-restprofile.md
f0fb7edb9ef279a9503d3c1f41e798ddd2f4eac00e8c99f9539dace6f3a17b69  erkundung/steigung-150-31/quadratisch/chatgpt-27-m11-profil-rho-zwei.md
77fb991fa8ab10b85ed3a03a12212cfa34af220a5261237e132d7cb82ef40e5c  erkundung/steigung-150-31/quadratisch/chatgpt-28-m11-lift-und-rangabfall.md
```

**hergeleitet (Prosa)** — `git diff --cached --check` und `git diff --cached --name-status` hatten Exitcode 0. Der Diff enthält die beiden neuen Markdown-Dateien in diesem Ordner.
