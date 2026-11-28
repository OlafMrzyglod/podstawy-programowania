from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

###
# Reads a non-existent file
#

# there is no file with this name on the disk
file_name = BASE_DIR / 'xyz.txt'

with open(file_name) as file:
    content = file.read()
