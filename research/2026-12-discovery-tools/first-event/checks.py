from proof import check, out
check('lower flow','f d','(>= (+ f (* 6 d)) 0)','(>= (* 6 d) (- f))')
check('survival ratio','x y','(and (<= 0 x) (<= x 1) (<= 0 y) (<= y 1))',
      '(>= (* 3 (+ (* 2 x y y) y)) (* (+ 1 (* 2 x)) (+ (* 2 y y) y)))')
check('overlap identity','u v a b','true',
      '(= (+ (* (+ (* u a) (* v b)) (+ (* u a) (* v b))) (* (- (* u b) (* v a)) (- (* u b) (* v a)))) (* (+ (* u u) (* v v)) (+ (* a a) (* b b))))')
assert all(v[-1][1]=='unsat' for _,_,v in out)
