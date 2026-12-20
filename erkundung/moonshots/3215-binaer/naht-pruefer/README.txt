Eingaben s0/s2/s3/s4/s5.json aus erkundung/moonshots/3215-binaer/pruefer/
des öffentlichen Repos Justus42/matmul-rank-n2m, unverändert.
Python 3 und C++17 (Binärformat Little Endian):
python3 prep.py s0.json s2.json s3.json s4.json s5.json
python3 allcoord.py s0.json s2.json s3.json s4.json s5.json
g++ -O3 -std=c++17 scan.cpp -o scan
./scan -l s0.json.dat s2.json.dat s3.json.dat s4.json.dat s5.json.dat
g++ -O3 -std=c++17 triple.cpp -o triple
./triple s0.json.dat s2.json.dat s3.json.dat s4.json.dat s5.json.dat

Git-Blob-IDs:
s0 d11fda0ab29af2264f8b2361064c70ce4c5de541
s2 70d911a1a88d1dc555943a707006b3f3c11188bb
s3 1790384fdbaaf38adf9d6909f74e5ee4766b56bf
s4 956cdb2e888ad7c49ebc1c13434d9ed5906ccf13
s5 36c06e7eed7c2fc63f5d5a8b9f5301417585677f

Markierter Zweiertest:
g++ -O3 -std=c++17 markedplane.cpp -o markedplane
./markedplane s0.json.dat s2.json.dat s3.json.dat s4.json.dat s5.json.dat
