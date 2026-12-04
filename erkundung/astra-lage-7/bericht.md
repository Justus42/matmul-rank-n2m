Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zur Gegenlesung der Restprofile

Gelesen wurde die Herleitung für $(v,g,d,e,h_*,n,s)=(4,0,1,0,0,4,0)$ bei $m=11$ und $r=54$. Die [Gegenlesung](gegenlesung-m11-restprofile.md) enthält die Rechnung zu allen 24 Markierungen in A und 28 in B, die Abschnittstabelle und die Liste der nur gelesenen Eingänge. Der Einwand zu B Z. 211 betrifft die Begründung der Sättigung auf der Stufe von $J$. (24.1)–(24.5) tragen in der angegebenen Normierung.

## Quellstand und Verfahren

Gelesener Stand von `Justus42/matmul-rank-n2m` auf `main` war `9a04695825ea3234f801b37ccdcbf660c39c7bec`. Vor dem Commit wurde der Arbeitszweig per Fast-forward auf `8fd4d45e5ec9a6727ec2a8cf8a7f03aa5fb50588` nachgeführt. Der pfadbeschränkte Vergleich aller sechzehn Quellen ist leer. Auch die fünfzehn Eingänge von B stimmen byteweise mit dem von B genannten früheren Stand `87f96c227ac50aeef7ca4913247e01222a4d00e2` überein.

Die Lektüre erfolgte in einem separaten, auf die Positivliste beschränkten Checkout. A und B wurden vollständig gelesen, die übrigen Quellen stellenweise. A ist `sol-m11-zwei`, V ist `sol-m11`, Astra ist `astra-lage-3/antwort.md`, Ü ist `uebergabe-chatgpt.md`. C mit Nummer bezeichnet die gleich nummerierte Datei im Verzeichnis `quadratisch`, B ist C24. Das Verzeichnis aller vollständigen Pfade steht unten. Die angelieferten Texte sind die einzigen fachlichen Quellen. Die Rechnung erfolgte in Prosa ohne Fremdmodell. Die kleine Python-Rechnung zählt zusätzlich die Markierungen und kontrolliert die Dimensionen.

## Befehle und Exitcodes

Die folgenden Befehle lassen sich in Bash ausführen. Für die Wiedergabe ab dem Repository-Stamm fassen die Variablen nur die Pfade der Positivliste zusammen.

```bash
A=erkundung/sol-m11-zwei/herleitung.md
V=erkundung/sol-m11/herleitung.md
Astra=erkundung/astra-lage-3/antwort.md
Ue=erkundung/steigung-150-31/uebergabe-chatgpt.md
Q=erkundung/steigung-150-31/quadratisch
B=$Q/chatgpt-24-m11-restprofile.md
Eingaenge=("$A" "$V" "$Astra" "$Ue" "$Q"/chatgpt-{2,3,4,6,10,12,14,15,19,20,21}-*.md)
Ziel=erkundung/astra-lage-7
```

| Befehl | Exitcode | Ergebnis |
|---|---:|---|
| `git ls-remote https://github.com/Justus42/matmul-rank-n2m.git refs/heads/main` | 0 | Quellstand beim ersten Abruf wie oben |
| `git clone --quiet --single-branch --branch main --no-checkout https://github.com/Justus42/matmul-rank-n2m.git work/repo` | 0 | Separate Arbeitskopie |
| `git sparse-checkout init --no-cone` und nachstehende Pfadauswahl | 0 je Befehl | Nur die Positivliste und der Zielordner |
| `git switch -c gegenlesung-restprofile-prosa origin/main` | 0 | Eigener Zweig |
| `nl -ba "$A"` und `nl -ba "$B"` | 0 je Befehl | Beide Zieltexte mit Zeilennummern |
| `rg -n 'hergeleitet \(Prosa\)' "$A" "$B"` | 0 | Zeilenliste, unten wiedergegeben |
| `git fetch --quiet origin main` und `git merge --ff-only --quiet origin/main` | 0 je Befehl | Arbeitsbasis vor Ablage nachgeführt |
| `git diff --exit-code 9a04695825ea3234f801b37ccdcbf660c39c7bec 8fd4d45e5ec9a6727ec2a8cf8a7f03aa5fb50588 -- "${Eingaenge[@]}" "$B"` | 0 | Alle gelesenen Quelldateien unverändert |
| `git diff --exit-code 87f96c227ac50aeef7ca4913247e01222a4d00e2 8fd4d45e5ec9a6727ec2a8cf8a7f03aa5fb50588 -- "${Eingaenge[@]}"` | 0 | Vergleich mit dem von B angegebenen Quellstand |
| `timeout 30m python3 -I -B ../zahlen-und-marken.py` | 0 | Markierungen und Dimensionsrechnung wie unten |
| `sha256sum "${Eingaenge[@]}" "$B" "$Ziel/gegenlesung-m11-restprofile.md"` | 0 | SHA-256 unten |
| `git diff --cached --check` und `git diff --cached --name-status` | 0 je Befehl | Genau die beiden neuen Markdown-Dateien im Zielordner |

