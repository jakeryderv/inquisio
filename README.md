# inquisio

Agent-agnostic research infrastructure that lets AI agents discover, explore,
analyze, and organize scholarly knowledge across literature databases and
personal research tools such as Zotero and Obsidian.

> **Status: pre-alpha.** This release is a placeholder; there is no usable
> functionality yet. See [PROJECT.md](https://github.com/jakeryderv/inquisio/blob/main/PROJECT.md)
> for the design outline and roadmap.

## Install

```sh
pip install inquisio
```

## Development

```sh
uv sync
uv run pytest
```

## Releasing

Bump `version` in `pyproject.toml`, then push a matching tag:

```sh
git tag v0.0.1
git push origin v0.0.1
```

The `publish.yml` workflow builds the package and publishes it to PyPI via
trusted publishing.
