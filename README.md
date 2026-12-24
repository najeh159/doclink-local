# Doclink Local

**Find broken local links and image paths in Markdown documentation — completely offline.**

Doclink Local is a lightweight Python command-line tool that scans Markdown files and checks whether their local link and image targets point to files inside the scan directory.

It is designed for documentation projects that want a simple, offline check without making network requests.

## Features

- Checks local Markdown links and image targets.
- Handles Markdown reference links.
- Supports percent-encoded paths.
- Reports broken targets with their Markdown source file.
- Reports targets that resolve outside the scan directory.
- Ignores external URLs, fragment-only links, and root-relative web paths.
- Can be used in local development and automated checks.

## Requirements

- Python 3.9 or later.
- `markdown-it-py` (installed automatically with the package).

## Install from a Git checkout

```bash
git clone https://github.com/najeh159/doclink-local.git
cd doclink-local
python -m pip install .
```

After installation, use the `doclink` command:

```bash
doclink --help
doclink .
doclink ./docs
```

You can also run the script directly without installing the package:

```bash
python doclink.py ./docs
```

## Example

Run a scan against your documentation directory:

```bash
doclink ./docs
```

Illustrative output when broken targets are found:

```text
docs/guide.md: missing target: installation.md
docs/images.md: missing target: images/architecture.png
```

The exact wording and line information depend on the findings reported by the current version.

## Exit codes

- `0`: scan completed without reported broken targets.
- `1`: broken or out-of-directory targets were found.
- `2`: invalid command-line usage.

## Scope and limitations

Doclink Local checks local Markdown file targets. It does not fetch external websites or verify whether remote URLs are available. It does not currently validate heading anchors or site-generator-specific link syntax.

Hidden directories and symbolic links are excluded from scanning. External URLs, fragment-only references, and root-relative web paths are ignored.

## Development

Create and activate a virtual environment, then install the development requirements:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Install dependencies and run the tests:

```bash
python -m pip install -r requirements.txt
python -m unittest -v
```

Build the package:

```bash
python -m pip install build
python -m build
```

## Contributing

Bug reports and improvements are welcome. Please include a small Markdown example that reproduces the issue and, where possible, a regression test.

## License

MIT No Attribution (MIT-0). See [LICENSE](LICENSE).
