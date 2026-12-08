# SCRIPT: cases.py
# The eight frozen swarm cases as data: runs, variables, constraints, cutoff, u.
CASES = [
 dict(id="m1", L=6, u=7,  runs=[[3,"g1",7,"g2",5]], vars=["g1","g2"], cons=[]),
 dict(id="m2", L=11, u=12, runs=[[4,6,"tau"],[5,7,"sig"],[1,2]], vars=["tau","sig"], cons=[]),
 dict(id="m3", L=6, u=7,  runs=[[2],[1,"x","y",4]], vars=["x","y"], cons=[("sum","x","y",6)]),
 dict(id="m5", L=12, u=13, runs=[[12,3,"t1",4,13,"t2",5,13,6,13,7]], vars=["t1","t2"], cons=[]),
 dict(id="m6", L=7, u=8,  runs=[["z",2],[4,"w"],[6]], vars=["z","w"], cons=[]),
 dict(id="m7", L=5, u=6,  runs=[[1,"g1","g2",3],[5]], vars=["g1","g2"], cons=[("set","g1","g2",[2,4])]),
 dict(id="m8", L=15, u=16, runs=[[2,6,"x"],[3,7,"y"],[4,5]], vars=["x","y"], cons=[]),
 dict(id="m4", L=15, u=16, runs=[[4,5,"x"],[6,7,"y"],[1,2]], vars=["x","y"], cons=[]),
]
