"""Build a private, incremental reference queue from UTF-8 text. No network calls."""
import argparse
import csv
import json
from pathlib import Path
import re
import tempfile
from urllib.parse import urlsplit

LINK = re.compile(r"""https?://[^\s<>"'，。！、；【】《》“”‘’（）]+""", re.I)
EXTENSIONS = {'.txt', '.md', '.csv'}


def inputs(paths):
    for path in paths:
        if path.is_dir():
            for item in sorted(path.rglob('*')):
                if item.is_file() and not item.is_symlink() and item.suffix.lower() in EXTENSIONS:
                    yield item
        elif path.is_file() and path.suffix.lower() in EXTENSIONS:
            yield path
        else:
            raise ValueError(f'请输入 UTF-8 TXT、Markdown、CSV 文件或文件夹。无法读取 {path.name}')


def urls(line):
    for found in LINK.finditer(line):
        url = found.group().rstrip('.,!?;:]')
        while url.endswith(')') and url.count(')') > url.count('('):
            url = url[:-1]
        try:
            parts = urlsplit(url)
            if parts.hostname and not parts.username and not parts.password:
                yield url
        except ValueError:
            continue


def collect(paths, queue):
    if queue.suffix.lower() != '.json' or queue.is_symlink():
        raise ValueError('请指定独立的本地 JSON 队列文件')
    data = {'format': 'director-kit/queue-1', 'items': []}
    if queue.exists():
        data = json.loads(queue.read_text(encoding='utf-8-sig'))
        if not isinstance(data, dict) or data.get('format') != 'director-kit/queue-1' or not isinstance(data.get('items'), list):
            raise ValueError('已有文件并非有效队列，已停止写入')
    items = data['items']
    known = {entry['url'] for entry in items}
    added = duplicates = files = 0
    for source in inputs(paths):
        files += 1
        with source.open(encoding='utf-8-sig') as stream:
            if source.suffix.lower() == '.csv':
                reader = csv.reader(stream)
                lines = ((reader.line_num, ' '.join(row)) for row in reader)
            else:
                lines = enumerate(stream, 1)
            for number, line in lines:
                for url in urls(line):
                    if url in known:
                        duplicates += 1
                        continue
                    known.add(url)
                    added += 1
                    items.append(dict(url=url, source=source.name, line=number, status='pending'))
    if added or not queue.exists():
        queue.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=queue.parent, delete=False) as tmp:
            temp = Path(tmp.name)
            json.dump(data, tmp, ensure_ascii=False, indent=2)
            tmp.write('\n')
        try:
            temp.replace(queue)
        finally:
            temp.unlink(missing_ok=True)
    print(f'读取 {files} 个文件，新增 {added}，重复 {duplicates}，队列共 {len(items)} 条。未访问任何链接。')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--queue', required=True, type=Path)
    parser.add_argument('paths', nargs='+', type=Path)
    args = parser.parse_args()
    try:
        collect(args.paths, args.queue)
    except (OSError, KeyError, ValueError, TypeError) as exc:
        parser.error(str(exc))
