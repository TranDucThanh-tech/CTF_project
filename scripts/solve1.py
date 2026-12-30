from common import Challenge

c = Challenge("clt1", "chinese-lazy-theorem-1.py")
p = int(c.readline())
q = int(c.readline())

target = c.ask(2**1024)

c.send_after(">> ", 2)
c.send_after("guess here: ", target)
print("Flag:", c.readline())
c.close()