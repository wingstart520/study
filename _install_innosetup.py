import urllib.request
import subprocess
import os
import sys

url = 'https://github.com/jrsoftware/issrc/releases/download/is-6_7_3/innosetup-6.7.3.exe'
dst = os.path.join(os.path.expanduser('~'), 'Downloads', 'innosetup-6.7.3.exe')

print('Downloading Inno Setup 6.7.3...')
urllib.request.urlretrieve(url, dst)
size_mb = os.path.getsize(dst) // 1024 // 1024
print(f'Saved: {dst} ({size_mb} MB)')

print('Installing silently...')
subprocess.run([dst, '/VERYSILENT', '/SUPPRESSMSGBOXES', '/NORESTART'], check=True)
print('Done!')
