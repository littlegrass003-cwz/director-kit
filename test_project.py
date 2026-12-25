"""Local smoke tests. No network, private media or installed model required."""
import base64
import re
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
COLLECT = ROOT / 'director-auto-learning/scripts/collect.py'


def execute(script, *args):
    return subprocess.run([sys.executable, str(script), *map(str, args)],
                          check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)


class DirectorKitTest(unittest.TestCase):
    def test_collect_twice(self):
        with TemporaryDirectory() as folder:
            base = Path(folder)
            source = base / '参考 记录'
            source.mkdir()
            queue = base / 'queue.json'
            links = [f'https://example.org/video/{n}' for n in range(100)]
            (source / '收藏.txt').write_text('\n'.join(links), encoding='utf-8-sig')
            (source / '备注.md').write_text(f'[参考]({links[1]})。', encoding='utf-8')
            (source / '表格.csv').write_text(f'{links[2]},{links[3]}', encoding='utf-8')
            execute(COLLECT, '--queue', queue, source)
            data = json.loads(queue.read_text(encoding='utf-8'))
            self.assertEqual(len(data['items']), 100)
            data['items'][0]['status'] = 'reviewed'
            queue.write_text(json.dumps(data), encoding='utf-8')
            (source / '新增.txt').write_text('新片 https://example.org/new。', encoding='utf-8')
            execute(COLLECT, '--queue', queue, source)
            items = json.loads(queue.read_text(encoding='utf-8'))['items']
            self.assertEqual(len(items), 101)
            self.assertEqual(items[0]['status'], 'reviewed')
            self.assertIn('https://example.org/new', {i['url'] for i in items})

    def test_package_and_handoff(self):
        with TemporaryDirectory() as folder:
            base = Path(folder)
            skill = 'director-auto-editing'
            shutil.copytree(ROOT / skill, base / skill)
            for name in ['package.py', 'LICENSE']:
                shutil.copy2(ROOT / name, base)
            (base / skill / 'knowledge' / 'private.md').write_text('exclude me')
            execute(base / 'package.py')
            with ZipFile(base / 'dist' / (skill + '.zip')) as z:
                self.assertTrue(all(k.startswith(skill + '/') for k in z.namelist()))
                self.assertFalse(any('private.md' in k for k in z.namelist()))
                self.assertIn(skill + '/LICENSE', z.namelist())
                z.extractall(base / 'installed')
            script = base / 'installed' / skill / 'scripts/deliver.py'
            result = base / '交付'
            analysis = base / 'sample.md'
            analysis.write_text('test')
            cover = base / 'cover.png'
            cover.write_bytes(b'placeholder only')
            package = base / 'example.otioz'
            refs = [{'target_url': 'media/clip'}, {'metadata': {'jianying': {'text': 'test'}}}]
            track = {'children': [{'media_reference': ref} for ref in refs]}
            with ZipFile(package, 'w') as z:
                z.writestr('content.otio', json.dumps({'tracks': {'children': [track]}}))
                z.writestr('media/clip', b'placeholder only')
            execute(script, result, analysis, package, cover)
            self.assertEqual({p.name for p in result.iterdir()},
                             {'01 内容分析.md', '02 快速搭建', '03 剪映使用说明.html'})
            html = (result / '03 剪映使用说明.html').read_text(encoding='utf-8')
            embedded = re.findall(r'data:image/png;base64,([^"]+)', html)
            self.assertEqual(len(embedded), 3)
            for src, name in zip(embedded, ['import-menu', 'choose-otioz', 'open-draft']):
                self.assertEqual(base64.b64decode(src, validate=True),
                                 (ROOT / 'docs/images' / (name + '.png')).read_bytes())
            with self.assertRaises(subprocess.CalledProcessError):
                execute(script, result, analysis, package, cover)


if __name__ == '__main__':
    unittest.main()
