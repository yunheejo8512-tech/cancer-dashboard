import csv, json
from pathlib import Path
from collections import Counter
BASE = Path(__file__).resolve().parent
INPUT = BASE / '암_발생자수.csv'
OUTPUT = BASE / '결과.csv'
def load_rows(path):
    with open(path, encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))
def main():
    rows = load_rows(INPUT)
    years = {int(r['연도']) for r in rows}
    types = {r['유형명'].strip() for r in rows}
    trend = sorted((int(r['연도']), int(r['발생건수'].replace(',', ''))) for r in rows if r['유형명'].strip() == '모든 암 All Cancers')
    assert set(y for y,n in trend) == years and len(trend) == len(years)
    peak_year, peak = max(trend, key=lambda x:x[1])
    kpi = dict(K1=len(years), K2=peak, K2_year=peak_year, K3=len(types), K4=round(trend[-1][1]/trend[0][1],2))
    with open(OUTPUT,'w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f); w.writerow(['연도','발생건수']); w.writerows(trend)
    payload = dict(kpi=kpi, trend=[dict(year=y,count=n) for y,n in trend])
    (BASE/'data.js').write_text('window.CANCER_DATA = '+json.dumps(payload,ensure_ascii=False)+';\n',encoding='utf-8')
    print(json.dumps(payload,ensure_ascii=False,indent=2))
if __name__=='__main__': main()
