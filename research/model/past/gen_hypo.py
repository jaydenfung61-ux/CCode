import json, csv, sys
J=json.load(open('jun.json'))
N=json.load(open('names.json'))
SMALLALL={"PBH","MTY","ENGH","CJT","NFI","DSG","RCH","CAS","LAS.A","KXS","GSY","WDO"}
SMALL={2009:{"AC","CSU","CCL.B","LNR","CFP","BTO","WSP","AQN","SJ","AGI"},2010:{"AC","CSU","CCL.B","BTO","WSP","AQN","SJ"},2011:{"AC","WSP","AQN","SJ"},2012:{"AC","WSP","SJ","PXT","ACQ","IFP"},2013:{"AC","PXT","ACQ","IFP"},2014:{"IFP"},
 2015:{"CJT","MTY","ENGH","NFI"},2016:{"CJT","MTY","ENGH","CAS"},2017:{"CJT","MTY","ENGH"},2018:{"CJT","GSY","WDO","NXE"}}
lists={};elig={};rows=[]
for b in range(2009,2019):
    a=b-3; ex=SMALL[b]|(SMALLALL if b<=2014 else set())
    r=sorted([((v[str(b)]/v[str(a)]-1)*100,k) for k,v in J.items() if str(a) in v and str(b) in v and k not in ex],reverse=True)
    elig[str(b)]=len(r); r=r[:30]
    lists[str(b)]=[[i,k,N[k],J[k][str(a)],J[k][str(b)],round(g)] for i,(g,k) in enumerate(r,1)]
    rows+=[[b]+x for x in lists[str(b)]]
json.dump({"lists":lists,"eligible":elig},open('hypo_lists.json','w'))
with open(sys.argv[1],'w',newline='') as f:
    w=csv.writer(f); w.writerow(["list_year","rank","ticker","company","start_close_june","end_close_june","gain_pct"]); w.writerows(rows)
for y in lists: print(y, elig[y], ' '.join(f"{x[1]}:{x[5]}" for x in lists[y][:6]), '... 30th', lists[y][-1][5])
