# Prüfer chatgpt-14-3-ueberschuss

Nur Python-Standardbibliothek; Aufruf aus beliebigem Arbeitsverzeichnis:
`PYTHONSAFEPATH=1 sh /Pfad/zum/Pruefer/run.sh`.

Lesestand: Justus42/matmul-rank-n2m, main Merge #2078,
[9d63b74e88052b69c11948dcf9531f844f3a6c16](https://github.com/Justus42/matmul-rank-n2m/tree/9d63b74e88052b69c11948dcf9531f844f3a6c16).
Die Auftragsdatei fehlt an der vorherigen main-Basis dfb89bbc08437533ff868b959ab0baf601c2899d.

Quellenkopien (Repo-Pfade und Git-Blob-Hashes; SHA256 zusätzlich in ref/source-sha256.txt).
Die Begleitberichte sind Eingänge, nicht neu vollständig gegengelesen.

- `CLAUDE.md` — `0db22c8d803adf2297f94fa62e7e200b58d1fb77`
- `erkundung/char2-allgemein/auftrag-chatgpt-14-3-ueberschuss.md` — `a4a04b3330781cc6d82a0045d9e5451c1b2c7b1e`
- `erkundung/moonshots/3213-fanokern/chatgpt-13-3-pi-drei.md` — `087a0dbe0025d6983487e91567134fbb4cc024aa`
- `erkundung/moonshots/3213-fanokern/chatgpt-13-3-pi-vier.md` — `806b287b71b1a79abd3fad80d64dc6ef038b5bfb`
- `erkundung/char2-allgemein/chatgpt-14-3-acht.md` — `52c868a3f01468ce1cc1b87b01102cb7a085478b`
- `erkundung/char2-allgemein/opus-14-3-acht.md` — `fdd8908158cdbfb75a86e29115bcd7a70ef3941d`
- `erkundung/char2-allgemein/opus-14-3-h3.md` — `0e542d959afae978541a3294d9c6aec3cf5e5f71`
- `erkundung/char2-allgemein/opus-14-3-kappa.md` — `6affa7ce0571010479bded6d27e0c786a28d5263`
- `erkundung/char2-allgemein/opus-14-3-normalen.md` — `10b3e18af2089aadf68676d05fb5ebb8ded74e59`
- `erkundung/char2-allgemein/opus-14-3-theta-zwei.md` — `b60cae88ce5e3a70101968d3644baa1c3d7cccf8`
- `erkundung/char2-allgemein/opus-14-3-theta.md` — `3ceb4c8cbac251b9d7430938364465f2931978ae`
- `erkundung/char2-allgemein/opus-gegenlesung-dot-143.md` — `87181623ac36374da95c40bec9132c04c4047c45`

Die Referenzausgaben betreffen nur endliche lokale Tests der Herleitung, keinen Volltest einer Tensorzerlegung. Die falsifizierte Voraussetzung f1 muss zu einem Fehler im Einzeltest führen; dieser wird im Gesamtlauf erwartet und kontrolliert.
