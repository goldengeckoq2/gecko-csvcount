import os

# Field count per line = commas outside quotes + 1. Splitting a line on '"'
# yields segments that alternate outside/inside quotes: even-indexed segments
# are outside. The scanner's doubled-quote rule consumes pairs inside quotes
# and keeps the flag on, so a run of quotes shifts segment parity by its length
# mod 2 exactly as toggling does; segment parity matches the in-quotes flag.
# All counting then runs in C (split/count), no per-byte Python loop.

d = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
o = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
for fn in sorted(os.listdir(d)):
    if not fn.endswith(".in"):
        continue
    with open(os.path.join(d, fn), "rb") as f:
        data = f.read()

    out = []
    if data:
        lines = data.split(b"\n")
        if data[-1] == 10:
            lines.pop()  # a trailing LF ends the last line; no extra empty one
        for line in lines:
            if b'"' in line:
                segs = line.split(b'"')
                n = 1
                for s in segs[::2]:  # segments outside quotes
                    n += s.count(44)
            else:
                n = 1 + line.count(44)
            out.append(b"%d\n" % n)

    with open(os.path.join(o, fn[:-3] + ".out"), "wb") as f:
        f.write(b"".join(out))