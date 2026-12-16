from proof import check,out
check('positive residual for a forced record','a b c p e',
 '(and (> a 0) (> b 0) (> c 0) (< p 1) (= (* e (+ (* 6 a) (* 6 b) (* 5 c))) (* 6 (- 1 p))))','(> e 0)')
check('two nontrivial splitters leave all three','x y',
 '(and (> x 0) (< x 1) (> y 0) (< y 1))',
 '(and (> (* (- 1 x) y) 0) (> (* (- 1 x) (- 1 y)) 0) (= (+ x (* (- 1 x) y) (* (- 1 x) (- 1 y))) 1))')
assert all(v[-1][1]=='unsat' for _,_,v in out)
