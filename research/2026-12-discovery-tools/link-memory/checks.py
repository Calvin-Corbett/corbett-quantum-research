from proof import check,out
check('three exchangeable destinations','s a b c','(and (>= s 0) (= (+ s a b c) 1) (= a b) (= b c))','(<= (* 3 a) 1)')
check('discriminant range','a b c','(and (>= a 0) (>= b 0) (<= (* c c) (* a b)))','(>= (* (+ a b) (+ a b)) (* 4 c c))')
assert all(v[-1][1]=='unsat' for _,_,v in out)
