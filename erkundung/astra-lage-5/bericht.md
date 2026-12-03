Außerhalb der Stufen, ungeprüft, kein Status.

# Bericht zur Gegenlesung des zweiten Falls

## hergeleitet (Prosa) – Quellstand und Umfang

Repository `Justus42/matmul-rank-n2m`, Basis `main` bei `80ea7156de171c323526e37edc237db77bc314fb`. Der Zweig `codex/gegenlesung-ausnahmeblock` beginnt an diesem Commit. Die Gegenlesung behandelt den vorgegebenen Haushalt bei m=10 und 2≠0 im gemeinsamen generischen Rahmen. Die beiden Einwände betreffen C19 §5 und C20 §5. Unter den ausgewiesenen Übernahmen bleibt für dieses Tupel kein Zweig offen.

| Datei in `erkundung/astra-lage-5/` | Inhalt |
|---|---|
| `gegenlesung-m10-fall2.md` | 62 Abschnittsurteile zu C18 Teil A und C19–C21, Eingangsresultate mit Fundstellen, Kandidaten für Lean |
| `bericht.md` | Quellstand, Quellen, Befehle und Prüfsummen |

Die erste gelesene Repository-Anweisung war `CLAUDE.md`. Die Gegenrechnungen sind algebraisch im Text ausgeführt. Es gab keinen Rechenlauf mit einem Skript und keinen Fremdmodellaufruf. Die in den Primärtexten genannten Lesungen wurden nicht geöffnet. Die frühere eigene Richtungsrechnung lag auf dem gesonderten Zweig von PR 423 vor. Der neue PR setzt dessen Merge nicht voraus.

## hergeleitet (Prosa) – Gelesene Quellen und Kennzeichen

Die C-Kürzel entsprechen den Nummern der Dateien im folgenden SHA-256-Verzeichnis. Die vier Primärtexte sind C18 §0 und A1–A3, C19 §§0–7, C20 §§0–6 sowie C21 §§0–8. Zugezogene Grundlagen waren die Übergabe (Brent-Gruppen, T7/T8/T17, K1, D2*, P2, L1/L2 und L4–L6), C2 Q17/Q18 und der Verweis auf Q14, C3 R1/R3, C4 K35, C6 §§4.2–4.3, C8 FP3–FP5, C10 §§1 und 5, C11 §§1–3, C12 D1a/D1d, C13 A1–A2, C14 §4, C15 A1–A2 und B2, C16 (16.3)–(16.4), C17 §§4.1 und 5.1. Hinzu kommen `astra-lage-3/antwort.md` mit (2),(3),(4a),(4c), `astra-rangschranke/openrouter/antwort.md` mit der Unterraumfassung (Q) und `astra-lage-4/gegenlesen.md` mit dem Abschnitt „Fehlerkerne bei positivem Defekt“. Bei übernommenen Lemmata bezeichnet das Urteil den Abgleich von Aussage und Voraussetzungen sowie den angegebenen Rechenschritt.

