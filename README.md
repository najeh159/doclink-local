# Doclink Local

A small Python command-line tool that checks relative file links and images in CommonMark documentation. Use it before opening a pull request to catch links broken by moving or renaming files. The checker does not make network requests.

## Quick start

Requires Python 3.10 or later. From this directory, install the Markdown parser once:

```sh
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 doclink.py .
```

Pass another directory to scan a different project. The command reports the start line of the Markdown block containing each broken link. It exits with `0` for a clean scan, `1` if it finds problems, and `2` for invalid usage.

## Scope

It checks relative Markdown links, reference links, and image paths in `.md` files. It ignores hidden directories, external URLs, root-relative web paths, and fragment-only links. It checks target existence, not heading anchors, raw HTML, or site-generator-specific link syntax. Links that leave the scan directory are reported without checking the target.

## Contributing

If a link is missed or incorrectly flagged, include a minimal Markdown example, the expected result, and the actual output. For fixes, add a regression test and run `python3 -m unittest -v`.

License: [MIT No Attribution](LICENSE).
