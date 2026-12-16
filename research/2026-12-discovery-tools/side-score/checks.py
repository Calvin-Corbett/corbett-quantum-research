from proof import check,out
check('loss and side score','l a r e t x b',
 '(and (>= t 0) (<= (+ a r) 1) (= (* 2 b) (+ l r)) (<= (- l a) (+ x (* t e))))',
 '(<= (* 2 b) (+ 1 x (* t e)))')
check('unique positive root by signs of other pair','x t u v',
 '(and (> x 0) (> t 0) (= (+ x u v) (- t)) (= (* 3 x u v) t))',
 '(and (< u 0) (< v 0))')
assert all(v[-1][1]=='unsat' for _,_,v in out)
