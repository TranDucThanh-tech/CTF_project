from common import Challenge


def crt(r1, m1, r2, m2):
    """x voi x = r1 (mod m1), x = r2 (mod m2), gcd(m1, m2) = 1."""
    k = (r2 - r1) * pow(m1, -1, m2) % m2
    return r1 + m1 * k


def main():
    c = Challenge("clt2", "chinese-lazy-theorem-2.py")
    p = int(c.readline())
    q = int(c.readline())

    r1 = c.ask(p)
    r2 = c.ask(q)
    x = crt(r1, p, r2, q)          

    start = 1 if x == 0 else 0    
    c.send_after(">> ", 2)
    for count, i in enumerate(range(start, start + 30), 1):
        c.send_after("guess here: ", x + i * p * q)
        reply = c.readline()
        if reply != "nope":
            print("So lan doan:", count)
            print("Flag:", reply)
            break
    else:
        print("That bai: khong ung vien nao dung")
    c.close()


if __name__ == "__main__":
    main()