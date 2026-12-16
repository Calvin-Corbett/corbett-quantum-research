from proof import check,out
check('one inaccessible perfect copy eliminates gap','x y z','(= z 0)','(= (* 2 z (- (+ x y) (* x x) (* y y) (* x y))) 0)')
check('maximum return gap','x y w','(= (+ x y w) 1)','(>= (* 3 (+ (* x x) (* y y) (* w w))) 1)')
assert all(v[-1][1]=='unsat' for _,_,v in out)
