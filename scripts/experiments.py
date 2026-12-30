"""Thi nghiem bo sung: cap (M, M-1), phan bo so lan doan, phong thu, doi chieu sympy."""
import random
from math import gcd

from sympy.ntheory.modular import crt as sympy_crt

from common import ROOT, Challenge
from solve2 import crt

F1, N1 = "clt1", "chinese-lazy-theorem-1.py"
F2, N2 = "clt2", "chinese-lazy-theorem-2.py"


def attack2(filename, choose):
    """Tan cong bai 2; tra ve so lan doan neu trung, None neu that bai."""
    c = Challenge(F2, filename)
    try:
        p, q = int(c.readline()), int(c.readline())
        m1, m2 = choose(p, q)
        assert gcd(m1, m2) == 1
        r1, r2 = c.ask(m1), c.ask(m2)
        x, L = crt(r1, m1, r2, m2), m1 * m2
        first = x if x else L
        c.send_after(">> ", 2)
        for count in range(1, 31):
            c.send_after("guess here: ", first + (count - 1) * L)
            if c.readline() != "nope":
                return count
        return None
    finally:
        c.close()


def patch(folder, filename, old, new):
    """Tao ban va cua de bai, khong sua file goc."""
    source = (ROOT / "challenges" / folder / filename).read_text()
    assert source.count(old) == 1, old
    (ROOT / "challenges" / folder / "patched.py").write_text(source.replace(old, new))
    return "patched.py"


def experiment_pairs(runs=100):
    pairs = {
        "(p, q)": lambda p, q: (p, q),
        "(M, M-1)": lambda p, q: (max(p, q), max(p, q) - 1),
    }
    for name, choose in pairs.items():
        counts = [attack2(N2, choose) for _ in range(runs)]
        ok = [c for c in counts if c is not None]
        print(f"[Cap {name}] thanh cong {len(ok)}/{runs}")
        if ok:
            print(f"  so lan doan: min={min(ok)} max={max(ok)} trung binh={sum(ok)/len(ok):.2f}")
            bins = [sum(a <= c <= a + 4 for c in ok) for a in range(1, 31, 5)]
            print(f"  phan bo theo nhom 1-5, 6-10, ..., 26-30: {bins}")


def experiment_defense(runs=20):
    # Bai 1: chan modulus <= 2^64
    name = patch(F1, N1, "if modulus <= 0:", "if modulus <= 0 or modulus > 2**64:")
    wins = 0
    for _ in range(runs):
        c = Challenge(F1, name)
        c.readline(), c.readline()
        r = c.ask(2**64)
        c.send_after(">> ", 2)
        c.send_after("guess here: ", r)
        wins += c.readline() != "nope"
        c.close()
    print(f"[Va bai 1, modulus <= 2^64] tan cong thanh cong {wins}/{runs}")

    # Bai 2: ha can tu max(p, q) xuong 2^64
    name = patch(F2, N2, "modulus > max(p, q)", "modulus > 2**64")
    wins = sum(attack2(name, lambda p, q: (2**64, 2**64 - 1)) is not None for _ in range(runs))
    print(f"[Va bai 2, modulus <= 2^64] tan cong thanh cong {wins}/{runs}")


def experiment_sympy(runs=1000):
    done = same = 0
    while done < runs:
        m1, m2 = random.randint(2, 2**512), random.randint(2, 2**512)
        if gcd(m1, m2) != 1:
            continue
        r1, r2 = random.randrange(m1), random.randrange(m2)
        same += crt(r1, m1, r2, m2) == int(sympy_crt([m1, m2], [r1, r2])[0])
        done += 1
    print(f"[CRT tu cai dat so voi sympy] trung khop {same}/{runs}")


if __name__ == "__main__":
    experiment_sympy()
    experiment_pairs()
    experiment_defense()