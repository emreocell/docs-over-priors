# Contributing

Bug reports, new API changes and pull requests are welcome. For a larger change, open an issue first, so nobody works in vain.

## Setup

You need [uv](https://docs.astral.sh/uv/). It installs Python 3.12 and everything else.

```sh
uv sync
uv run pytest -n 6
```

The tests need no GPU and no keys. They take a few minutes. Some are skipped on Windows, on Python before 3.14, or outside the Halo image.

The test group pins NumPy and pandas, because the scorer accepts exactly those releases. Please leave the two pins alone, unless the scorer changes with them.

## Before you push

```sh
uv run ruff check .
uv run pytest -n 6
```

- A new behaviour or a fix comes with a test that failed before.
- The files in `competition/artifacts` are results of finished runs. Add new ones beside them, and do not edit the old ones.
- A number in the README needs a result file behind it.

The README pictures come from one HTML file. After a change in `tools/readme/readme.html`, draw them again with an installed Chrome, or add `--channel msedge` for Edge:

```sh
uv run --no-project --python 3.12 --with playwright --with pillow python tools/readme/draw.py
```
