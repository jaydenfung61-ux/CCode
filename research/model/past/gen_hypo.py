import json, csv, sys
J=json.load(open('jun.json'))
N=json.load(open('names.json'))
# TMX TSX30 rules applied: on the TSX at the end date with 3+ years of listing history (TSXV graduates: at least 1 year on TSX);
# closing price >= $0.50 and market cap >= $75M at the START date. No end-of-window size test.
FAIL={2009:{"MTY"},2010:{"MTY"},2012:{"ACQ","CJT"},2013:{"CJT"},2014:{"CJT"},2015:{"CJT"},2016:{"WDO"},2017:{"WEED"},2018:{"CRON"}}
lists={};elig={};rows=[]
for b in range(2009,2019):
    a=b-3; ex=FAIL.get(b,set())
    r=sorted([((v[str(b)]/v[str(a)]-1)*100,k) for k,v in J.items() if str(a) in v and str(b) in v and k not in ex],reverse=True)
    elig[str(b)]=len(r); r=r[:30]
    lists[str(b)]=[[i,k,N[k],J[k][str(a)],J[k][str(b)],round(g)] for i,(g,k) in enumerate(r,1)]
    rows+=[[b]+x for x in lists[str(b)]]
json.dump({"lists":lists,"eligible":elig},open('hypo_lists.json','w'))
with open(sys.argv[1],'w',newline='') as f:
    w=csv.writer(f); w.writerow(["list_year","rank","ticker","company","start_close_june","end_close_june","gain_pct"]); w.writerows(rows)
for y in lists: print(y, elig[y], ' '.join(f"{x[1]}:{x[5]}" for x in lists[y][:6]), '... 30th', lists[y][-1][5])
