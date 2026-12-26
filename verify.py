"""Check the inventory, file bytes and Git index. No downloads or upstream code."""
import csv, hashlib, subprocess, sys
from pathlib import Path
from configparser import RawConfigParser

def git(*args):
    return subprocess.check_output(['git', *args], text=True).strip()

def check(condition, message):
    if not condition:
        raise SystemExit(message)

root = Path(__file__).resolve().parent
import os
os.chdir(root)
for line in Path('SHA256SUMS.txt').read_text().splitlines():
    digest, name = line.split('  ', 1)
    check(hashlib.sha256(Path(name).read_bytes()).hexdigest() == digest, name)
with open('RESOURCE_INDEX.csv', encoding='utf-8-sig', newline='') as f:
    rows = list(csv.reader(f))[1:]
with open('sources/lock.csv', encoding='utf-8', newline='') as f:
    lock = list(csv.DictReader(f))
check(len(rows) == len(lock) == len(set(r[2] for r in rows)) == 78, 'catalogue size')
modules = RawConfigParser()
modules.read('.gitmodules')
count = 0
for n, (row, item) in enumerate(zip(rows, lock), 1):
    check(row[0] == item['id'] == str(n) and row[3] == item['original'], str(n))
    path, sha = item['path'], item['commit']
    check(bool(path) == ('未见许可证' not in row[6]), row[2])
    if not path:
        continue
    count += 1
    section = modules['submodule "' + path + '"']
    check(section['path'] == path and section['url'] == item['canonical'] + '.git', path)
    check(git('ls-files', '--stage', '--', path) == '160000 ' + sha + ' 0\t' + path, path)
    if '--checkout' in sys.argv:
        check((Path(path)/'.git').exists() and git('-C', path, 'rev-parse', 'HEAD') == sha, path)
check(count == len(modules.sections()) == 45, 'module count')
print('PASS | 78 records | 45 Git submodules | 33 links | SHA-256 OK')
