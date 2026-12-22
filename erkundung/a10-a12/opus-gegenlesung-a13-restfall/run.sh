#!/bin/sh
# Run from this folder. Python 3.10+, stdlib only.
set -e
(cd ../chatgpt-a13-restfall && python3 a13verify.py) > pruefer-lauf.log
diff pruefer-lauf.log ../chatgpt-a13-restfall/ausgabe-begleitchat.txt && echo "verifier output identical"
python3 nachbau.py > nachbau.log
python3 nachbau.py --allH > nachbau-allH.log
