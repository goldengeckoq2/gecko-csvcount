import os

# Field count per line = commas outside quotes + 1. Splitting a line on '"'
# yields segments alternating outside/inside quotes: even-indexed segments are
# outside. The scanner's doubled-quote rule consumes pairs inside quotes and
# keeps the flag on, so a run of quotes shifts segment parity by its length
# mod 2, exactly as toggling does; segment parity matches the in-quotes flag.
# All counting runs in C (split/count), no per-byte Python loop.

d = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
o = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
TBL = [b"%d\n" % i for i in range(1024)]
for fn in sorted(os.listdir(d)):
    if not fn.endswith(".in"):
        continue
    with open(os.path.join(d, fn), "rb") as f:
        data = f.read()

    out = []
    if data:
        lines = data.split(b"\n")
        if data[-1] == 10:
            lines.pop()
        ap = out.append
        for line in lines:
            parts = line.split(b'"')
            if len(parts) == 1:
                n = 1 + line.count(44)
            else:
                n = 1 + sum([p.count(44) for p in parts[::2]])
            ap(TBL[n] if n < 1024 else b"%d\n" % n)

    with open(os.path.join(o, fn[:-3] + ".out"), "wb") as f:
        f.write(b"".join(out))