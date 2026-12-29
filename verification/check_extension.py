"""Branching, trace normalization and largest-multiplicity tests."""
from math import prod, factorial, comb, log2
from collections import Counter

def f(l):
    k = len(l)
    top = factorial(sum(l))*prod(l[i]-l[j]+j-i for i in range(k) for j in range(i+1,k))
    bot = prod(factorial(a+k-i-1) for i,a in enumerate(l))
    assert top%bot==0
    return top//bot

def remove(l):
    for i,a in enumerate(l):
        if a>(l[i+1] if i<len(l)-1 else 0):
            yield l[:i]+(a-1,)+l[i+1:]

for l in [(6,4),(7,5,3),(8,6,3,1)]:
    paths = Counter([l])
    D = f(l)
    for t in range(1,6):
        paths = Counter(m for k in paths.elements() for m in remove(k))
        assert sum(f(x)*a for x,a in paths.items())==D
        assert sum(f(x)*a*a for x,a in paths.items())<=len(l)**t*D
        assert sum(paths.values())<=len(l)**t
assert [f((6-i,i)) for i in range(4)]==[1,5,9,5]
for n in (16,64,256,1024):
    counts = [comb(n,i)-(comb(n,i-1) if i else 0) for i in range(n//2+1)]
    assert counts[-1]==f((n//2,n//2))
    ratio = n*max(counts)/(2**n)
    assert .5<ratio<2.
    print("n, redundancy minus log n, gain over singlet",n,-log2(ratio),log2(max(counts)/counts[-1]))
