"""fikek: orientation tag.

Reads a text dump of image metadata (``Name: value`` per line) and checks the
Orientation tag. OK: an integer 1-8. FIXABLE: one of the standard textual
names (``Rotate 90 CW``), which --apply turns into its number. WARN: any
other value, or an Orientation that disagrees with an earlier one.

>>> check("Orientation: 6")
('OK', 'Orientation: 6')
>>> check("Orientation: Rotate 90 CW")
('FIXABLE', 'Orientation: 6')
>>> check("orientation: horizontal (normal)")
('FIXABLE', 'orientation: 1')
>>> check("Orientation: 9")[0], check("Orientation: ")[0], check("Orientation: sideways")[0]
('WARN', 'WARN', 'WARN')
>>> check("Make: Acme")
('OK', 'Make: Acme')
>>> import tempfile, os
>>> p = os.path.join(tempfile.mkdtemp(), "o.exif")
>>> _ = open(p, "w").write("Make: A\\nOrientation: Rotate 270 CW\\nOrientation: 6\\nOrientation: 8\\n")
>>> run([p])
[OK] fikek tag=1 Make: A
[FIXABLE] fikek tag=2 Orientation: Rotate 270 CW
[WARN] fikek tag=3 Orientation: 6
[OK] fikek tag=4 Orientation: 8
1
>>> run(["--stop", "--no-output", p])
1
>>> run(["--first", "1", "--json", p])
[{"tag": 1, "status": "OK", "text": "Make: A"}]
0
>>> run(["--apply", "--no-output", p])
1
>>> open(p + ".fixed").read().splitlines()[1]
'Orientation: 8'
>>> run([])
2
"""
import json
import sys

VERSION = "0.3.6"
USAGE = "usage: fikek [--from-stdin] [--first N] [--stop] [--apply] [--json] [--no-output] FILE"
NAMES = {
    "horizontal (normal)": 1, "mirror horizontal": 2, "rotate 180": 3, "mirror vertical": 4,
    "mirror horizontal and rotate 270 cw": 5, "rotate 90 cw": 6,
    "mirror horizontal and rotate 90 cw": 7, "rotate 270 cw": 8,
}


def check(line):
    """Return (status, line_after_fix); the fixed value is the numeric form."""
    name, sep, raw = line.partition(":")
    if name.strip().lower() != "orientation":
        return "OK", line
    value = " ".join(raw.split())
    if value in tuple("12345678"):
        return "OK", line
    number = NAMES.get(value.lower())
    if number:
        return "FIXABLE", "%s: %d" % (name.strip(), number)
    return "WARN", line


def _number(fixed_line):
    return fixed_line.partition(":")[2].strip()


def run(argv):
    """Check the inputs named in argv and return an exit code."""
    opts = dict.fromkeys(("--from-stdin", "--stop", "--apply", "--json", "--no-output"), False)
    first, paths = None, []
    args = list(argv)
    while args:
        a = args.pop(0)
        if a in opts:
            opts[a] = True
        elif a == "--first":
            try:
                first = int(args.pop(0))
                assert first > 0
            except (IndexError, ValueError, AssertionError):
                print("fikek: --first needs a positive integer", file=sys.stderr)
                return 2
        elif a.startswith("--"):
            print("fikek: unknown option " + a, file=sys.stderr)
            return 2
        else:
            paths.append(a)
    if not opts["--from-stdin"] and len(paths) != 1:
        print(USAGE, file=sys.stderr)
        return 2
    try:
        text = sys.stdin.read() if opts["--from-stdin"] else open(paths[0], encoding="utf-8").read()
    except (OSError, UnicodeDecodeError) as exc:
        print("fikek: cannot read input: %s" % exc, file=sys.stderr)
        return 2
    lines = [l.strip() for l in text.splitlines() if l.strip() and not l.lstrip().startswith("#")]
    findings, fixed, failed, seen = [], [], 0, None
    for n, line in enumerate(lines[:first], 1):
        status, new = check(line)
        if line.partition(":")[0].strip().lower() == "orientation" and status != "WARN":
            if seen is not None and _number(new) != seen:
                status = "WARN"
            seen = seen or _number(new)
        fixed.append(new)
        failed += status != "OK"
        findings.append({"tag": n, "status": status, "text": line[:70]})
        if not opts["--no-output"] and not opts["--json"]:
            print("[%s] fikek tag=%d %s" % (status, n, line[:70]))
        if opts["--stop"] and status != "OK":
            break
    if opts["--json"] and not opts["--no-output"]:
        print(json.dumps(findings))
    if opts["--apply"] and not opts["--from-stdin"]:
        with open(paths[0] + ".fixed", "w", encoding="utf-8") as fh:
            fh.write("".join(l + "\n" for l in fixed))
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
