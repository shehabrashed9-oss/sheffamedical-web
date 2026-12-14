"""Release build: the full site build, then the upload copy in dist/.

    python _src/release.py

1. builds every page (build.py, build_en.py, build_v2.py) as usual;
2. writes dist/ with node _src/release/dist.mjs: HTML, CSS and JS minified, our own scripts lightly
   obfuscated, a copyright header on each file (sources stay readable, only dist/ changes);
3. packs dist/ into dist-upload.zip (text files only: html, css, js, xml, txt, json, .htaccess), the
   file to upload to Hostinger. Add --all to pack images, fonts and videos too (first upload / restore).

First time only: cd _src/release && npm ci
"""
import os
import subprocess
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, '_src')
TEXT = ('.html', '.css', '.js', '.xml', '.txt', '.json', '.htaccess')


def run(*cmd, cwd=ROOT):
    print('>', ' '.join(cmd), flush=True)
    subprocess.run(cmd, cwd=cwd, check=True)


def main():
    py = sys.executable
    for b in ('build.py', 'build_en.py', 'build_v2.py'):
        run(py, os.path.join(SRC, b))
    run('node', 'dist.mjs', ROOT, cwd=os.path.join(SRC, 'release'))
    dist = os.path.join(ROOT, 'dist')
    every = '--all' in sys.argv
    zpath = os.path.join(ROOT, 'dist-upload.zip')
    n = 0
    with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_DEFLATED) as z:
        for d, _, fs in os.walk(dist):
            for f in fs:
                if every or f.lower().endswith(TEXT):
                    p = os.path.join(d, f)
                    z.write(p, os.path.relpath(p, dist).replace(os.sep, '/'))
                    n += 1
    print(f'dist-upload.zip: {n} files, {os.path.getsize(zpath) // 1024} KB')


if __name__ == '__main__':
    main()
