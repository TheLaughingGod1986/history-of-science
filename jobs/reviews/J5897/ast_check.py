import ast,sys,json
A,B=sys.argv[1:3]
def fns(p):
    s=open(p).read(); t=ast.parse(s); return {n.name:ast.get_source_segment(s,n) for n in t.body if isinstance(n,ast.FunctionDef)}
a,b=fns(A),fns(B)
names=['_sync_fd','_sync_dir','ensure_durable_dir','durable_new_file','persist_pre_create','gated_create','recovery_check','patch_settle','stage_prior']
res={n:(a.get(n)==b.get(n)) for n in names}
res['changed_functions']=[n for n in set(a)|set(b) if a.get(n)!=b.get(n)]
print(json.dumps(res,indent=1))
