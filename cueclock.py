"""Inspect SRT start times without printing or storing subtitle text."""
import argparse
import csv
import re
from pathlib import Path

TIMING = re.compile(r'^(\d{2,}):([0-5]\d):([0-5]\d)[,.](\d{3})\s+-->\s+\d{2,}:[0-5]\d:[0-5]\d[,.]\d{3}\b', re.M)

def starts(text):
    for parts in TIMING.findall(text):
        h, m, s, ms = map(int, parts)
        yield ((h * 60 + m) * 60 + s) * 1000 + ms

def marks(t):
    """Whole-second destinations for a start time in milliseconds."""
    if t < 0:
        raise ValueError("negative start")
    return {'floor': t // 1000, 'nearest': (t + 500) // 1000,
            'ceiling': (t + 999) // 1000}

def report(label, times):
    if not times:
        raise ValueError("no readable cue starts")
    for method in marks(0):
        errors = [1000 * marks(t)[method] - t for t in times]
        print(f'{label:10} {method:8} {len(times):4} {sum(e > 0 for e in errors):4} '
              f'{max(0, max(errors)):5} {sum(map(abs, errors))/len(times):7.1f}')

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('file', type=Path, help='SRT or sample CSV with clip,start_ms')
    args = ap.parse_args()
    groups = {}
    with args.file.open(encoding='utf-8-sig') as f:
        if args.file.suffix.lower() == '.csv':
            for row in csv.DictReader(f):
                groups.setdefault(row['clip'], []).append(int(row['start_ms']))
        else:
            groups['input'] = list(starts(f.read()))
    print('clip       method      n late   max     MAE  (ms)')
    for label, times in groups.items():
        report(label, times)
    if len(groups) > 1:
        report('pooled', [t for group in groups.values() for t in group])

if __name__ == '__main__':
    main()
