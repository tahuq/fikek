# fikek

fikek validates image metadata for orientation tag and reports problems in a stable, sortable format.

Orientation tag checks for image metadata (python, single file, no dependencies)


## Documentation

- [Usage guide](./USAGE.md): commands, flags and exit codes
- [Design notes](./DESIGN.md): scope and the decisions behind the output format
- [FAQ](./FAQ.md): common questions about orientation tag
- [Changelog](./CHANGELOG.md): what changed in each release
- [Examples](./EXAMPLES.md): sample inputs and the reports they produce
- [Releases](https://github.com/tahuq/fikek/releases) and [wiki](https://github.com/tahuq/fikek/wiki)

## Setup

```sh
pip install git+https://github.com/tahuq/fikek
```

Zero dependencies; requires Python 3.10 or newer.

## Quick start

```sh
python3 src/main.py sample.exif
```

From code:

```python
from main import run

code = run(["--json", "sample.exif"])
raise SystemExit(code)
```

Returns 0 if nothing was found, 1 if any check failed, 2 if the input could not be read.

## Command-line options

| Option | Effect |
|---|---|
| `--from-stdin` | take input on standard input |
| `--first N` | check only the first N tags |
| `--stop` | halt after the first failing check |
| `--apply` | write fixes to a new file |
| `--no-output` | only the exit status matters |

## The problem

Resizing tools often drop metadata silently. That alone justifies a check. Add the fact that metadata can leak location and device details when images are shared.

## Checks

- GPS coordinates in EXIF are rationals in degrees, minutes and seconds.
- EXIF date-times have no time zone unless the offset tags are present.
- XMP and IPTC can hold conflicting values for the same field.

## Common questions

**Large inputs?**
It reads tags incrementally, so memory use stays low.

**Same input, same output?**
Yes, byte for byte.

**CI friendly?**
Yes; exit status plus optional JSON.


## Reporting issues

Pull requests should add a test that fails before the fix.

## Reference

Resizing tools often drop metadata silently. Metadata can leak location and device details when images are shared. GPS coordinates in EXIF are rationals in degrees, minutes and seconds. EXIF date-times have no time zone unless the offset tags are present. XMP and IPTC can hold conflicting values for the same field. EXIF orientation means stored pixels may be rotated relative to display.

## Example run

```
[OK] fikek tag=1 resizing tools often drop metadata silently
[FIXABLE] fikek tag=2 metadata can leak location and device details when images ar
[FIXABLE] fikek tag=3 GPS coordinates in EXIF are rationals in degrees, minutes an
[OK] fikek tag=4 EXIF date-times have no time zone unless the offset tags are
[FIXABLE] fikek tag=5 XMP and IPTC can hold conflicting values for the same field
[OK] fikek tag=6 EXIF orientation means stored pixels may be rotated relative
[OK] fikek tag=7 resizing tools often drop metadata silently
[WARN] fikek tag=8 metadata can leak location and device details when images ar
```

## How it is tested

Tests run every check against small inputs and compare the result with a golden file. Regressions get a new golden file.

## Principles

Everything is a command-line option. Unclear input is flagged rather than interpreted. Stable ordering of results.

## Releases

- 0.1.0 published as a GitHub release.
