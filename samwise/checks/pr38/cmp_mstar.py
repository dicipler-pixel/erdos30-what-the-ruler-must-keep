import sys, importlib.util
sys.dont_write_bytecode = True
sys.argv=['x']; exec(open('homometry_own.py').read().split('tot = 0')[0])
spec = importlib.util.spec_from_file_location("sc", "../../../submissions/openmath-split-class-span/split_classes.py")
sc = importlib.util.module_from_spec(spec); spec.loader.exec_module(sc)
for k, D in ((6, 17), (6, 25), (7, 25)):
    n, nr, dis, ms, sets = mstar_all(k, D)
    pairs = sc.index_pairs(k)
    rul = [A for A in sc.all_marks(k, D) if sc.is_ruler(sc.gap_vector(A, pairs))]
    fp = {t: {sc.level_fingerprint(sc.gap_vector(b, pairs), t) for b in rul} for t in range(1, D+1)}
    diff = sum(1 for i, A in enumerate(sets) if (sc.m_star_by_fingerprint(sc.gap_vector(A, pairs), fp, D) or -1) != ms[i])
    print(k, D, "my m* vs split_classes m*: differ on", diff, "of", n)
