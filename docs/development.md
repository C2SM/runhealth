# Development

```bash
uv sync
uv run pytest
uv run python tests/make_fixtures.py     # regenerate the test logs
uv run python examples/make_demo.py      # regenerate the sample logs
```

The test fixtures are small, hand-written logs, one per case: a healthy run, a
run that hangs in its coupling setup, two attempts in one file, a generic SLURM
job from an unknown code, output without timestamps, and the degenerate cases
(empty, truncated, and not a log file at all). No real log is committed, since
such files are too large; the figures in this documentation are generated from
`examples/demo.log`, except the timeline on the front page, which comes from a
log with stretched setup phases written by `examples/make_timeline.py`; its
docstring shows how to regenerate the figure.

## Module layout

| Module | |
| --- | --- |
| `logfile.py` | line grammar: timestamps, rank labels, streaming reads |
| `profile.py` | loading, composing and detecting YAML profiles |
| `extract.py` | one streaming pass over a log, producing a `RunLog` |
| `tables.py` | the two table shapes printed by models and MPI stacks |
| `health.py` | conversion of a `RunLog` into checks and a grade |
| `plots.py` | the figures |
| `report.py` | HTML, Markdown and PDF rendering |
| `cli.py` | discovery, cache, parallelism, the watch loop |

The [tests workflow](https://github.com/C2SM/runhealth/blob/main/.github/workflows/tests.yml)
runs the suite on every pull request and before each release, on Python 3.11
to 3.13, with and without the `output` extra. To reproduce the run without
the extra locally:

```bash
uv run --exact --no-default-groups --with pytest pytest -rs
```

Formatting is [black](https://black.readthedocs.io/) via `pre-commit`:

```bash
pre-commit install
```

## Releasing

Every user-visible change is recorded under the next version in
[`CHANGELOG.md`](https://github.com/C2SM/runhealth/blob/main/CHANGELOG.md).
A release is a single pull request that

1. sets `version` in `pyproject.toml` and `__version__` in
   `src/runhealth/__init__.py`, and runs `uv lock`;
2. dates the section of that version in `CHANGELOG.md`, as in
   `## [1.0.0] - 2026-12-01`, and adds its comparison link at the bottom.

Once it is merged, the [release workflow](https://github.com/C2SM/runhealth/blob/main/.github/workflows/release.yml)
runs the tests, tags the version, creates the GitHub release with that
section of the changelog as its notes, and publishes the package on PyPI. It
stops before tagging if the changelog has no dated section for the version.

## Building this documentation

The documentation is Sphinx with [MyST](https://myst-parser.readthedocs.io/)
Markdown sources under `docs/`:

```bash
uv run --group docs sphinx-build -b html docs docs/_build/html
```

Open `docs/_build/html/index.html`. Add `-W` to turn warnings into errors,
which is what the [GitHub Actions workflow](https://github.com/C2SM/runhealth/blob/main/.github/workflows/docs.yml)
does before publishing to GitHub Pages on every push to `main`.

## License

BSD 3-Clause. See [LICENSE](https://github.com/C2SM/runhealth/blob/main/LICENSE).
