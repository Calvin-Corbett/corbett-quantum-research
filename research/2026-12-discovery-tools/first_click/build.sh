set -eu
flags="-O3 -march=native -fopenmp -fno-strict-aliasing"
(cd pair && g++ $flags eval.cpp -o eval)
(cd modular && g++ -O3 -shared -fPIC reduce.cpp -o reduce.so)
(cd verify && g++ $flags -shared -fPIC bridge.cpp -o bridge.so && python proof.py)
