import requests,time,os
from datetime import datetime

t=os.getenv("T")        # Finnhub密钥
p=os.getenv("P")        # Server酱密钥
s=["ENVB","ASPC","HSPO","BDRX","GEV","WVE","GPCR","CVNA","PLTR","TSLA","NVDA","SMCI","MARA","RIOT","ORCL"]

def send(title,text):
    requests.post(f"https://sctapi.ftqq.com/{p}.send",data={"title":title,"desp":text})

r=[]
for x in s:
    try:
        j=requests.get(f"https://finnhub.io/api/v1/quote?symbol={x}&token={t}").json()
        pre=j.get("preMarketPrice")or j["c"]
        prev=j["pc"]
        g=round((pre-prev)/prev*100,1)if prev>0 else 0
        if g>=8:
            tv=f"https://tradingview.com/chart/?symbol={x}"
            r.append(f"**{x}** +{g}% → ${pre:.2f}\n止损{(pre*0.87):.2f}  仓位8%\n[图表]({tv})\n")
        time.sleep(0.3)
    except:pass

if r:
    send(f"盘前最强+{g}%！",f"【{datetime.now().strftime('%m月%d日')} 美股盘前】\n\n"+"\n".join(r))
else:
    send("今日暂无强票","等8点再看")
