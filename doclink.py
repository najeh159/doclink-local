#!/usr/bin/env python3
"""Report missing local Markdown link and image targets without network access."""
import argparse
from pathlib import Path
import sys
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt


def check(root):
    parser = MarkdownIt('commonmark')
    for source in sorted(root.rglob('*.md')):
        if any(part.startswith('.') for part in source.relative_to(root).parts):
            continue
        if source.is_symlink() or not source.resolve().is_relative_to(root):
            continue
        try:
            tokens = parser.parse(source.read_text(encoding='utf-8'))
        except (OSError, UnicodeError) as exc:
            yield f'{source.relative_to(root).as_posix()}: cannot read file: {exc}'
            continue
        for token in tokens:
            if not token.children:
                continue
            where = source.relative_to(root).as_posix()
            if token.map:
                where += f':{token.map[0] + 1}'
            for child in token.children:
                if child.type not in {'link_open', 'image'}:
                    continue
                url = child.attrGet('href' if child.type == 'link_open' else 'src')
                if not url or url.startswith('//'):
                    continue
                try:
                    parsed = urlsplit(url)
                    if parsed.scheme or parsed.netloc or not parsed.path or parsed.path.startswith('/'):
                        continue
                    candidate = (source.parent / unquote(parsed.path, errors='strict')).resolve()
                    if not candidate.is_relative_to(root):
                        yield f'{where}: target leaves scan directory: {url}'
                    elif not candidate.exists():
                        yield f'{where}: missing target: {url}'
                except (OSError, RuntimeError, ValueError):
                    yield f'{where}: invalid local target: {url}'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', nargs='?', default='.', type=Path)
    args = parser.parse_args()
    root = args.directory.resolve()
    if not root.is_dir():
        parser.error(f'not a directory: {args.directory}')
    problems = list(check(root))
    for problem in problems:
        print(problem, file=sys.stderr)
    if problems:
        return 1
    print('No broken local file links found.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
