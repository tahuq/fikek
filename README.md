# fikek

fikek is a TypeScript utility that inspects media types for boundary scan issues and returns a precise exit code.

fikek - boundary scan for media types, in TypeScript

## More docs

- [Usage](./USAGE.md)
- [Design](./DESIGN.md)

## Running it

```sh
npx fikek sample.mime
```

From code:

```ts
import { run } from "./index";

process.exitCode = run(["--fail-fast", "sample.mime"]);
```

Exit codes: 0 clean, 1 findings, 2 unreadable input.

## Motivation

The short version: browsers sniff content and may ignore a declared type unless nosniff is set. Also, type and subtype are case-insensitive, parameter values may not be.

## Getting it

```sh
npm install github:tahuq/fikek
```

Single file, standard library only. Works on Node 20 or newer.

## What it catches

- File extensions map to types differently across operating systems.
- Multipart boundaries must not appear inside any part body.
- Parameters like charset are part of the media type and change its meaning.
- Application/octet-stream is the safe default for unknown binary data.

## Flags

| Option | Effect |
|---|---|
| `--silent` | suppress output; rely on the exit code |
| `--fail-fast` | stop at the first finding |
| `-` | read from stdin |
| `--write` | save a repaired copy as <input>.fixed |

## Known gaps

Only the common dialects are covered; exotic ones are reported as unknown.

## Questions

**Is the ordering deterministic?**
Findings are ordered by position, then by rule name.

**Does it work in pipelines?**
That is the main use. Check the exit code, or parse the ndjson.


## Helping out

If it mis-reports something, attach the input; that is all I need.

## Notes on media types

Browsers sniff content and may ignore a declared type unless nosniff is set. Type and subtype are case-insensitive, parameter values may not be. File extensions map to types differently across operating systems. Multipart boundaries must not appear inside any part body. Parameters like charset are part of the media type and change its meaning. Application/octet-stream is the safe default for unknown binary data.

## Sample output

```
fikek [repair] type #1: browsers sniff content and may ignore a declared type unless
fikek [repair] type #2: type and subtype are case-insensitive, parameter values may 
fikek [repair] type #3: file extensions map to types differently across operating sy
fikek [pass] type #4: multipart boundaries must not appear inside any part body
fikek [pass] type #5: parameters like charset are part of the media type and chang
```

## Tests

Each rule has a fixture under tests/ and an expected report; the runner diffs them exactly. A fixed bug gets a new fixture.

## Choices made

Strict by default, with flags to loosen. Ambiguity is reported, never guessed. Findings go to stdout, diagnostics to stderr.

## History

- main: work in progress.
