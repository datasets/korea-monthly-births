#!/usr/bin/env python3
"""Rebuild frozen Korean vital-statistics tables from committed pdftotext -layout extracts."""
import csv, json, pathlib, re, hashlib
ROOT=pathlib.Path(__file__).resolve().parents[1]
for file, expected in json.loads((ROOT/'source-manifest.json').read_text()).items():
    assert hashlib.sha256((ROOT/file).read_bytes()).hexdigest()==expected, 'Source changed: '+file
a=(ROOT/'archive/births-2025-korean.txt').read_text()
s=(ROOT/'archive/september-2026.txt').read_text()
def page(txt, marker):
    matches=[p for p in txt.split('\f') if marker in p]
    assert len(matches)==1,(marker,len(matches))
    return matches[0]
def rows(txt, n):
    result=[]
    for line in txt.splitlines():
        if re.match(r'^\s*(19|20)\d\d\s+',line):
            v=line.strip().replace(',','').split()
            assert len(v)==n,(n,v)
            result.append(v)
    return result
def write(name, header, data):
    with (ROOT/'data'/name).open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(header);w.writerows(data)
    print(name,len(data))
annual=rows(page(a,'1970              1,006,645'),4)
write('annual-births.csv',['year','births','crude_birth_rate','total_fertility_rate'],annual)
rates=rows(page(a,'1981      2.57'),9)
write('age-specific-fertility.csv',['year','total_fertility_rate','age_15_19','age_20_24','age_25_29','age_30_34','age_35_39','age_40_44','age_45_49'],rates)
pop=rows(page(a,'2015    12,796'),10)
# The page contains a second table of percentage changes: only positive population levels.
pop=[r for r in pop if float(r[1])>100]
write('female-population.csv',['year','age_15_49_thousands','age_15_19_thousands','age_20_24_thousands','age_25_29_thousands','age_30_34_thousands','age_35_39_thousands','age_40_44_thousands','age_45_49_thousands','age_25_39_thousands'],pop)
summary=page(s,'1. 총괄(전국)\n')
annual_vital=[];monthly=[];quarterly=[];year=None
for line in summary.splitlines():
    match=re.match(r'^\s*(?:(20\d\d)(p)?[.년]\s*)?(\d{1,2})?(월|/4)?\s+([-\d,]+)\s+(.*)',line)
    if not match: continue
    yr,prov,period,kind,first,tail=match.groups()
    if yr: year=int(yr)
    vals=[first]+tail.split()
    if len(vals)!=10: continue
    vals=[v.replace(',','') for v in vals]
    if kind=='월': monthly.append([f'{year}-{int(period):02d}']+vals+['provisional' if year==2026 else 'final'])
    elif kind=='/4': quarterly.append([f'{year}-Q{period}']+vals+['provisional' if year==2026 else 'final'])
    else: annual_vital.append([year]+vals)
cols=['births','deaths','natural_change','marriages','divorces','crude_birth_rate','crude_death_rate','natural_change_rate','crude_marriage_rate','crude_divorce_rate']
write('monthly-vital-statistics.csv',['month']+cols+['status'],monthly)
write('quarterly-vital-statistics.csv',['quarter']+cols+['status'],quarterly)
write('annual-vital-statistics.csv',['year']+cols,annual_vital)
# National monthly births table carries published cumulative counts; do not sum rounded monthly estimates.
birth_page=page(s,'2020년        272,337   -30,339')
cumulative=[];year=None
for line in birth_page.splitlines():
    m=re.match(r'^\s*(?:(20\d\d)(p)?\.\s*)?(\d{1,2})월\s+(.+)',line)
    if not m:continue
    yr,prov,mo,tail=m.groups()
    if yr:year=int(yr)
    v=tail.replace(',','').split()
    assert len(v)==8,v
    cumulative.append([f'{year}-{int(mo):02d}',v[0],v[2],v[3],v[4],'provisional' if year==2026 else 'final'])
write('monthly-births-cumulative.csv',['month','births','year_on_year_pct','year_to_date_births','year_to_date_pct','status'],cumulative)
assert len(annual)==56 and len(rates)==45 and len(pop)==11
assert len(monthly)==28 and len(quarterly)==9 and len(annual_vital)==6 and len(cumulative)==28
ad={int(r[0]):int(r[1]) for r in annual}
cd={r[0]:r for r in cumulative}
stats={'jan_sep_2026':int(cd['2026-09'][3]),'jan_sep_2025':int(cd['2025-09'][3]),'jan_sep_change':(int(cd['2026-09'][3])/int(cd['2025-09'][3])-1)*100,'births_2025':ad[2025],'births_2023':ad[2023],'births_2015':ad[2015],'recovered_2015_2023_decline_pct':(ad[2025]-ad[2023])/(ad[2015]-ad[2023])*100,'births_2025_vs_2015_pct':(ad[2025]/ad[2015]-1)*100,'monthly_2026_sum':sum(int(r[1]) for r in monthly if r[0].startswith('2026'))}
(ROOT/'statistics.json').write_text(json.dumps(stats,indent=2)+'\n')
print(json.dumps(stats,indent=2))
