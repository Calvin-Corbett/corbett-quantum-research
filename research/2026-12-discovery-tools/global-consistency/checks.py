from proof import check,out
check('zero interference forces equal weights','x y z',
 '(= (+ (* x x) (* y y) (* z z)) (+ (* x y) (* y z) (* z x)))','(and (= x y) (= y z))')
check('99 percent edge target support plane','x y z',
 '(and (>= x 0) (>= y 0) (>= z 0) (= (+ x y z) 1) (>= (* 31 x) (+ (* 396 y) (* 3069 z))))',
 '(>= (+ (* 396 (- (* 427 x) 396)) (* 31 (- (* 427 y) 31))) 0)')
assert all(v[-1][1]=='unsat' for _,_,v in out)
