"""Offline checks and local Mandarin transcription for director-auto-editing."""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import urllib.request
from importlib.metadata import version
from pathlib import Path

HOME = Path(os.environ['KOUBO_HOME'])
MODEL = 'small.pt'
EXPECTED = '9ecf779972d90ba49c06d968637d720dd632c55bbf19d441fb42bf17a411e794'
HERE = Path(__file__).resolve().parent


def valid(path):
    if not path.is_file():
        return False
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest() == EXPECTED


def weights(install):
    private = HOME / 'models' / MODEL
    cached = Path(os.environ.get('XDG_CACHE_HOME', Path.home() / '.cache')) / 'whisper' / MODEL
    for p in (private, cached):
        if valid(p):
            print('[OK] Whisper small SHA-256', p, flush=True)
            return p
    if not install:
        raise RuntimeError('缺少经过校验的 small.pt，请执行 setup')
    private.parent.mkdir(parents=True, exist_ok=True)
    for host in ('openaipublic.azureedge.net', 'openaipublic.blob.core.windows.net'):
        url = f'https://{host}/main/whisper/models/{EXPECTED}/{MODEL}'
        print('下载 Whisper small，约 461 MiB', host, flush=True)
        tmp = None
        try:
            with tempfile.NamedTemporaryFile(dir=private.parent, delete=False) as dest:
                tmp = Path(dest.name)
                with urllib.request.urlopen(url, timeout=90) as src:
                    count = 0
                    while block := src.read(1024 * 1024):
                        dest.write(block)
                        count += 1
                        if count % 50 == 0:
                            print('已接收约', count, 'MiB', flush=True)
            if not valid(tmp):
                raise ValueError('SHA-256 不符')
            tmp.replace(private)
            print('[OK] Whisper small SHA-256', private, flush=True)
            return private
        except (OSError, ValueError) as exc:
            print('下载失败', exc, file=sys.stderr)
        finally:
            if tmp:
                tmp.unlink(missing_ok=True)
    raise RuntimeError(f'请检查网络或将可信的 {MODEL} 复制到 {private} 后重试 setup')


