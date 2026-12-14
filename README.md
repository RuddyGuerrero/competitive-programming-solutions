# My Competitive Programming Solutions

Solutions to 600+ competitive programming problems, mostly in C++ with some in Python, plus the ICPC team notebooks I used in contests.

## At a glance

| Source | Folder |
|--------|--------|
| [Codeforces](https://codeforces.com/) | [`competitions/codeforces`](competitions/codeforces) |
| [USACO](http://usaco.org/) | [`competitions/usaco`](competitions/usaco) |
| [CSAcademy](https://csacademy.com/) | [`competitions/csacademy`](competitions/csacademy) |
| Cuban Informatics Olympiad | [`competitions/cuba-olympiad`](competitions/cuba-olympiad) |
| Google Kick Start & Hash Code | [`competitions/google-competitions`](competitions/google-competitions) |
| [Advent of Code](https://adventofcode.com/) | [`competitions/advent-of-code`](competitions/advent-of-code) |
| [Everybody Codes](https://everybody.codes/) | [`competitions/everybody-codes`](competitions/everybody-codes) |

## Team notebooks (ICPC)

Algorithm references compiled for team contests. Each folder holds the LaTeX source, the code it includes, and the generated PDF.

| Team | Year | PDF | Highlights |
|------|------|-----|------------|
| KFP | 2014 | [reference.pdf](team-references/kfp-2014/reference.pdf) | Data structures, graphs & flow, geometry & math, strings, DP |
| 3n1_m4 | 2018 | [team-reference-enigma-2018.pdf](team-references/3n1-m4-2018/team-reference-enigma-2018.pdf) | Treaps, k-d trees, HLD, XOR/AND transforms, Möbius, geometry |

## Repository layout

```text
competitions/
├── codeforces/contest-<id>/<index>-<problem-name>.cpp   # id zero-padded to 4 digits
├── csacademy/round-<n>/
├── usaco/
├── cuba-olympiad/{psn,nacional,provincial,oci}/
├── google-competitions/{kick-start,hash-code}/
├── advent-of-code/<year>/day-<nn>-<puzzle-name>/      # one file per part (.cpp or .py)
└── everybody-codes/<year>/quest-<n>-<quest-name>/part-{i,ii,iii}.py
team-references/
├── kfp-2014/
└── 3n1-m4-2018/
workspace/                 # scratch area for live contests: templates + runner
```

## Build and run

Solutions are single-file C++ programs reading from standard input:

```bash
g++ -std=c++17 -O2 -o solution "competitions/codeforces/contest-0009/a-die-roll.cpp"
./solution < input.txt
```

Python puzzle solutions read their input from a file in their own folder (`input.in` for Advent of Code, the downloaded `everybody_codes_*.txt` for Everybody Codes), so run them from there:

```bash
cd competitions/advent-of-code/2026/day-07-lava-flows
python first-part.py
```

> Older USACO and olympiad solutions use `freopen("<name>.in", ...)` and read from files named after the problem.

To rebuild a team notebook (requires a LaTeX distribution):

```bash
cd team-references/kfp-2014
pdflatex reference.tex
```

## Contest workspace

[`workspace/`](workspace) is where problems are solved during a contest. Everything in it except the templates and the runner is git-ignored; finished solutions are moved to `competitions/`.

```bash
cd workspace
./run.sh a new cpp    # creates a.cpp from template.cpp (and an empty a.in)
./run.sh a new py     # creates a.py from template.py
./run.sh a new        # same as "new cpp": C++ is the default
./run.sh a            # compiles/runs a.cpp or a.py with a.in as input
./run.sh a.py         # picks the language explicitly when both exist
```

## Conventions

- File and folder names use lowercase kebab-case (`a-die-roll.cpp`), except Java files, which must match their class name.
- Codeforces files are prefixed with the problem index (`a-`, `b-`, ...).
- Files ending in `-2` are alternative solutions to the same problem.
