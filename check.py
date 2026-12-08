from Crypto.Util.number import getPrime

for _ in range(100):
    p, q = getPrime(512), getPrime(512)
    assert p.bit_length() == 512 and q.bit_length() == 512
    assert (p * q).bit_length() in (1023, 1024)
print("OK")
