"""Would yearly deaths by age have given the answers we already know? Exploratory; see YEARLY_DATA.md.
Needs Downloaded Sources/hmd/annual_1876_1905.csv: HMD Deaths_1x1 and Exposures_1x1 for NOR and DNK, summed to under 1, 20+ (to 59), 60+ and all ages."""
import sys,json,os,numpy as np,pandas as pd
sys.path[:0]=[os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
import confirmatory as C, denominators as N
def getHMD(c):
    d=pd.read_csv(C.HERE+"/Downloaded Sources/hmd/annual_1876_1905.csv"); return d[d.country==c].set_index("y")
def excess(d,e,years,base,trend):
    r=np.log(d/e); X=lambda y:np.column_stack([np.ones(len(y)),np.array(y)-1890]) if trend else np.ones((len(y),1))
    b=np.linalg.lstsq(X(base),r.loc[base].values,rcond=None)[0]; res=r.loc[base].values-X(base)@b; sd=np.sqrt((res**2).sum()/(len(base)-X(base).shape[1]))
    mu=np.exp(X(years)@b); return pd.Series((np.exp(r.loc[years].values)-mu)*1e4,years), sd*mu.mean()*1e4, pd.Series(d.loc[years].values-mu*e.loc[years].values,years)
def show(n,D,base,trend,tag):
    ys=[y for y in range(1890,1896) if y in D.index]
    r6,s6,x6=excess(D.d60,D.e60,ys,base,trend); ra,sa,xa=excess(D.dall,D.eall,ys,base,trend)
    k=r6.drop(1890).idxmax(); print(f"{n:9} {tag:12} 60+ excess/10k:"," ".join(f"{y}:{v:+.0f}" for y,v in r6.items()),f"| noise sd {s6:.0f} | H1 {'met' if r6[k]>1.5*max(r6[1890],0) else 'no'} ({k}) | 60+ share 1890 {x6[1890]/xa[1890]:.2f} -> later {x6.drop(1890)[xa.drop(1890)>0].sum()/xa.drop(1890)[xa.drop(1890)>0].sum():.2f}")
print("KNOWN (rule): Norway 25->83 met 3.4x; Denmark 35->222 met 6.4x; Berlin 51->82 met 1.6x; Munich 54->56 no; Dresden 64->27 no; London 34->123 met")
H={"Norway":getHMD("NOR"),"Denmark":getHMD("DNK")}
for n,D in H.items():
    show(n,D,list(range(1880,1890))+list(range(1896,1906)),True,"long trend"); show(n,D,list(range(1880,1890)),True,"1880-89 tr"); show(n,D,[1886,1887,1888,1889],False,"1886-89 mean")
def yr(x):
    x=x.copy(); x["y"]=x.date.dt.year; g=x.groupby("y"); D=pd.DataFrame(dict(d60=g["60p"].sum(),dall=g["all"].sum(),e60=g.pop_60p.mean(),eall=g.pop_all.mean(),n=g.size())); return D
for c in ("Berlin","Muenchen","Dresden","Breslau","Hamburg"):
    D=yr(C.city_frame(c)); D=D[D.n==12]; b=[y for y in (1886,1887,1888,1889) if y in D.index]; show(c,D,b,False,"1886-89 mean")
d=pd.read_stata(C.HERE+"/Downloaded Sources/mortality_by_cause_weekly_data.dta"); d["date"]=pd.to_datetime(d.date); d=d[(d.date>="1880-01-01")&(d.date<"1897")]
a=d[d.category=="ALL_CAUSES"]; g=a.groupby(a.date.dt.year); w=g.date.nunique(); L=pd.DataFrame(dict(d60=g.age_60_plus.sum()/w*52.18,dall=g.age_all.sum()/w*52.18))
P=pd.Series({y:N.hanlon_bands(y) for y in range(1884,1897)}); L=L.loc[1884:1896]; L["e60"]=[P[y]["age_60_plus"] for y in L.index]; L["eall"]=[sum(v for k,v in P[y].items() if k in("age_0_1","age_1_5","age_5_20","age_20_40","age_40_60","age_60_plus")) for y in L.index]
show("London",L,[1886,1887,1888,1889],False,"1886-89 mean")
i=d[d.cause.astype(str).str.upper().str.contains("INFLU")]; print(i.cause.unique())
q=i.groupby(i.date.dt.year)[["age_all","age_0_1","age_20_40","age_60_plus","age_65_plus"]].sum().loc[1888:]; q["share60"]=(q.age_60_plus/q.age_all).round(3); print("London, deaths LABELLED influenza by year\n",q.to_string())
J=json.load(open(C.HERE+"/excess_london_all.json")); print("London EXCESS 60+ share by wave",{k:round(J["age_60_plus"][k]["excess"]/J["age_all"][k]["excess"],2) for k in J["age_all"] if k[0]=="W"})
