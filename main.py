import os

d = "/input"
fn = os.listdir(d)[0]
with open(os.path.join(d, fn), "rb") as f:
    data = f.read()

# bytes.translate maps each byte: 34 (") -> 0, 44 (,) -> 1, 10 (LF) -> 2, rest -> 3.
# A run of 0s is a doubled quote inside quotes (consumed as one); a 1 outside quotes
# is a field boundary; a 2 ends the line.
tbl = bytes((2 if i == 10 else 1 if i == 44 else 0 if i == 34 else 3) for i in range(256))
t = data.translate(tbl)

out = []
q = 0
n = 0
i = 0
L = len(t)
while i < L:
    c = t[i]
    if c == 0:
        if q and i + 1 < L and t[i + 1] == 0:
            i += 2
            continue
        q ^= 1
    elif c == 1 and not q:
        n += 1
    elif c == 2:
        out.append(str(n + 1).encode())
        out.append(b"\n")
        n = 0
        q = 0
    i += 1
if data and data[-1] != 10:
    out.append(str(n + 1).encode())
    out.append(b"\n")

oid = fn[:-3] if fn.endswith(".in") else fn
with open("/output/" + oid + ".out", "wb") as f:
    f.write(b"".join(out))