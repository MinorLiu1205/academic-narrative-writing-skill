"""Build a masked v2.5.0 reading trial or decode a local reader-reference-v2 export."""
import argparse
import json
from pathlib import Path

import comparison
import reader_trial
from comparison import ARMS, IDS, load

DATA = Path(__file__).resolve().parent / 'v2.5.0/held'
SEED = 250030
SCHEMA = 'reader-reference-v2'
EXPORT_FILENAME = 'reader-reference-v2.json'


def assign():
    return comparison.assign(SEED)


def rows(rotation=0, reverse=False):
    return comparison.rows(rotation, reverse, data=DATA, seed=SEED)


def anonymous(reverse=False):
    return {r['id']: r['texts'] for r in rows(reverse=reverse)}


def build(data):
    return reader_trial.build(data, reference=True, reference_export=(SCHEMA, EXPORT_FILENAME))


def unpack(export):
    if not isinstance(export, dict) or export.get('schema') != SCHEMA:
        raise ValueError('expected v2.5.0 open-text trial')
    records = export.get('records')
    if not isinstance(records, list) or len(records) != len(IDS):
        raise ValueError('unexpected records')
    try:
        for r in records:
            if r['status'] not in ('unstarted', 'skipped', 'in_progress', 'completed'):
                raise ValueError('unknown status')
            if r['status'] != 'completed':
                continue
            if (r['answer_locked'] is not True or not isinstance(r['answer'], str)
                    or not isinstance(r['unclear'], bool)):
                raise ValueError('invalid response')
            # Reopening a tab can add repeated codes. New texts still appear in order.
            visits = r['comparison_order']
            if (not isinstance(visits, list) or not visits or visits[0] != r['order'][1]
                    or list(dict.fromkeys([r['first_code'], *visits])) != r['order']):
                raise ValueError('invalid comparison order')
            if not isinstance(r['preference']['codes'], list):
                raise ValueError('invalid selection')
            if (not isinstance(r['ratings'], list)
                    or any(s['burden'] not in (None, 'easy', 'some', 'high') for s in r['ratings'])):
                raise ValueError('invalid ratings')
        return comparison.unpack(export, schema=SCHEMA, version='v2.5.0', data=DATA, seed=SEED)
    except (KeyError, TypeError, IndexError) as exc:
        raise ValueError('malformed reading record') from exc


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('file', type=Path)
    group = cli.add_mutually_exclusive_group()
    group.add_argument('--read-export', action='store_true')
    group.add_argument('--rotation', type=int, choices=[0, 1, 2], default=0)
    args = cli.parse_args()
    try:
        if args.read_export:
            print(json.dumps(unpack(load(args.file)), ensure_ascii=False, indent=2))
        else:
            page = build(rows(args.rotation))
            with args.file.open('x', encoding='utf-8', newline='\n') as f:
                f.write(page)
    except (OSError, ValueError) as exc:
        cli.error(str(exc))


if __name__ == '__main__':
    main()
