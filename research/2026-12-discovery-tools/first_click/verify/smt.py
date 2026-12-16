import ctypes as c
z=c.CDLL('libz3.so.4')
P=c.c_void_p
def fn(key,ret,*args):
 f=getattr(z,'Z3_'+key);f.argtypes=args;f.restype=ret;return f
cfg=fn('mk_config',P);mk=fn('mk_context',P,P);dc=fn('del_config',None,P);delete=fn('del_context',None,P)
run=fn('eval_smtlib2_string',c.c_char_p,P,c.c_char_p)
def check(script,ms=200,tactic='smt'):
 a=cfg();ctx=mk(a);dc(a)
 try:
  data=run(ctx,('(set-option :timeout %d)\n'%ms+script+'\n(check-sat-using '+tactic+')\n').encode()).decode().strip()
  if data not in ['sat','unsat','unknown']:raise ValueError(data)
  return data
 finally:delete(ctx)
if __name__=='__main__':print(check('(assert false)'))
