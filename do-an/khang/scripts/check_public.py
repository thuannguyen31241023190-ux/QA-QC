"""HTTP/API verification. Password stays in process environment; never logs tokens.
Run with bundled Python and BRANCHFLOW_DEMO_PASSWORD set through a private channel.
Creates at most one order; only that order may be adjusted/reported/cancelled.
Does not modify accounts, catalog, assignments, stock, or database configuration.
"""
import copy, csv, hashlib, http.cookiejar, json, os, re, sys, time
from datetime import datetime, timezone, timedelta
from pathlib import Path
from urllib.request import Request, build_opener, HTTPCookieProcessor
from urllib.error import HTTPError, URLError

API = 'https://branchflow-team-api-khang153.azurewebsites.net'
WEB = 'https://branchflow-team-web-khang153.azurewebsites.net'
OUT = Path(__file__).resolve().parents[1] / 'evidence' / '2026-11-22'
if (OUT / 'results.json').exists():
    OUT = OUT / 'runs' / datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
OUT.mkdir(parents=True, exist_ok=True)
PASSWORD = os.environ.pop('BRANCHFLOW_DEMO_PASSWORD')
rows, fixtures, tokens = [], {}, {}
started = datetime.now(timezone.utc).isoformat()
accounts = {'EMPLOYEE':'demo.employee.a','BRANCH_ADMIN':'demo.branchadmin.01',
            'SYSTEM_ADMIN':'demo.systemadmin','OWNER':'demo.owner'}
opener = build_opener()

def call(method, path, role=None, body=None, base=API, client=opener, raw=False):
    headers={'Accept':'application/json','User-Agent':'BranchFlow-SQA-Khang-HTTP/1.0'}
    if role: headers['Authorization']='Bearer '+tokens[role]
    data=None
    if body is not None:
        data=(body if raw else json.dumps(body,ensure_ascii=False)).encode()
        headers['Content-Type']='application/json'
    t=time.monotonic()
    try:
        res=client.open(Request(base+path,data=data,headers=headers,method=method),timeout=45)
    except HTTPError as e: res=e
    except (URLError,TimeoutError) as e: return 0, {'networkError':type(e).__name__}, {}, round((time.monotonic()-t)*1000)
    text=res.read().decode('utf-8','replace')
    try: parsed=json.loads(text)
    except ValueError: parsed=text
    return res.status,parsed,dict(res.headers),round((time.monotonic()-t)*1000)

def record(name, group, method, path, role, expected, actual, passed, payload=None, status=''):
    row={'id':f'KH-{len(rows)+1:03}','name':name,'group':group,'method':method,'path':path,
         'role':role or 'ANONYMOUS','expected':str(expected),'actual':str(actual),
         'result':status or ('PASS' if passed else 'FAIL'),'checkedAtUtc':datetime.now(timezone.utc).isoformat()}
    if payload is not None: row['request']=payload
    rows.append(row)
    print(row['id'],row['result'],name,flush=True)
    save()
    return row

def test(name,group,method,path,role,expected,body=None,base=API):
    r=call(method,path,role,body,base)
    row=record(name,group,method,path,role,expected,r[0] if r[0] else 'Network error',r[0]==expected,body,status='BLOCKED' if r[0]==0 else '')
    row['elapsedMs']=r[3]
    if isinstance(r[1],dict) and r[0]>=400:
        row['responseProblem']={k:v for k,v in r[1].items() if k in ('status','title','detail','errors')}
    if r[0]==0: row['networkError']=r[1]
    save()
    return r

def check(name,group,expected,actual,ok):
    return record(name,group,'ASSERT','captured-response',None,expected,actual,ok)

