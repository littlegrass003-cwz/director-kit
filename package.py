"""Build an editing-only ZIP from a local, reviewed DirectorKit checkout."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parent
SKILL = ROOT / 'director-auto-editing'
FILES = (
    'SKILL.md', 'agents/openai.yaml', 'assets/03 剪映使用说明.html',
    'references/editorial-plan.md', 'references/workbuddy.md',
    'scripts/check_cues.py', 'scripts/deliver.py', 'scripts/koubo.cmd',
    'scripts/koubo.sh', 'scripts/local_tools.py', 'scripts/requirements.txt',
    'knowledge/version.json', 'knowledge/direction.md', 'knowledge/events.md',
    'knowledge/cover-portrait.md',
)


def build():
    meta = json.loads((SKILL / 'knowledge/version.json').read_text(encoding='utf-8'))
    rules = {path.split('/')[-1] for path in FILES if path.startswith('knowledge/') and path.endswith('.md')}
    if meta['skill'] != SKILL.name or set(meta['rules']) != rules:
        raise ValueError('请核对知识库版本清单与发行文件列表')
    files = {key: SKILL / key for key in FILES}
    files['LICENSE'] = ROOT / 'LICENSE'
    for path in files.values():
        if not path.is_file() or path.resolve() != path or not path.stat().st_size:
            raise ValueError(f'无效的发行文件 {path}')
    target = ROOT / 'dist' / (SKILL.name + '.zip')
    target.parent.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=target.parent) as folder:
        output = Path(folder) / target.name
        with ZipFile(output, 'w', compression=ZIP_DEFLATED) as archive:
            for name, path in files.items():
                archive.write(path, SKILL.name + '/' + name)
        with ZipFile(output) as archive:
            if archive.testzip() or set(archive.namelist()) != {SKILL.name + '/' + key for key in files}:
                raise ValueError('发行包校验失败')
        output.replace(target)
    print(f"知识库 {meta['version']}，剪辑包已保存到 {target}")


if __name__ == '__main__':
    build()
