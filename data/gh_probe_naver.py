import requests,urllib.parse,re,json,os,time
H={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36','Accept-Language':'ko-KR,ko;q=0.9'}
q=urllib.parse.quote('코믹스아트 블루 아카이브')
U=['https://search.shopping.naver.com/search/all?query='+q,'https://msearch.shopping.naver.com/search/all?query='+q,
'https://smartstore.naver.com/comicsart','https://smartstore.naver.com/comics-art','https://smartstore.naver.com/comicsartshop']
out=[]
for u in U:
    try:
        r=requests.get(u,headers=H,timeout=30);t=r.text
        out.append(dict(url=u,status=r.status_code,final=r.url[:150],len=len(t),has_ca='코믹스아트' in t,captcha=bool(re.search(r'captcha|보안 확인|접속이 일시적으로 제한|비정상적인 접근|challenge',t,re.I)),title=(re.search(r'<title>(.*?)</title>',t,re.S) or [None,''])[1][:80],price_hits=len(re.findall(r'"price"\s*:\s*"?\d',t))))
    except Exception as e:out.append(dict(url=u,err=repr(e)[:150]))
    time.sleep(3)
json.dump(out,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'raw','probe_naver.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(json.dumps(out,ensure_ascii=False,indent=1))
