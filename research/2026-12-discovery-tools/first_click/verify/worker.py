import sys,json
from smt import check
print(check('(set-option :rlimit 1500000)\n'+sys.stdin.read(),1800,json.load(open('model.json'))['pool'][int(sys.argv[1])]))