Die Pfadauswahl beim Aufbau der Arbeitskopie lautete

```bash
git sparse-checkout set --no-cone \
  '/erkundung/sol-m11-zwei/herleitung.md' '/erkundung/sol-m11/herleitung.md' \
  '/erkundung/astra-lage-3/antwort.md' '/erkundung/steigung-150-31/uebergabe-chatgpt.md' \
  /erkundung/steigung-150-31/quadratisch/chatgpt-{2,3,4,6,10,12,14,15,19,20,21,24}'-*.md' \
  '/erkundung/astra-lage-7/'
```

Für die Fundstellen wurden nummerierte Ausschnitte mit `nl -ba`, `sed -n` und `rg -n` auf den ausgewählten Pfaden gelesen. Ein Zwischenvergleich der neuen Gegenlesung mit `git diff --no-index --check /dev/null` und dem Dateipfad gab Exitcode 1 ohne Meldung (Datei hinzugefügt). Ein Aufruf von `rg -c` aus dem übergeordneten Arbeitsverzeichnis gab Exitcode 2 wegen fehlender relativer Pfade. Derselbe Aufruf im Repository gab Exitcode 0 und die Zählungen 24 und 28.

Der erste Aufruf von `git push -u origin gegenlesung-restprofile-prosa` endete mit Exitcode 1 (GH007, E-Mail-Schutz). Für den noch lokalen Commit wurde mit `git -c user.email=304442644+Justus42@users.noreply.github.com commit --amend --no-edit --reset-author` die GitHub-Noreply-Adresse des verbundenen Kontos verwendet.

## Kleine Kontrollrechnung

Das temporäre Skript lag außerhalb des Repositorys. Sein SHA-256 ist `ce5304e2f86d386afefcc10089f102cfef9e3ef0a9dace5fdd8f76ea1d6a7eed`. Der vollständige Inhalt folgt.

```python
from math import comb
from pathlib import Path

quellen = [
    ("A", Path("erkundung/sol-m11-zwei/herleitung.md"), 24),
    ("B", Path("erkundung/steigung-150-31/quadratisch/chatgpt-24-m11-restprofile.md"), 28),
]
for name, datei, anzahl in quellen:
    zeilen = [i for i, z in enumerate(datei.read_text().splitlines(), 1)
              if "hergeleitet (Prosa)" in z]
    assert len(zeilen) == anzahl
    print(name, *zeilen)

m, r, n, s, g, d = 11, 54, 4, 0, 0, 1
k = r - 3*m
z = 3*m - (k-g)
k2 = k + z + d
assert (k, z, k2) == (21, 12, 34)
assert 3*n-s == z and 3*m-n == 3*k-k2 == 29
for rho in (1, 2):
    nullitaeten = [n*comb(j+2, 2) + (rho-1)*comb(j+1, 2) - ziel
                   for j, ziel in [(2, k), (3, k2)]]
    assert nullitaeten == [3*rho, 6*rho]
    print(rho, *nullitaeten)
```