def ffmpeg():
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def load_model(install=False):
    import torch
    import whisper
    torch.set_num_threads(max(1, min(6, (os.cpu_count() or 2) // 2)))
    path = weights(install)
    return whisper.load_model(str(path), device='cpu')


def verify(install):
    print('[OK] Python', sys.version.split()[0], sys.executable, flush=True)
    for line in (HERE / 'requirements.txt').read_text().splitlines():
        name, required = line.split('==')
        if version(name).split('+')[0] != required:
            raise RuntimeError(f'{name} 版本不匹配，请重新执行 setup')
    import numpy as np
    from PIL import Image
    Image.new('RGB', (8, 8))
    cmd = [ffmpeg(), '-nostdin', '-v', 'error', '-f', 'lavfi', '-i',
           'anullsrc=r=16000:cl=mono', '-t', '1', '-f', 's16le', 'pipe:1']
    pcm = subprocess.check_output(cmd, timeout=45)
    if len(pcm) != 32000:
        raise RuntimeError('FFmpeg 音频自检失败')
    print('[OK]', subprocess.check_output([ffmpeg(), '-version']).splitlines()[0].decode(), flush=True)
    print('[OK] FFmpeg', ffmpeg(), flush=True)
    model = load_model(install)
    model.transcribe(np.frombuffer(pcm, dtype='<i2').astype('float32'), language='zh',
                     fp16=False, temperature=0.0, verbose=None)
    print('[READY] Python + FFmpeg + Whisper small CPU 本地推理通过', flush=True)


def plan(args):
    """Preview a new task without creating folders or reading media content."""
    parser = argparse.ArgumentParser(prog='plan')
    parser.add_argument('source', type=Path)
    parser.add_argument('--root', type=Path, help='已有的项目存放位置')
    parser.add_argument('--output', type=Path, help='明确指定的全新交付目录')
    opts = parser.parse_args(args)
    source = opts.source.expanduser().resolve(strict=True)
    if not source.is_file():
        raise ValueError('请指定一个本机原片文件。多文件项目请选择主片。')
    output = opts.output.expanduser() if opts.output else None
    if output and (output.exists() or output.is_symlink()):
        raise ValueError('指定的交付目录已存在。请另选新目录或将已有文件夹作为 --root。')
    root = (opts.root or (output.parent if output else source.parent)).expanduser().resolve()
    if (root.exists() and not root.is_dir()) or (opts.root and not root.is_dir()):
        raise ValueError('项目存放位置必须是已有文件夹')
    stem = source.stem[:55].rstrip(' .') or '视频'
    if output:
        output = output.resolve()
    for n in range(1, 10000):
        suffix = '' if n == 1 else f'_{n:02d}'
        project = root / (stem + '_剪辑' + suffix)
        if not project.exists() and not project.is_symlink() and project != output:
            break
    else:
        raise ValueError('同名项目过多，请更换存放位置')
    work = project / '工作文件'
    dest = output or project / '最终交付'
    if work == dest or work in dest.parents or dest in work.parents:
        raise ValueError('工作文件和最终交付不能是同一文件夹或相互嵌套')
    for folder in (work, dest):
        if any(parent in folder.parents or folder == parent
               for parent in (HERE.parent.resolve(), HOME.resolve())):
            raise ValueError('请选择 Skill 和运行环境以外的项目存放位置')
        ancestor = folder.parent
        while not ancestor.exists() and ancestor != ancestor.parent:
            ancestor = ancestor.parent
        if not ancestor.is_dir() or not os.access(ancestor, os.W_OK):
            raise PermissionError(f'无法写入 {ancestor}，请另选存放位置')
    print('原片  ', source)
    print('工作文件  ', work)
    print('最终交付  ', dest)
    print('以上是计划位置，尚未创建目录。')


def transcribe(src, dest):
    import numpy as np
    src = Path(src).resolve(strict=True)
    dest = Path(dest).resolve()
    if not src.is_file() or dest.exists():
        raise ValueError('请输入一个本地视频或音频文件，并选择尚不存在的转写目录')
    print('原片', src, flush=True)
    print('转写将保存到', dest, flush=True)
    cmd = [ffmpeg(), '-nostdin', '-v', 'error', '-i', str(src), '-map', '0:a:0',
           '-ac', '1', '-ar', '16000', '-f', 's16le', 'pipe:1']
    print('正在本地读取第一条音轨…', flush=True)
    pcm = subprocess.check_output(cmd)
    if not pcm:
        raise ValueError('没有可用的声音')
    samples = np.frombuffer(pcm, dtype='<i2').astype('float32') / 32768
    del pcm
    model = load_model()
    print('正在本地转写中文…', flush=True)
    result = model.transcribe(samples, language='zh', fp16=False, verbose=False)
    segments = [dict(start=float(s['start']), end=float(s['end']), text=s['text'].strip())
                for s in result['segments'] if s['text'].strip()]
    if not segments:
        raise ValueError('未识别到对白，请核对音轨、音量和语言')
    dest.mkdir(parents=True, exist_ok=False)
    (dest / 'transcript.json').write_text(json.dumps(
        dict(language='zh', model='small', segments=segments),
        indent=2, ensure_ascii=False), encoding='utf-8')
    (dest / 'transcript.txt').write_text(''.join(
        f"[{s['start']:.2f}–{s['end']:.2f}] {s['text']}\n" for s in segments), encoding='utf-8')
    print('[TRANSCRIBED]', len(segments), '段', dest)


def main(args):
    if args in (['setup'], ['check']):
        verify(args == ['setup'])
    elif args and args[0] == 'plan':
        plan(args[1:])
    elif len(args) == 3 and args[0] == 'transcribe':
        transcribe(*args[1:])
    elif len(args) > 1 and args[0] in ('python', 'ffmpeg'):
        exe = sys.executable if args[0] == 'python' else ffmpeg()
        raise SystemExit(subprocess.call([exe, *args[1:]]))
    else:
        raise ValueError('setup | check | plan <原片> [--root 父目录] [--output 新交付目录] | transcribe <原片> <新目录> | ffmpeg ... | python ...')


if __name__ == '__main__':
    try:
        main(sys.argv[1:])
    except Exception as error:
        print('[ERROR]', type(error).__name__, error, file=sys.stderr)
        sys.exit(1)