```text
e30f5f9a24fd31c38e8963348d427d33ea1c3ef91ddf4ced02f79065053ed045  CLAUDE.md
4540e6bb5cd81e97adcf6ec465e9af1e120cfbb4bb6621443c25d44155ee2624  erkundung/steigung-150-31/uebergabe-chatgpt.md
52d8a1d3ecb34216c7340ca9224fb8efa53abec45bc454411e8778738f2ec4e3  erkundung/astra-lage-3/antwort.md
6d6cf3b17819abfd74b9a16251f2141e7958673442983356f8290afbc248457f  erkundung/astra-rangschranke/openrouter/antwort.md
f402b9814ef4cccd3e522381b9c1e7a0f89649c157127417a9d5841eb7f436aa  erkundung/steigung-150-31/quadratisch/chatgpt-2-606-125.md
1bd864e5820f69933f1dcabbbdbb49e1c928106500cb52a55145d95308abd919  erkundung/steigung-150-31/quadratisch/chatgpt-3-ausrichtung.md
1f2fac07a8dee61702d4c89adffae1601ac7777ef30ba06b49fa65472b990f07  erkundung/steigung-150-31/quadratisch/chatgpt-4-kette.md
31a54fd29a3fbb9e4d6bc0a0d9987d64f0c9cfe67198f5fc75e552dd3a8299b1  erkundung/steigung-150-31/quadratisch/chatgpt-6-m10.md
e91dd9bf5f0aacb0fd557dcda8d056a031bc6511060b84eeeaeaf6a8b0660c6f  erkundung/steigung-150-31/quadratisch/chatgpt-8-rangschranke.md
4838556c074cf618c28346903963ff7127dd851c2c443d54ca5d4f531da6673c  erkundung/steigung-150-31/quadratisch/chatgpt-10-m10-fall2-kopplung.md
6bacfdd72ecc273b0bbe772fb7f9eaada873e995cb451cf470cc2a91a070b8ba  erkundung/steigung-150-31/quadratisch/chatgpt-11-m10-starrheit.md
866d4f53428d3f99adbdf22afc83371f27f707d027ad2ea4cd709945126312a1  erkundung/steigung-150-31/quadratisch/chatgpt-12-d1-vier-luecken.md
022db3d73039041de092b06fb194981aa5f9cd1a3faae8f36a651f393fe376b7  erkundung/steigung-150-31/quadratisch/chatgpt-13-m16-m10-restfaelle.md
f15b34d484a7c813dcf9e72d22681ae5be0a3e6b6cde84e5fa7de4b7c11ed105  erkundung/steigung-150-31/quadratisch/chatgpt-14-m16-abschluss-m10-kopplung.md
03397b721701cc62fb41d747a08676b0f52e2e45a9f858c93c7e65e394164e6f  erkundung/steigung-150-31/quadratisch/chatgpt-15-m10-m11-fehlerkerne.md
f7b5630e0f4686f0532fbce7048d04df794c2fafbef391c84241be0ddcf21aa4  erkundung/steigung-150-31/quadratisch/chatgpt-16-m10-kubische-relation-y-transfer.md
5edd3a3f402d2ae09e14b35c3aacba61db21bc6ee3e1b293c8d8c275d93a424a  erkundung/steigung-150-31/quadratisch/chatgpt-17-m10-inzidenzen-richtungsabschluss.md
6b07f58fe79a3a123e71da15f099899ceabe73ca05a9d5d726fe36a093776fe0  erkundung/steigung-150-31/quadratisch/chatgpt-18-m10-korrektur-fehlerzweige-graph.md
964a4866b7d6ed8e54843b4a6b3111e8d33e5cd5669ec8d9e39409e81d3575e0  erkundung/steigung-150-31/quadratisch/chatgpt-19-m10-ausnahmeblock-kopplung.md
d53fbb3d9ee6c7c60c1a2d53199bad31fdda0c33d3fc054b1553a67da60fd9c0  erkundung/steigung-150-31/quadratisch/chatgpt-20-m10-fester-block-y-transfer.md
294e866a7a3b338277c7708f21f8fbe447ff53d1302bd3e2e68422427f111edf  erkundung/steigung-150-31/quadratisch/chatgpt-21-m10-bewegter-block-abschluss.md
```

Die folgenden drei Dateien betreffen den separaten Nachtrag oder den Vergleich mit der eigenen früheren Rechnung. Die Antigravity-Quelle (§§1.1–1.5) und C18 B1/(18.10) wurden für den Nachtrag zu PR 423 verwendet. Die beiden Dateien aus `astra-lage-4` sind dem PR-Kopf `d70b838def0d62b9245e68f4426285cc6ad306d9` entnommen.

```text
e12c63607fe0d150f6b49c4566833bb10fb253967eb504358a6cedad02ac88fa  erkundung/steigung-150-31/quadratisch/antigravity-char2-rang-neun.md
d0309de9b9f1d94c6419bb1d5be1bc6f8d6cf6ab7038f45bdfd70f957c6933cb  erkundung/astra-lage-4/bericht.md
d5920ab9cbb97f42c3ec30e3bae1a2ffd903e554d83f108c6fe7b7aff6f4505d  erkundung/astra-lage-4/gegenlesen.md
```

## hergeleitet (Prosa) – Befehle und Exitcodes

