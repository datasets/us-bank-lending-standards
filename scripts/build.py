#!/usr/bin/env python3
"""Are US banks making it harder to borrow, and are customers asking for more or less? Net share of banks, quarterly since
1990, from the Federal Reserve Board's Senior Loan Officer Opinion Survey (SLOOS). Standard library only.

python3 scripts/build.py            fetch, save in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
Then python3 scripts/guard.py ... (see .github/workflows/update.yml) compares with the published version.
"""
import csv, datetime, gzip, io, sys, time, urllib.request, zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
URL = 'https://www.federalreserve.gov/releases/sloos/data/FRB_SLOOS_xml.zip'
RAW = ROOT / 'archive' / 'sloos-series.csv.gz'
S_, D_ = 'net percentage of domestic banks tightening standards ', 'net percentage of domestic banks reporting stronger demand '
W = ", weighted by banks' outstanding loan balances by category"
# column: (letters in the Board's series name, what its description says, first survey in the file)
COLS = {'tighter_all_loans': ('MOS_XWB', S_ + 'across loan categories' + W, '1991-09-30'), 'tighter_businesses': ('MBS_XWB', S_ + 'on business loans' + W, '1991-09-30'), 'tighter_households': ('MHS_XWB', S_ + 'on household loans' + W, '1991-09-30'), 'tighter_large_firms': ('CILS', S_ + 'for c&i loans to large and middle-market firms', '1990-06-30'), 'tighter_small_firms': ('CISS', S_ + 'for c&i loans to small firms', '1990-06-30'),
        'tighter_commercial_property': ('RCSN', S_ + 'for commercial real estate loans secured by nonfarm nonresidential structures', '2013-12-31'), 'tighter_construction': ('RCSC', S_ + 'for commercial real estate loans with construction & land development purposes', '2013-12-31'),
        'tighter_mortgages': ('HMSE', S_ + 'for gse-eligible mortgage loans', '2015-03-31'), 'tighter_credit_cards': ('CLCS', S_ + 'for credit card loans', '1996-03-31'), 'tighter_car_loans': ('CLAS', S_ + 'for auto loans', '2011-06-30'),
        'demand_all_loans': ('MOD_XWB', D_ + 'across loan categories' + W, '1991-12-31'), 'demand_businesses': ('MBD_XWB', D_ + 'for business loans' + W, '1991-12-31'), 'demand_households': ('MHD_XWB', D_ + 'for household loans' + W, '1991-12-31'), 'demand_large_firms': ('CILD', D_ + 'for c&i loans from large and middle-market firms', '1991-12-31'), 'demand_small_firms': ('CISD', D_ + 'for c&i loans from small firms', '1991-12-31'),
        'demand_commercial_property': ('RCDN', D_ + 'for commercial real estate loans secured by nonfarm nonresidential structures', '2013-12-31'), 'demand_construction': ('RCDC', D_ + 'for commercial real estate loans with construction & land development purposes', '2013-12-31'),
        'demand_mortgages': ('HMDE', D_ + 'for gse-eligible mortgage loans', '2015-03-31'), 'demand_credit_cards': ('CLCD', D_ + 'for credit card loans', '2011-06-30'), 'demand_car_loans': ('CLAD', D_ + 'for auto loans', '2011-06-30')}
WANT = {f'SUBLPD{k}_N.Q': (c, said) for c, (k, said, _) in COLS.items()}
live = '--offline' not in sys.argv
if live:
    req = urllib.request.Request(URL, headers={'User-Agent': 'DataHub (+https://datahub.io)'})
    for i in range(5):
        try: raw = urllib.request.urlopen(req, timeout=180).read(); break
        except OSError:
            if i == 4: raise
            time.sleep(10 * (i + 1))
    t = io.StringIO(); w = csv.writer(t, lineterminator='\n'); w.writerow(['series', 'quarter_end', 'value'])
    for _, e in ET.iterparse(zipfile.ZipFile(io.BytesIO(raw)).open('sloos_data.xml')):
        if e.tag.endswith('}Series'):
            s = e.get('SERIES_NAME')
            if s in WANT:
                said = ' '.join(' '.join(x.text or '' for x in e.iter() if x.tag.endswith('AnnotationText')).lower().split())
                assert (said + ' ').startswith(WANT[s][1] + ' ') and e.get('UNIT') in ('Percentage', 'Percent'), ('series now says something else', s, said, e.get('UNIT'))
                w.writerows([s, o.get('TIME_PERIOD'), o.get('OBS_VALUE')] for o in e if o.tag.endswith('}Obs') and o.get('OBS_STATUS') != 'ND')
            e.clear()
    RAW.parent.mkdir(exist_ok=True); RAW.write_bytes(gzip.compress(t.getvalue().encode(), 9, mtime=0))
V = {}
for r in csv.DictReader(io.StringIO(gzip.decompress(RAW.read_bytes()).decode())):
    k = WANT[r['series']][0], r['quarter_end']; assert k not in V and k[1][5:] in ('03-31', '06-30', '09-30', '12-31') and -100 <= float(r['value']) <= 100, r; V[k] = r['value']
quarters = sorted({q for _, q in V}); n = lambda q: int(q[:4]) * 4 + int(q[5:7]) // 3
assert quarters[0] == '1990-06-30' and len(quarters) >= 147 and all(n(b) - n(a) == 1 for a, b in zip(quarters, quarters[1:])), ('surveys missing', quarters[0], len(quarters))
for c, (_, _, first) in COLS.items():
    gone = [q for q in quarters if q >= first and (c, q) not in V]; assert not gone and min(q for x, q in V if x == c) == first, ('hole or wrong start', c, gone)
if live: assert (datetime.date.today() - datetime.date.fromisoformat(quarters[-1])).days <= 80, ('source has stopped', quarters[-1])
rows = [{'survey': f'{q[:4]}-{int(q[5:7]) - 2:02d}-01', **{c: f'{float(V[c, q]) + 0:.1f}'.replace('-0.0', '0.0') if (c, q) in V else '' for c in COLS}} for q in quarters]
with open(ROOT / 'data' / 'quarterly.csv', 'w', newline='') as h: w = csv.DictWriter(h, list(rows[0]), lineterminator='\n'); w.writeheader(); w.writerows(rows)
print(len(rows), 'surveys to', rows[-1])
