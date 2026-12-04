Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zur Blockrechnung

**übernommen (Quelle)** — Die Ausgangsdaten zum Tupel $(4,0,1,0,0,4,0)$ bei $m=11$ und Länge $54$ stammen aus C15 B3. Die Blockformeln (1)–(8) werden aus der vorherigen Herleitung übernommen und mit den Voraussetzungen dieses Tupels nachgerechnet. Die Fundstellen für die Projektion, die konstante und die bewegte Rohnormale, den Richtungsabschluss und die quadratischen Zeugen stehen jeweils am betreffenden Absatz der Herleitung. [C15 B3 und A1](../steigung-150-31/quadratisch/chatgpt-15-m10-m11-fehlerkerne.md) · [Blockvorlage](../sol-m11/herleitung.md) · [Herleitung](herleitung.md)

**hergeleitet (Prosa)** — Beide Nullzweige entfallen. Im festen Block liefert die spezielle konstante Richtung $\mu$ den Abschluss $D_{a_\mu}(H)=0$. Zusammen mit der Koszul-Sättigung und dem Fehlerbild schränkt dies auf $t_\lambda=1$ ein. Im bewegten Block tragen (5)–(8). Die Alternative $u_\mu(H)=0$ widerspricht dem positiven Gesamtrang. In den verbleibenden Blockzweigen hat der generische Fehler auf $H$ Rang eins, $\psi$ verschwindet auf dem gemeinsamen Fehlerkern und $\rho\in\{1,2\}$. Zum Ausschluss der Nullzweige wird für $\rho\le2$ die kubische Relationsbeschreibung verwendet, die affine lineare Annullatoren in $K'$ auch in speziellen Richtungen ausschließt. [Herleitung](herleitung.md)

**offen** — Es verbleiben die vier Profile $(R,t_{\rm all},t_\lambda,\varepsilon_H,\rho)=(1,1,t_\lambda,1,\rho)$ mit $t_\lambda\in\{0,1\}$ und $\rho\in\{1,2\}$. Bei $t_\lambda=0$ bleibt nur die bewegte Rohnormale, bei $t_\lambda=1$ bleiben beide Arten. Die fehlenden Aussagen sind in der Resttabelle angegeben. Die neuen algebraischen Schritte liegen als Prosa vor und warten auf eine unabhängige Lesung. [Herleitung, „Verbleibende Zweige“](herleitung.md#verbleibende-zweige)

## Quellstand und Befehle

**hergeleitet (Prosa)** — Der Quellstand ist der Commit 3e676ffd3979c2ef8fadf0ae2c52b671e7cf01e7 auf main. Die Nachrechnung erfolgte im laufenden Auftrag anhand der Repository-Quellen. Der Python-Lauf prüfte Dateiformat und Verweise mit der Standardbibliothek und endete innerhalb einer Sekunde. Die algebraischen Folgerungen stammen aus der Prosarechnung.

| Marke | Befehl | Exitcode |
| --- | --- | ---: |
| **hergeleitet (Prosa)** | git ls-remote https://github.com/Justus42/matmul-rank-n2m.git refs/heads/main | 0 |
| **hergeleitet (Prosa)** | git clone https://github.com/Justus42/matmul-rank-n2m.git /workspace/matmul-rank-n2m (Standardnetz, Proxy-Verbindung fehlgeschlagen) | 128 |
| **hergeleitet (Prosa)** | git clone --branch main https://github.com/Justus42/matmul-rank-n2m.git /workspace/matmul-rank-n2m (mit Netzwerkfreigabe für den Befehl) | 0 |
| **hergeleitet (Prosa)** | git rev-parse HEAD | 0 |
| **hergeleitet (Prosa)** | git switch -c codex/blockrechnung-ohne-kette | 0 |
| **hergeleitet (Prosa)** | git diff --cached --check | 0 |
| **hergeleitet (Prosa)** | git diff --cached --name-status | 0 |
| **hergeleitet (Prosa)** | python3 -I -B - mit dem untenstehenden Inhalt | 0 |
| **hergeleitet (Prosa)** | sha256sum erkundung/sol-m11-zwei/herleitung.md erkundung/sol-m11/herleitung.md erkundung/steigung-150-31/quadratisch/chatgpt-15-m10-m11-fehlerkerne.md | 0 |
| **hergeleitet (Prosa)** | sha256sum erkundung/sol-m11-zwei/herleitung.md erkundung/sol-m11-zwei/bericht.md | 0 |

**hergeleitet (Prosa)** — Der vorgemerkte Diff enthält genau zwei Hinzufügungen, herleitung.md und bericht.md im beauftragten Ordner. Der folgende Aufruf prüft die Pflichtzeile, die Absatzmarken, die Spaltenzahl der Tabellen und die lokalen Markdown-Verweise.

```sh
python3 -I -B - <<'PY'
from pathlib import Path
import re
import subprocess

folder = Path("erkundung/sol-m11-zwei")
files = tuple(folder / name for name in ("herleitung.md", "bericht.md"))
expected = {f"A\t{path.as_posix()}" for path in files}
diff = subprocess.check_output(
    ["git", "diff", "--cached", "--name-status"], text=True
)
assert set(diff.splitlines()) == expected, diff
prefixes = ("**hergeleitet (Prosa)**", "**übernommen (Quelle)**", "**offen**")
for path in files:
    data = path.read_text(encoding="utf-8")
    first, body = data.split("\n", 1)
    assert first == "Außerhalb der Stufen, ungeprüft, kein Status.", path
    prose = re.sub(r"```.*?^```\s*$", "", body, flags=re.M | re.S)
    prose = re.sub(r"^\$\$.*?^\$\$[ \t]*$", "FORMEL", prose, flags=re.M | re.S)
    for paragraph in re.split(r"\n\s*\n", prose.strip()):
        assert paragraph.startswith(("#", "|", *prefixes)), (path, paragraph)
    for row in (line for line in prose.splitlines() if line.startswith("|")):
        assert row.count("|") == 4, (path, row)
        assert row.startswith(("| Marke ", "| --- ", *(f"| {p}" for p in prefixes))), row
    for target in re.findall(r"\]\(([^)\s]+\.md)(?:#[^)]*)?\)", prose):
        assert (path.parent / target).is_file(), (path, target)
    assert not re.search(r"\b(?:be" "wiesen|ge" "löst)\b", data, re.I), path
print("Zwei Hinzufügungen, Pflichtzeilen, Absatzmarken, Tabellen und Verweise geprüft.")
PY
```

## SHA-256

| Marke | Datei | SHA-256 |
| --- | --- | --- |
| **hergeleitet (Prosa)** | herleitung.md in diesem Ordner | 8aa0b4db1f2a07bd51d81df246a5776bbf36da68cc112244c2b137e24ad3d770 |
| **hergeleitet (Prosa)** | erkundung/sol-m11/herleitung.md | ba8aacebce5c20dca89c1160dff5eaef8b871b411181e26021a623e6f0ddf92d |
| **hergeleitet (Prosa)** | erkundung/steigung-150-31/quadratisch/chatgpt-15-m10-m11-fehlerkerne.md | 03397b721701cc62fb41d747a08676b0f52e2e45a9f858c93c7e65e394164e6f |

**hergeleitet (Prosa)** — Die SHA-256 des vollständigen Berichts steht zusammen mit der SHA-256 der Herleitung in der PR-Beschreibung.
