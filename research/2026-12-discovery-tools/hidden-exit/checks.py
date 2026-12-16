from proof import check,out
check('unchanged boundary current','a b c','(and (>= a 0) (>= b 0) (>= c 0))','(= (- (+ a b c) c) (+ a b))')
check('first A share increases','a b c','(and (> a 0) (> b 0) (> c 0))','(> (* (+ a c) (+ a b)) (* a (+ a b c)))')
assert all(v[-1][1]=='unsat' for _,_,v in out)
