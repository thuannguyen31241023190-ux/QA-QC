"""Retest the ambiguous response on this run's cancelled order; HTTP Web form checks.
No tokens, password or CSRF values are written to evidence.
"""
import json, os, re, time, http.cookiejar
from datetime import datetime,timezone
from pathlib import Path
from urllib.request import Request, build_opener, HTTPCookieProcessor
from urllib.error import HTTPError,URLError
from urllib.parse import urlencode, urlsplit
ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/'evidence'/'2026-11-22'
WEB='https://branchflow-team-web-khang153.azurewebsites.net'; API='https://branchflow-team-api-khang153.azurewebsites.net'
password=os.environ.pop('BRANCHFLOW_DEMO_PASSWORD'); result=[]
def req(client,url,body=None,headers=None):
    try: r=client.open(Request(url,data=body,headers=headers or {}),timeout=40)
    except HTTPError as e:r=e
    except (URLError,TimeoutError) as e:return 0,'',url,{},type(e).__name__
    return r.status,r.read().decode('utf8','replace'),r.url,dict(r.headers),None
def log(id,name,expected,actual,ok,extra=None):
    row=dict(id=id,name=name,expected=str(expected),actual=str(actual),result='PASS' if ok else 'FAIL',checkedAtUtc=datetime.now(timezone.utc).isoformat())
    if extra:row.update(extra)
    result.append(row); print(id,row['result'],name,flush=True)
    (OUT/'retest-and-web.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf8')
c=build_opener(); s,b,_,_,e=req(c,API+'/api/auth/login',json.dumps({'username':'demo.employee.a','password':password}).encode(),{'Content-Type':'application/json'})
log('RT-001','Employee API session for retest',200,s,s==200)
if s==200:
    token=json.loads(b)['accessToken']; h={'Authorization':'Bearer '+token,'Content-Type':'application/json'}
    prior=json.loads((OUT/'results.json').read_text(encoding='utf8')); oid=prior['fixtures']['createdOrder']['id']
    s,b,_,_,e=req(c,API+f'/api/orders/{oid}/report',json.dumps({'reason':'SQA-KH-20261122 retest cancelled-state guard'}).encode(),h)
    log('RT-002','Retest KH-085 cancelled order report rejected',409,s,s==409,{'retests':'KH-085','orderId':oid,'problem':json.loads(b) if s else {'networkError':e}})
    s,b,_,_,e=req(c,API+'/api/auth/logout',b'',h);log('RT-003','Logout API retest session',204,s,s==204)
for role,user,home in [('EMPLOYEE','demo.employee.a','/employee'),('BRANCH_ADMIN','demo.branchadmin.01','/admin'),('SYSTEM_ADMIN','demo.systemadmin','/admin'),('OWNER','demo.owner','/owner')]:
    jar=http.cookiejar.CookieJar(); client=build_opener(HTTPCookieProcessor(jar))
    s,b,u,h,e=req(client,WEB+'/login'); match=re.search(r'name="__RequestVerificationToken" value="([^"]+)"',b)
    if not match:log('WEB-'+role,'Web form token available',True,False,False);continue
    data=urlencode({'_handler':'login','__RequestVerificationToken':match[1],'username':user,'password':password}).encode()
    s,b,u,h,e=req(client,WEB+'/auth/login',data,{'Content-Type':'application/x-www-form-urlencoded'})
    if 'error=rate' in u:
        time.sleep(55);s,b,u,h,e=req(client,WEB+'/auth/login',data,{'Content-Type':'application/x-www-form-urlencoded'})
    path=urlsplit(u).path
    log('WEB-'+role,'HTTP Web login and role landing '+role,home,path,s==200 and path==home,{'httpStatus':s,'note':'SSR HTML only; not interactive browser UI'})
    auth=next((x for x in jar if x.name=='__Host-BranchFlow.Auth'),None)
    if auth:
        log('COOKIE-'+role,'Auth cookie flags '+role,'Secure HttpOnly Lax',{'secure':auth.secure,'HttpOnly':'httponly' in {k.lower() for k in auth._rest},'SameSite':auth._rest.get('samesite',auth._rest.get('SameSite'))},auth.secure and 'httponly' in {k.lower() for k in auth._rest})
    logouttoken=re.search(r'name="__RequestVerificationToken" value="([^"]+)"',b)
    if logouttoken:
        data=urlencode({'__RequestVerificationToken':logouttoken[1]}).encode();s,b,u,h,e=req(client,WEB+'/auth/logout',data,{'Content-Type':'application/x-www-form-urlencoded'})
        log('WEB-LOGOUT-'+role,'HTTP Web logout '+role,'/login',urlsplit(u).path,urlsplit(u).path=='/login')
password=''