def save():
    report={'startedAtUtc':started,'checkedAtUtc':datetime.now(timezone.utc).isoformat(),
      'sourceReferenceSha':'a7f0115b3fd8ac862bf6bceaa0c6ee6f420d6e76',
      'deployedSha':'UNCONFIRMED','webBaseUrl':WEB,'apiBaseUrl':API,
      'scope':'HTTP/API technical checks only; no browser UI acceptance or stakeholder UAT',
      'results':rows,'fixtures':fixtures}
    (OUT/'results.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    fields=['id','group','name','role','method','path','expected','actual','result','checkedAtUtc']
    with (OUT/'test-results.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(rows)

created_id=None
try:
    web=test('Web login returns HTML over HTTPS','Web','GET','/login',None,200,base=WEB)
    check('Login form and CSRF token present in HTML','Web','login form + verification token',
          'present' if 'branchflow-login' in str(web[1]) and '__RequestVerificationToken' in str(web[1]) else 'missing',
          'branchflow-login' in str(web[1]) and '__RequestVerificationToken' in str(web[1]))
    fixtures['webLoginHtmlSha256']=hashlib.sha256(str(web[1]).encode()).hexdigest()
    test('Management requires authentication','Auth','GET','/api/management/branches',None,401)
    test('Current identity requires authentication','Auth','GET','/api/auth/me',None,401)
    test('Menu requires authentication','Auth','GET','/api/order-menu?branchId=1',None,401)
    for role,user in accounts.items():
        s,b,h,ms=call('POST','/api/auth/login',body={'username':user,'password':PASSWORD})
        if s==429:
            record('Login rate limit '+role,'Auth','POST','/api/auth/login',role,'retry after window',429,False,status='BLOCKED')
            time.sleep(55)
            s,b,h,ms=call('POST','/api/auth/login',body={'username':user,'password':PASSWORD})
        loginrow=record('Login '+role,'Auth','POST','/api/auth/login',role,200,s if s else 'Network timeout',s==200,status='BLOCKED' if s==0 else '')
        loginrow['elapsedMs']=ms
        if s==0: loginrow['networkError']=b
        if s!=200 or not b.get('accessToken'): continue
        tokens[role]=b['accessToken']
        me=test('Identity '+role,'Auth','GET','/api/auth/me',role,200)
        check('Identity role matches '+role,'Auth',role,me[1].get('role'),me[1].get('role')==role)
        fixtures.setdefault('accounts',[]).append({'username':user,'role':me[1].get('role'),'userId':me[1].get('userId')})
    if len(tokens)!=4: raise RuntimeError('Not all four roles authenticated; dependent checks stopped')
    branchdata={}
    for role in accounts:
        r=test('Accessible management branches '+role,'Scope','GET','/api/management/branches',role,200)
        branchdata[role]=r[1]
        fixtures.setdefault('branchScopes',{})[role]=[{'id':b['id'],'code':b['code']} for b in r[1]]
    branches=branchdata['SYSTEM_ADMIN']; own=next(b for b in branches if b['code']=='BF-DEMO-01')['id']; other=next(b for b in branches if b['code']=='BF-DEMO-02')['id']
    fixtures['ownBranchId']=own; fixtures['outsideBranchId']=other
    for role in ('EMPLOYEE','BRANCH_ADMIN'):
        check('Single branch scope '+role,'Scope','BF-DEMO-01',','.join(b['code'] for b in branchdata[role]),len(branchdata[role])==1 and branchdata[role][0]['id']==own)
        test('Outside branch stock denied '+role,'Scope','GET',f'/api/management/branches/{other}/stock',role,403)
    test('Owner cannot read account management','Scope','GET','/api/management/users','OWNER',403)
    test('Employee cannot read account management','Scope','GET','/api/management/users','EMPLOYEE',403)
    test('Owner cannot create branch','Scope','POST','/api/management/branches','OWNER',403,{'code':'','name':'','address':'','isActive':False})
    test('Branch admin cannot create assignment','Scope','POST','/api/management/assignments','BRANCH_ADMIN',403,{'userId':0,'branchId':0})
    for role in ('OWNER','SYSTEM_ADMIN','BRANCH_ADMIN'):
        test('Only Employee can create order '+role,'Scope','POST','/api/orders',role,403,{'branchId':0,'items':[]})
    test('Menu missing branch rejected','Input','GET','/api/order-menu','EMPLOYEE',400)
    test('Menu invalid branch rejected','Input','GET','/api/order-menu?branchId=0','EMPLOYEE',400)
    test('Menu outside branch denied','Scope','GET',f'/api/order-menu?branchId={other}','EMPLOYEE',403)
    mr=test('Employee menu own branch','Menu','GET',f'/api/order-menu?branchId={own}','EMPLOYEE',200)
    menu=mr[1]; products=[p for c in menu['categories'] for p in c['products']]; tops=[t for g in menu['toppingGroups'] for t in g['toppings']]
    prod=next(p for p in products if p['productSizes']); size=prod['productSizes'][0]; top=next((t for t in tops if t['maxQuantity']>=1),None)
    fixtures['menuSummary']={'products':len(products),'toppings':len(tops),'noteGroups':len(menu['noteGroups'])}
    fixtures['selectedData']={'productId':prod['id'],'productName':prod['name'],'productSize':size,'topping':top}
    fixture_items=[{'productSizeId':size['id'],'quantity':1,'toppings':[],'noteOptionIds':[]}]
    valid={'branchId':own,'items':fixture_items}
    bad=[('Branch zero',{'branchId':0,'items':[]}),('Empty cart',{'branchId':own,'items':[]}),('Null item list',{'branchId':own,'items':None}),
      ('Null cart item',{'branchId':own,'items':[None]}),('Missing product size',{'branchId':own,'items':[dict(fixture_items[0],productSizeId=0)]}),
      ('Quantity zero',{'branchId':own,'items':[dict(fixture_items[0],quantity=0)]}),('Quantity negative',{'branchId':own,'items':[dict(fixture_items[0],quantity=-1)]}),
      ('Quantity above 999',{'branchId':own,'items':[dict(fixture_items[0],quantity=1000)]}),('More than 100 lines',{'branchId':own,'items':fixture_items*101}),
      ('Unknown client price field',dict(valid,price=1)),('Unknown line price field',{'branchId':own,'items':[dict(fixture_items[0],unitPrice=1)]}),
      ('Unknown note ID',{'branchId':own,'items':[dict(fixture_items[0],noteOptionIds=[2147483647])]}),
      ('Null topping list',{'branchId':own,'items':[dict(fixture_items[0],toppings=None)]})]
    if top:
        bad.extend([('Four toppings per cup',{'branchId':own,'items':[dict(fixture_items[0],toppings=[{'toppingId':top['id'],'quantity':4}])]}),
          ('Duplicate topping',{'branchId':own,'items':[dict(fixture_items[0],toppings=[{'toppingId':top['id'],'quantity':1}]*2)]})])
    for name,body in bad: test(name+' rejected','Input','POST','/api/orders','EMPLOYEE',400,body)
    test('Order outside branch denied','Scope','POST','/api/orders','EMPLOYEE',403,dict(valid,branchId=other))
    test('Own order list','Orders','GET','/api/orders/mine','EMPLOYEE',200)
    test('Oversized order search rejected','Input','GET','/api/orders/mine?keyword='+'a'*101,'EMPLOYEE',400)
    stock=test('Read stock before sale','Inventory','GET',f'/api/management/branches/{own}/stock','EMPLOYEE',200)[1]
    fixtures['stockBefore']=[{'ingredientId':s['ingredientId'],'quantity':s['quantity']} for s in stock]
    today=datetime.now(timezone(timedelta(hours=7))).date().isoformat(); revpath=f'/api/management/revenue?branchId={own}&from={today}&to={today}'
    before=test('Revenue before test order','Revenue','GET',revpath,'OWNER',200)[1]
    fixtures['revenueBefore']=before
    if top: valid['items'][0]['toppings']=[{'toppingId':top['id'],'quantity':1}]
    expected_total=size['price']+(top['unitPrice'] if top else 0)
    created=test('Create one synthetic test order','Orders','POST','/api/orders','EMPLOYEE',201,valid)
    if created[0]!=201: raise RuntimeError('Order creation failed; later mutation checks not run')
    order=created[1]; created_id=order['id']; fixtures['createdOrder']=order
    check('Server calculates catalog price','Orders',expected_total,order['totalAmount'],order['totalAmount']==expected_total)
    check('Business date uses UTC plus seven','Orders',today,order['businessDate'],order['businessDate']==today)
    detail=test('Read own new order','Orders','GET',f'/api/orders/{created_id}','EMPLOYEE',200)
    check('Order snapshot retains product name','Orders',prod['name'],detail[1]['items'][0]['productName'],detail[1]['items'][0]['productName']==prod['name'])
    afterstock=test('Read stock after sale','Inventory','GET',f'/api/management/branches/{own}/stock','EMPLOYEE',200)[1]
    sb={s['ingredientId']:s['quantity'] for s in stock}; sa={s['ingredientId']:s['quantity'] for s in afterstock}
    check('Sale does not automatically deduct inventory','Inventory','stock unchanged','unchanged' if sb==sa else 'changed',sb==sa)
    reportpath=f'/api/orders/{created_id}/report'
    test('Blank order report reason rejected','Input','POST',reportpath,'EMPLOYEE',400,{'reason':' '})
    test('Report own synthetic order','Reports','POST',reportpath,'EMPLOYEE',200,{'reason':'SQA-KH-20261122 technical test on own synthetic order'})
    test('Duplicate pending report blocked','Reports','POST',reportpath,'EMPLOYEE',409,{'reason':'SQA-KH-20261122 duplicate-check'})
    own_after_report=test('Report leaves sale completed','Reports','GET',f'/api/orders/{created_id}','EMPLOYEE',200)[1]
    check('Report leaves status and total unchanged','Reports','COMPLETED and unchanged total',f"{own_after_report['status']} {own_after_report['totalAmount']}",own_after_report['status']=='COMPLETED' and own_after_report['totalAmount']==expected_total)
    q=test('Admin sees pending reports','Reports','GET',f'/api/management/orders/reported?branchId={own}','BRANCH_ADMIN',200)[1]
    check('New report appears in admin queue','Reports',created_id,[x['id'] for x in q],any(x['id']==created_id for x in q))
    adminpath=f'/api/management/orders/{created_id}'
    managed=test('Admin reads test order','Orders','GET',adminpath,'BRANCH_ADMIN',200)[1]
    rv=managed['rowVersion']; itemid=managed['items'][0]['id']
    test('Blank adjustment reason rejected','Input','PUT',adminpath,'BRANCH_ADMIN',400,{'reason':' ','rowVersion':rv,'items':[{'itemId':itemid,'quantity':2}]})
    test('Admin adjusts quantity on test order','Orders','PUT',adminpath,'BRANCH_ADMIN',200,{'reason':'SQA-KH-20261122 quantity verification','rowVersion':rv,'items':[{'itemId':itemid,'quantity':2}]})
    test('Stale adjustment version rejected','Concurrency','PUT',adminpath,'BRANCH_ADMIN',409,{'reason':'SQA-KH-20261122 stale version verification','rowVersion':rv,'items':[{'itemId':itemid,'quantity':2}]})
    adjusted=test('Read adjusted order','Orders','GET',adminpath,'BRANCH_ADMIN',200)[1]
    check('Adjusted total uses saved snapshot','Orders',expected_total*2,adjusted['totalAmount'],adjusted['totalAmount']==expected_total*2)
    check('Adjustment resolves pending report','Reports',False,adjusted['hasPendingReport'],adjusted['hasPendingReport'] is False)
    rev=test('Revenue includes adjusted test sale','Revenue','GET',revpath,'OWNER',200)[1]
    amount=lambda a:sum(x['amount'] for x in a)
    check('Revenue delta equals adjusted order','Revenue',expected_total*2,amount(rev)-amount(before),amount(rev)-amount(before)==expected_total*2)
    test('Owner cannot cancel test order','Scope','POST',adminpath+'/cancel','OWNER',403,{'reason':'SQA-KH-20261122 deny','rowVersion':adjusted['rowVersion']})
    test('Blank cancellation reason rejected','Input','POST',adminpath+'/cancel','BRANCH_ADMIN',400,{'reason':' ','rowVersion':adjusted['rowVersion']})
    cancelled=test('Cancel only this run synthetic order','Orders','POST',adminpath+'/cancel','BRANCH_ADMIN',200,{'reason':'SQA-KH-20261122 cleanup own synthetic test order','rowVersion':adjusted['rowVersion']})
    final=test('Read cancelled test order','Orders','GET',adminpath,'BRANCH_ADMIN',200)[1]
    fixtures['finalOrder']={k:final[k] for k in ('id','code','status','totalAmount','hasPendingReport','history')}
    check('Cancellation retained audit history','Orders','CANCELLED and at least two history rows',f"{final['status']} history={len(final['history'])}",final['status']=='CANCELLED' and len(final['history'])>=2)
    test('Cancelled order cannot be reported','Reports','POST',reportpath,'EMPLOYEE',409,{'reason':'SQA-KH-20261122 cancelled-state guard'})
    endrev=test('Revenue after cancellation','Revenue','GET',revpath,'OWNER',200)[1]
    check('Cancelled order excluded from revenue','Revenue',amount(before),amount(endrev),amount(before)==amount(endrev))
    fixtures['revenueAfterCancellation']=endrev
    test('Cancelled order cannot be adjusted','Orders','PUT',adminpath,'BRANCH_ADMIN',409,{'reason':'SQA-KH-20261122 cancelled-state guard','rowVersion':final['rowVersion'],'items':[{'itemId':itemid,'quantity':1}]})
except Exception as e:
    fixtures['runnerError']=type(e).__name__+': '+str(e)
    print(fixtures['runnerError'],flush=True)
finally:
    if created_id and 'finalOrder' not in fixtures:
        fixtures['cleanupRequiredOrderId']=created_id
    for role in list(tokens):
        try:
            test('Logout '+role,'Auth','POST','/api/auth/logout',role,204)
            test('Revoked token denied '+role,'Auth','GET','/api/auth/me',role,401)
        except Exception: fixtures.setdefault('logoutErrors',[]).append(role)
    PASSWORD=''; tokens.clear(); save()
    print(json.dumps({'cases':len(rows),'results':{s:sum(r['result']==s for r in rows) for s in ('PASS','FAIL','BLOCKED')},'output':str(OUT)},ensure_ascii=False))
