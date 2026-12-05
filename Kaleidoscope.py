import math

H = 28
W = 62
motif = "night*garden"
order = 6
turn = 0.0


def sample(x, y):
    r = math.hypot(x, y)
    if r < 0.04:
        return motif[0] if motif else "*"
    if r > 1.02:
        return " "

    angle = math.atan2(y, x) + turn
    slice_ = 2 * math.pi / order
    angle %= slice_
    if angle > slice_ / 2:
        angle = slice_ - angle

    ring = int(r * 18)
    spoke = int(angle / (slice_ / 2) * 8)
    ch = motif[(ring * 3 + spoke) % len(motif)]
    if r > 0.92:
        return "."
    return ch


def picture():
    aspect = W / H * 0.45
    rows = []
    for row in range(H):
        line = [" "]
        for col in range(W):
            x = (col / (W - 1) * 2 - 1) * aspect
            y = (row / (H - 1) * 2 - 1) * -1
            line.append(sample(x, y))
        rows.append("".join(line))
    return "\n".join(rows)


def main():
    global motif, order, turn
    print("\n  KALEIDOSCOPE")
    print("  A word becomes a mirrored drawing.")
    print("  word <text> | mirrors <4-12> | turn | save | quit\n")
    print(picture())

    while True:
        try:
            raw = input("\n> ").strip()
        except EOFError:
            print()
            break
        if not raw:
            continue
        parts = raw.split(maxsplit=1)
        cmd = parts[0].lower()

        if cmd in ("quit", "q"):
            break
        if cmd == "word":
            text = parts[1].strip() if len(parts) > 1 else ""
            if not text:
                print("  The mirror needs at least one letter.")
                continue
            motif = text
        elif cmd == "mirrors":
            try:
                n = int(parts[1]) if len(parts) > 1 else 0
            except ValueError:
                n = 0
            if n < 4 or n > 12:
                print("  Use 4 to 12 mirrors.")
                continue
            order = n
        elif cmd == "turn":
            turn += 0.18
        elif cmd == "save":
            with open("mandala.txt", "w", encoding="utf-8") as f:
                f.write(picture() + "\n")
            print("  Saved mandala.txt")
            continue
        else:
            print("  word, mirrors, turn, save, quit")
            continue

        print()
        print(picture())
        print(f'  motif "{motif}"   mirrors {order}')


if __name__ == "__main__":
    main()
