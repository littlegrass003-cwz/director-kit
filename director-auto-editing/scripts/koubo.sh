#!/bin/sh
set -eu
root=$(CDPATH= cd "$(dirname "$0")" && pwd)
export KOUBO_HOME="${KOUBO_HOME:-$HOME/Library/Application Support/KouboDirector}"
export UV_CACHE_DIR="$KOUBO_HOME/cache" UV_PYTHON_INSTALL_DIR="$KOUBO_HOME/python"
export UV_NO_CONFIG=1 PYTHONUTF8=1 PYTHONDONTWRITEBYTECODE=1 PYTHONNOUSERSITE=1
unset PYTHONHOME PYTHONPATH
py="$KOUBO_HOME/env/bin/python"
uv="$KOUBO_HOME/uv-0.8.22"
if [ "$#" -eq 0 ]; then set -- setup; fi
if [ "$1" = setup ] || [ "$1" = check ]; then
  echo "[Skill] $(dirname "$root")"
  echo "[Environment] $KOUBO_HOME"
fi
if [ "$1" = setup ]; then
  if [ "$(uname -s)-$(uname -m)" != Darwin-arm64 ]; then
    echo "此安装入口适用于 Apple 芯片 Mac。Windows x64 请用 koubo.cmd。" >&2
    exit 2
  fi
  mkdir -p "$KOUBO_HOME"
  if [ ! -x "$uv" ]; then
    echo '[1/4] 下载并校验 uv'
    tmp=$(mktemp -d "$KOUBO_HOME/boot.XXXXXX")
    trap 'rm -f "$tmp/uv.zip" "$tmp/uv"; rmdir "$tmp"' EXIT
    curl -fLSs --retry 2 --max-time 180 -o "$tmp/uv.zip" 'https://files.pythonhosted.org/packages/d7/ca/bf37d86af6e16e45fa2b1a03300784ff3297aa9252a23dfbeaf6e391e72e/uv-0.8.22-py3-none-macosx_11_0_arm64.whl'
    (cd "$tmp"; echo '6706b782ad75662df794e186d16b9ffa4946d57c88f21d0eadfd43425794d1b0  uv.zip' | shasum -a 256 -c -)
    unzip -p "$tmp/uv.zip" uv-0.8.22.data/scripts/uv > "$tmp/uv"
    chmod 755 "$tmp/uv"
    mv "$tmp/uv" "$uv"
    rm -f "$tmp/uv.zip"
    rmdir "$tmp"
    trap - EXIT
  fi
  echo '[2/4] 准备独立的 Python 3.12 环境'
  if [ ! -x "$py" ]; then "$uv" venv --python 3.12 "$KOUBO_HOME/env"; fi
  echo '[3/4] 安装或复用 FFmpeg 和本地转写依赖'
  "$uv" pip install --quiet --python "$py" -r "$root/requirements.txt"
  echo '[4/4] 校验模型并运行推理测试'
fi
if [ ! -x "$py" ]; then echo '[MISSING] 请先运行 sh scripts/koubo.sh setup' >&2; exit 2; fi
exec "$py" "$root/local_tools.py" "$@"
