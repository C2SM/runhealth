# Install

`runhealth` is published on [PyPI](https://pypi.org/project/runhealth/).
With [uv](https://docs.astral.sh/uv/), which fetches a suitable Python itself,
install it as a command line tool:

```bash
uv tool install runhealth
runhealth --help
```

or with pip, into an environment with Python 3.11 or newer:

```bash
pip install runhealth
```

The optional features are installed as extras, for example
`uv tool install 'runhealth[output,pdf]'`; they are described below.

## From the repository

To work on `runhealth` or to run the included examples, clone the repository:

```bash
git clone https://github.com/C2SM/runhealth.git
cd runhealth
uv sync
uv run runhealth --help
```

Add `uv run` in front of `runhealth` in every example in this documentation, or
activate the environment once with `source .venv/bin/activate`.

:::{dropdown} Placing the environment elsewhere under a tight inode quota
:icon: database

The environment holds a few thousand files, which count against the inode
quota of some parallel file systems.

```bash
export UV_PROJECT_ENVIRONMENT=$SCRATCH/venvs/runhealth
uv sync
```

Keep that variable exported for `uv run` as well.
:::

:::{dropdown} Installing the clone with pip instead
:icon: package

```bash
pip install -e .
runhealth --help
```

Requirements: Python 3.11 or newer and `pyyaml`. The figures are drawn as SVG
by `runhealth` itself, so no plotting library has to be installed.
:::

## Optional features

PDF output requires one additional package, and only if `runhealth` is to write
the PDF itself rather than the HTML being printed from a browser:

```bash
uv tool install 'runhealth[pdf]'   # or, in a clone: uv sync --extra pdf
```

See [Output formats](usage.md#output-formats).

Reading the model output requires `xarray` and `netCDF4`, likewise only when it
is used:

```bash
uv tool install 'runhealth[output]'   # or, in a clone: uv sync --extra output
```

See [Diagnosing the model output](usage.md#diagnosing-the-model-output).
