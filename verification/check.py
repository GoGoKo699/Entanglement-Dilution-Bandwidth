from fractions import Fraction as F
from statistics import NormalDist


def main():
    probs = [F(1,2),F(1,4),F(1,8),F(1,8)]
    load = [F(0)]*4
    for _ in range(7):
        for j,p in zip(sorted(range(4),key=load.__getitem__),probs):
            load[j] += p
        assert max(load)-min(load) <= max(probs)
    assert sum(load) == 7
    phi = NormalDist().cdf
    def best(a,b):
        return max(phi(j/1000)-phi(j/1000-b) for j in range(-8000,int(a*1000)+1))
    for a in (-1,0,1):
        for b in (0,0.5,1,2,3):
            end = min(a,b/2)
            assert abs(best(a,b)-(phi(end)-phi(end-b))) < 1e-12
    assert best(-1,1) > best(-1,2)/2
    print("Column loads and Gaussian windows verified")


if __name__ == "__main__":
    main()
