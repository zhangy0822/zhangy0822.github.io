#!/usr/bin/env python3
"""Build the academic site and export three pages for offline browser preview."""
import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
LOCAL = ROOT / 'local'
RUNTIME = LOCAL / 'preview-runtime'
PREVIEW = LOCAL / 'preview'
PAGES = {'index.html': 'index.html', 'publications/index.html': 'publications.html', 'cv/index.html': 'cv.html'}


def export_preview(built, output):
    """Keep the existing flat preview filenames and make assets file-safe."""
    output.mkdir(parents=True, exist_ok=True)
    css = (built / 'assets/css/academic.css').read_text(encoding='utf-8')
    for source, target in PAGES.items():
        page = (built / source).read_text(encoding='utf-8')
        for before, after in [('href="/"', 'href="index.html"'),
                              ('href="/publications/"', 'href="publications.html"'),
                              ('href="/cv/"', 'href="cv.html"')]:
            page = page.replace(before, after)
        page = page.replace('<link rel="stylesheet" href="/assets/css/academic.css">', '<style>\n' + css + '\n</style>')
        # The external script works with file://; it reads data already in the page.
        page = page.replace('src="/assets/js/publications.js"', 'src="publications.js"')
        page = re.sub(r'((?:href|src)=["\'])/(images|assets)/', r'\1\2/', page)
        (output / target).write_text(page, encoding='utf-8')
    for folder in ['images', 'assets']:
        if (built / folder).is_dir():
            shutil.copytree(built / folder, output / folder)
    shutil.copy2(built / 'assets/js/publications.js', output / 'publications.js')


def main():
    parser = argparse.ArgumentParser(description='重新生成本地静态预览；不会提交或上传网站。')
    parser.add_argument('--no-open', action='store_true', help='仅生成预览，不自动打开浏览器')
    args = parser.parse_args()
    bundle = RUNTIME / 'gems/bin/bundle'
    if not bundle.is_file() or not (RUNTIME / 'Gemfile.lock').is_file():
        print('未找到本机预览环境。请保留 local/preview-runtime 文件夹；如果已删除，需要重新配置。', file=sys.stderr)
        return 1
    LOCAL.mkdir(exist_ok=True)
    env = os.environ.copy()
    env.update({
        'GEM_HOME': str(RUNTIME / 'gems'),
        'GEM_PATH': str(RUNTIME / 'gems'),
        'GEM_SPEC_CACHE': str(RUNTIME / 'gem-cache'),
        'BUNDLE_USER_HOME': str(RUNTIME / 'bundle'),
        'BUNDLE_GEMFILE': str(RUNTIME / 'Gemfile'),
        'BUNDLE_FROZEN': 'true',
        'RUBYOPT': '-rlogger',
    })
    log = LOCAL / 'preview-build.log'
    print('正在读取已保存的源码并生成静态预览……', flush=True)
    try:
        # Build in an isolated copy so generated files and caches never enter the source.
        with tempfile.TemporaryDirectory(prefix='.preview-work-', dir=LOCAL) as work:
            work = Path(work)
            source, built, output = work / 'source', work / 'built', work / 'preview'
            def ignore_source(directory, names):
                ignored = {'.git', '.DS_Store', '__pycache__', '.sass-cache', '.jekyll-cache'}
                if Path(directory) == ROOT:
                    ignored.update({'local', '_site', 'node_modules', 'vendor', '.bundle'})
                return set(names) & ignored
            shutil.copytree(ROOT, source, ignore=ignore_source)
            with log.open('w', encoding='utf-8') as handle:
                result = subprocess.run(
                    ['/usr/bin/ruby', str(bundle), 'exec', 'jekyll', 'build', '--safe', '--destination', str(built)],
                    cwd=source, env=env, stdout=handle, stderr=subprocess.STDOUT)
            if result.returncode:
                print('生成失败，原来的预览已保留。请检查刚修改的内容。', file=sys.stderr)
                print('详细记录：' + str(log), file=sys.stderr)
                print('\n'.join(log.read_text(encoding='utf-8', errors='replace').splitlines()[-18:]), file=sys.stderr)
                return result.returncode
            export_preview(built, output)
            # Publish only after all three pages and their assets were generated.
            PREVIEW.mkdir(exist_ok=True)
            for item in output.iterdir():
                if item.is_dir():
                    shutil.copytree(item, PREVIEW / item.name, dirs_exist_ok=True)
                else:
                    shutil.copy2(item, PREVIEW / item.name)
        index = PREVIEW / 'index.html'
        print('\n预览已更新：' + str(index), flush=True)
        print('每次保存源码后，再双击一次“生成网站预览.command”即可。')
        print('这是本地预览，未提交或上传到 GitHub。')
        if not args.no_open:
            opened = subprocess.run(['/usr/bin/open', str(index)])
            if opened.returncode:
                print('浏览器未自动打开，请在 Finder 中双击上面的 index.html。')
        return 0
    except (OSError, ValueError) as error:
        print('预览未完成：' + str(error), file=sys.stderr)
        print('详细记录（如已生成）：' + str(log), file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
