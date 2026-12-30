import mpmath as mp
mp.mp.dps = 80
for m in (1, 3, 5):
    for u in (0, 8):
        v = [0] + [20]*m + [40]*(2*m) + [20]*m + [u]
        H = mp.diag(v)
        for j in range(len(v)-1):
            H[j,j+1] = H[j+1,j] = 1
        e, b = mp.eigsy(H)
        p = [b[0,j]**2 for j in range(len(v))]
        R = sum(x*x for x in p)
        assert abs(sum(p)-1) < mp.mpf("1e-60")
        assert (R <= mp.mpf("0.5") if u == 0 else R >= (mp.mpf(48)/49)**2)
        print(m, u, mp.nstr(e[1]-e[0], 7), mp.nstr(R, 9))
