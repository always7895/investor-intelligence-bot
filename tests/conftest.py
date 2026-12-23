_A='2026-09-30'
import ipaddress,os,socket,sys;from concurrent.futures import ThreadPoolExecutor;from pathlib import Path;import pytest;sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"));POOL:list=[]
def local(host)->bool:
 h=str(host.decode()if isinstance(host,bytes)else host).strip("[]").split("%")[0].lower()
 try:return host is None or h in("localhost","0.0.0.0")or(lambda ip:(getattr(ip,"ipv4_mapped",None)or ip).is_loopback)(ipaddress.ip_address(h))
 except ValueError:return False
assert[local(h)for h in(None,"[::1]","::ffff:127.0.0.1",b"localhost","127.8.8.8","example.com","10.0.0.1","fe80::1%3")]==[True]*5+[False]*3
def guard(real,host):
 if not local(host):raise socket.gaierror(socket.EAI_NONAME,f"network disabled in tests: {host}")
 return real
checked=lambda real:lambda self,addr:guard(real,addr[0]if isinstance(addr,tuple)and addr else None)(self,addr)
@pytest.fixture(autouse=True,scope="session")
def hermetic_session(tmp_path_factory):
 import v345_collect;b=socket.getaddrinfo
 # without this a test opens the real System One store of the PC it runs on
 with pytest.MonkeyPatch.context()as mp:mp.setenv("II_FAST_CACHE_DIR",str(tmp_path_factory.mktemp("cache")));mp.setattr(socket,"getaddrinfo",lambda host,*a,**k:guard(b,host)(host,*a,**k));[mp.setattr(socket.socket,n,checked(getattr(socket.socket,n)))for n in("connect","connect_ex")];mp.setitem(v345_collect.SecRateLimiter.__init__.__kwdefaults__,"sleep_fn",lambda s:None);yield
@pytest.fixture(autouse=True)
def s1_state():import core_primitives as c;c._S1_BAD.clear();c._S1_MEMO.clear();c._S1_SPENT[0]=0.
def pytest_collection_finish(session):
 if session.config.option.collectonly or os.environ.get("PYTEST_XDIST_WORKER"):return
 POOL.append(ThreadPoolExecutor(2));[c.prefetch(POOL[-1])for c in dict.fromkeys(i.cls for i in session.items if hasattr(getattr(i,"cls",None),"prefetch"))]
def pytest_sessionfinish(session,exitstatus):[POOL.pop().shutdown(wait=True,cancel_futures=True)for _ in list(POOL)]
from datetime import date,timedelta
ENDS8="2024-12-31","2025-03-31","2025-06-30","2025-09-30","2025-12-31","2026-03-31","2026-06-30",_A
def mk_q8(vals,unit="USD",lag=30):return{"units":{unit:[{"start":str(d-timedelta(days=90)),"end":e,"val":v,"filed":str(d+timedelta(days=lag)),"form":"10-Q"}for e,v in zip(ENDS8,vals)for d in[date.fromisoformat(e)]]}}
def mk_facts(tags,cik=9,ns="us-gaap",**kw):return{"cik":cik,"facts":{ns:{t:mk_q8(v,**kw)for t,v in tags.items()}}}
def mk_pool(sym,score,idx=0,**kw):return{"symbol":sym,"cik":idx,"name":f"Co{idx}","market":"US","currency":"USD","sic":"3674","sic_group":"36","layer":None,"industry":"Semi","score":score,"basis":"V5_CONTINUOUS","eligible":True,"ready":True,"exit_reason":None,"wait_reason":None,"flags":[],"equity_capture":"NONE","phase":"COMMERCIAL_VALIDATION","yoy":.5,"gross_margin":.45,"revenue_ttm_usd":5e8,"liquidity":{"dv":3e7},"quarter":_A,"archetype":"HARDWARE_SUPPLY_BOTTLENECK","serenity_audit":{"thesis_type":"BOTTLENECK_THESIS"},**kw}
