"""Assemble a new local Jianying delivery without altering an existing project."""
import argparse
import json
import shutil
from pathlib import Path
from zipfile import ZipFile

GUIDE = '03 剪映使用说明.html'


def check_package(path):
    if path.suffix.lower() != '.otioz':
        raise ValueError('请选择剪映外部草稿包 .otioz')
    with ZipFile(path) as package:
        bad = package.testzip()
        if bad:
            raise ValueError(f'草稿文件损坏 {bad}')
        tracks = json.loads(package.read('content.otio'))['tracks']['children']
        counts = {}
        media = 0
        for n, track in enumerate(tracks):
            texts = 0
            for item in track['children']:
                ref = item.get('media_reference', {})
                target = ref.get('target_url')
                if target:
                    if target not in package.namelist() or not package.getinfo(target).file_size:
                        raise ValueError(f'缺少内嵌素材 {target}')
                    media += 1
                if ref.get('metadata', {}).get('jianying', {}).get('text'):
                    texts += 1
            if texts:
                counts[n] = texts
        if not media or not counts:
            raise ValueError('未发现内嵌媒体或剪映可编辑文字轨，请检查打包结构')
        print('引用媒体数', media, '各文字轨片段数', list(counts.values()))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('out', type=Path, help='新的交付目录，不能指向已有项目')
    p.add_argument('analysis', type=Path)
    p.add_argument('package', type=Path)
    p.add_argument('covers', nargs='+', type=Path)
    a = p.parse_args()
    a.out = a.out.expanduser().resolve()
    print('本次最终交付位置', a.out, flush=True)
    guide = Path(__file__).resolve().parents[1] / 'assets' / GUIDE
    if a.out.exists():
        p.error('目标已存在，请换用新的交付目录，保留原有文件')
    if a.analysis.suffix.lower() != '.md' or not a.analysis.read_text(encoding='utf-8-sig').strip():
        p.error('提供非空的 Markdown 内容分析')
    if len(set(x.name.casefold() for x in a.covers)) != len(a.covers):
        p.error('封面文件名重复')
    for x in a.covers:
        if x.suffix.lower() not in ('.jpg', '.jpeg', '.png', '.webp') or not x.stat().st_size:
            p.error(f'请检查封面 {x}')
    if guide.read_text(encoding='utf-8').count('data:image/png;base64,') != 3:
        p.error('使用说明缺少内嵌操作截图')
    check_package(a.package)
    a.out.mkdir(parents=True, exist_ok=False)
    quick = a.out / '02 快速搭建'
    video, covers = quick / '1-视频', quick / '2-封面'
    video.mkdir(parents=True)
    covers.mkdir()
    shutil.copyfile(a.analysis, a.out / '01 内容分析.md')
    shutil.copyfile(a.package, video / a.package.name)
    for cover in a.covers:
        shutil.copyfile(cover, covers / cover.name)
    shutil.copyfile(guide, a.out / GUIDE)
    print('已完成交付', a.out)
    print('剪映草稿', video / a.package.name)
    print('发布封面', covers)
    print('使用说明', a.out / GUIDE)


if __name__ == '__main__':
    main()
