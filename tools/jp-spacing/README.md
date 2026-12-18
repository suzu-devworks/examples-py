# Japanese Spacing Tool

Add spaces between Japanese characters and adjacent Latin tokens.

## Usage

Run directly from the Git repository with either `uvx` or `pipx`:

```bash
# uvx
uvx --from "git+https://github.com/suzu-devworks/examples-py#subdirectory=tools/jp-spacing" \
  jp-spacing /path/to/docs.md

# pipx
pipx run --spec "git+https://github.com/suzu-devworks/examples-py#subdirectory=tools/jp-spacing" \
  jp-spacing /path/to/docs.md
```

The remaining examples use `uvx`, but the same arguments work with `pipx`.

```bash
# Preview the formatted output.
uvx --from "git+https://github.com/suzu-devworks/examples-py#subdirectory=tools/jp-spacing" \
  jp-spacing /path/to/docs.md

# Update the file in place.
uvx --from "git+https://github.com/suzu-devworks/examples-py#subdirectory=tools/jp-spacing" \
  jp-spacing --write /path/to/docs.md

# Exit with status 1 if the file would change.
uvx --from "git+https://github.com/suzu-devworks/examples-py#subdirectory=tools/jp-spacing" \
  jp-spacing --check /path/to/docs.md
```

Without a path, input is read from standard input:

```bash
echo "日本語PostgreSQL" | uvx --from \
  "git+https://github.com/suzu-devworks/examples-py#subdirectory=tools/jp-spacing" \
  jp-spacing
```
