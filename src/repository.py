"""Read Debian package metadata without a package manager."""
import gzip
import lzma
import re
from urllib.request import urlopen


def parse_index(text):
    """Extract Depends and Pre-Depends from Debian control paragraphs."""
    result = {}
    for paragraph in re.split(r'\n\s*\n', text.strip()):
        fields = {}
        key = None
        for line in paragraph.splitlines():
            if line.startswith((' ', '\t')) and key:
                fields[key] += ' ' + line.strip()
            elif ':' in line:
                key, value = line.split(':', 1)
                fields[key] = value.strip()
        if 'Package' in fields:
            result.setdefault(fields['Package'], dependencies(fields))
    return result


def dependencies(fields):
    """Extract all named alternatives; retain only package names."""
    names = []
    for key in ('Pre-Depends', 'Depends'):
        for part in re.split(r'[,|]', fields.get(key, '')):
            match = re.match(r'\s*([a-z0-9][a-z0-9+.-]*)', part)
            if match and match[1] not in names:
                names.append(match[1])
    return names


def fetch_index(url):
    """Download a plain, gzip or xz Packages index."""
    with urlopen(url, timeout=30) as response:
        data = response.read()
    if data.startswith(b'\x1f\x8b'):
        data = gzip.decompress(data)
    elif data.startswith(b'\xfd7zXZ\x00'):
        data = lzma.decompress(data)
    return parse_index(data.decode('utf-8'))
