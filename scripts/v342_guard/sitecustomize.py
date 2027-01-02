import ipaddress,os,socket;ALLOWED=frozenset(("data.sec.gov","www.sec.gov","www.nasdaqtrader.com"))
if os.environ.get("B37_OFFLINE_NO_NETWORK")=="1":
 def _x(*a,**k):raise OSError("B37_OFFLINE_NETWORK_BLOCKED")
 socket.getaddrinfo=socket.gethostbyname=socket.gethostbyname_ex=socket.socket.connect=socket.socket.connect_ex=socket.socket.sendto=_x
else:
 _lk,_cn,_ce,_ok=socket.getaddrinfo,socket.socket.connect,socket.socket.connect_ex,set()
 def _ck(a):
  if not isinstance(a,tuple)or len(a)<2:raise OSError("B34_INVALID_SOCKET")
  try:ip=ipaddress.ip_address(str(a[0]).split("%")[0])
  except ValueError:raise OSError("B34_DIRECT_HOST_REFUSED")from None
  if not ip.is_global or a[1]!=443 or(str(ip),443)not in _ok:raise OSError("B34_UNAPPROVED_CONNECT_REFUSED")
 def _c(h,p,*a,**k):
  if str(h or"").lower().rstrip(".")not in ALLOWED or p not in(443,"https"):raise OSError("B34_UNAPPROVED_DNS_REFUSED")
  b=[]
  for r in _lk(h,p,*a,**k):
   try:
    if(ip:=ipaddress.ip_address(str(r[4][0]).split("%")[0])).is_global:_ok.add((str(ip),443));b.append(r)
   except(ValueError,TypeError,IndexError):pass
  if not b:raise OSError("B34_PUBLIC_DNS_EMPTY")
  return b
 def _b(s,a):_ck(a);return _cn(s,a)
 def _a(s,a):_ck(a);return _ce(s,a)
 socket.getaddrinfo,socket.socket.connect,socket.socket.connect_ex=_c,_b,_a;os.environ["B33_NETWORK_GUARD_ACTIVE"]=os.environ["B34_NETWORK_GUARD_ACTIVE"]="1"
