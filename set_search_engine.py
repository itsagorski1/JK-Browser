import os
from pathlib import Path

file = open(file=Path('browser.conf'),mode='wt')

file_inside = file.read()
print(file_inside)