Die Ausgabe enthält die Anfangszeilen aller Prosamarkierungen und die beiden Zeilen $(\rho,\dim\ker_2,\dim\ker_3)$.

```text
A 11 13 21 23 29 35 39 41 43 45 47 55 57 59 61 63 65 69 71 73 75 79 81 83
B 9 31 35 45 49 59 70 78 82 92 104 120 126 139 153 164 171 173 196 198 202 213 219 231 251 261 269 270
1 3 6
2 6 12
```

## SHA-256

Die Werte beziehen sich auf die vollständigen Dateibytes. Der SHA-256 dieses Berichts selbst steht in der PR-Beschreibung.

```text
8aa0b4db1f2a07bd51d81df246a5776bbf36da68cc112244c2b137e24ad3d770  erkundung/sol-m11-zwei/herleitung.md
ba8aacebce5c20dca89c1160dff5eaef8b871b411181e26021a623e6f0ddf92d  erkundung/sol-m11/herleitung.md
52d8a1d3ecb34216c7340ca9224fb8efa53abec45bc454411e8778738f2ec4e3  erkundung/astra-lage-3/antwort.md
4540e6bb5cd81e97adcf6ec465e9af1e120cfbb4bb6621443c25d44155ee2624  erkundung/steigung-150-31/uebergabe-chatgpt.md
f402b9814ef4cccd3e522381b9c1e7a0f89649c157127417a9d5841eb7f436aa  erkundung/steigung-150-31/quadratisch/chatgpt-2-606-125.md
1bd864e5820f69933f1dcabbbdbb49e1c928106500cb52a55145d95308abd919  erkundung/steigung-150-31/quadratisch/chatgpt-3-ausrichtung.md
1f2fac07a8dee61702d4c89adffae1601ac7777ef30ba06b49fa65472b990f07  erkundung/steigung-150-31/quadratisch/chatgpt-4-kette.md
31a54fd29a3fbb9e4d6bc0a0d9987d64f0c9cfe67198f5fc75e552dd3a8299b1  erkundung/steigung-150-31/quadratisch/chatgpt-6-m10.md
4838556c074cf618c28346903963ff7127dd851c2c443d54ca5d4f531da6673c  erkundung/steigung-150-31/quadratisch/chatgpt-10-m10-fall2-kopplung.md
866d4f53428d3f99adbdf22afc83371f27f707d027ad2ea4cd709945126312a1  erkundung/steigung-150-31/quadratisch/chatgpt-12-d1-vier-luecken.md
f15b34d484a7c813dcf9e72d22681ae5be0a3e6b6cde84e5fa7de4b7c11ed105  erkundung/steigung-150-31/quadratisch/chatgpt-14-m16-abschluss-m10-kopplung.md
03397b721701cc62fb41d747a08676b0f52e2e45a9f858c93c7e65e394164e6f  erkundung/steigung-150-31/quadratisch/chatgpt-15-m10-m11-fehlerkerne.md
964a4866b7d6ed8e54843b4a6b3111e8d33e5cd5669ec8d9e39409e81d3575e0  erkundung/steigung-150-31/quadratisch/chatgpt-19-m10-ausnahmeblock-kopplung.md
d53fbb3d9ee6c7c60c1a2d53199bad31fdda0c33d3fc054b1553a67da60fd9c0  erkundung/steigung-150-31/quadratisch/chatgpt-20-m10-fester-block-y-transfer.md
294e866a7a3b338277c7708f21f8fbe447ff53d1302bd3e2e68422427f111edf  erkundung/steigung-150-31/quadratisch/chatgpt-21-m10-bewegter-block-abschluss.md
9c82d24b6d260df11f05bf55320f841a5edf29ed507c32788e8d6cb6d8106ba3  erkundung/steigung-150-31/quadratisch/chatgpt-24-m11-restprofile.md
1d5acd343d1aa94f33b69684362083896ec8316afeed14067a5adbbad288300f  erkundung/astra-lage-7/gegenlesung-m11-restprofile.md
```