Aus dem Repository-Stamm. Die folgenden Befehle zum Abgleich der Quelle, der Lesebereiche und der Inhalts-SHA-256 hatten jeweils Exitcode 0. Die Umleitungen in den Lesebefehlen dienen der stillen Wiederholung nach der Lektüre.

```bash
git rev-parse HEAD
git merge-base --is-ancestor bb65a32 80ea715
git merge-base --is-ancestor 80ea715 d70b838
git diff --name-status d09dac6 d70b838 -- erkundung/astra-lage-4
git ls-remote origin refs/heads/main refs/heads/codex/astra-lage-gegenlesung
gh pr view 423 --repo Justus42/matmul-rank-n2m --json baseRefName,headRefName,headRefOid,state,title,url
sed -n '1,/^# Teil B/p' erkundung/steigung-150-31/quadratisch/chatgpt-18-* >/dev/null
cat erkundung/steigung-150-31/quadratisch/chatgpt-{19,20,21}-*.md >/dev/null
rg -n 'R1|R3|K35|Q17|Q18|FP3|FP4|FP5|A15.2|D1a' erkundung/steigung-150-31/quadratisch/chatgpt-{2,3,4,6,8,10,11,12,13,14,15}-*.md >/dev/null
rg -n 'L4|L5|D2\*|T17|T7|T8' erkundung/steigung-150-31/uebergabe-chatgpt.md >/dev/null
rg -n 'Rohraum|Rohkoeffizienten|16\.4|4c|tag\{Q\}' erkundung/steigung-150-31/quadratisch/chatgpt-{16,17}-*.md erkundung/astra-lage-3/antwort.md erkundung/astra-rangschranke/openrouter/antwort.md >/dev/null
sha256sum CLAUDE.md erkundung/steigung-150-31/uebergabe-chatgpt.md erkundung/astra-lage-3/antwort.md erkundung/astra-rangschranke/openrouter/antwort.md erkundung/steigung-150-31/quadratisch/chatgpt-{2,3,4,6,8,10,11,12,13,14,15,16,17,18,19,20,21}-*.md
sha256sum erkundung/astra-lage-5/gegenlesung-m10-fall2.md erkundung/steigung-150-31/quadratisch/antigravity-char2-rang-neun.md
git show d70b838:erkundung/astra-lage-4/bericht.md | sha256sum
git show d70b838:erkundung/astra-lage-4/gegenlesen.md | sha256sum
```

Der erste Befehl ergab vor dem Commit die oben genannte Basis. Der Pfadvergleich zum alten PR-Kopf ergab ausschließlich `M erkundung/astra-lage-4/bericht.md`. Der Merge von main auf den alten Zweig ist `8cb600ec88350ef53c7f0b28c438c89e89354e47`, sein Nachtragscommit ist `d70b838`.

Abschlusskontrollen am neuen Zweig, jeweils Exitcode 0. Die Zählung ergab 62 Abschnittszeilen. Der Pfadvergleich ergab die beiden oben aufgeführten neuen Dateien.

```bash
rg -c '^[-] \*\*C(18|19|20|21) ' erkundung/astra-lage-5/gegenlesung-m10-fall2.md
head -n 1 erkundung/astra-lage-5/{gegenlesung-m10-fall2,bericht}.md
git add -- erkundung/astra-lage-5/gegenlesung-m10-fall2.md erkundung/astra-lage-5/bericht.md
git diff --cached --check
git diff --cached --name-status origin/main
```

## hergeleitet (Prosa) – Prüfsummen der neuen Dateien

```text
041dab4d24137a43afa8956a75d8f8f8c70e2a5a86d935a455e91a6ca99de268  erkundung/astra-lage-5/gegenlesung-m10-fall2.md
```

Der Eigenhash ist SHA-256 über die Berichtsbytes ohne die mit „Eigenhash “ beginnende Zeile. Damit ist er im Bericht reproduzierbar. Die gewöhnliche SHA-256 des vollständigen Berichts steht in der PR-Beschreibung. Der folgende Befehl zur Berechnung des Eigenhashs hatte Exitcode 0.

```bash
sed '/^Eigenhash /d' erkundung/astra-lage-5/bericht.md | sha256sum
```

Eigenhash 07578a96cd048b75a425b335cdf9567e0dba9abc24a448ac1f3a775d6903ac1d
