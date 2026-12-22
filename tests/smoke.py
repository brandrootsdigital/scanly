import requests,subprocess,tempfile,os,time,json,cv2,numpy as np
from pathlib import Path
root=str(Path(__file__).resolve().parents[1]/'public')
server=subprocess.Popen(['php','-S','127.0.0.1:8123','-t',root],env={**os.environ,'SCANLY_STORAGE':tempfile.mkdtemp()},stdout=subprocess.DEVNULL,stderr=open('/tmp/scanly-php.log','w'))
try:
 time.sleep(.4);url='http://127.0.0.1:8123/index.php';s=requests.Session();assert s.get(url).status_code==200
 def state(s):return s.get(url,params={'api':'state'}).json()
 def post(s,a,data):return s.post(url,params={'api':a},json=data,headers={'X-CSRF-Token':state(s)['csrf']})
 assert post(s,'register',{'name':'Demo User','email':'demo@example.com','password':'password-123!'}).status_code==200
 d={'title':'Reception poster','type':'url','mode':'dynamic','payload':'https://example.com','color':'#142333','bg':'#ffffff','shape':'square','logo':''}
 r=post(s,'save',d); print(r.status_code,r.text);assert r.ok;c=r.json()['code'];link=c['short_url']
 for i in range(3):
  rr=requests.get(link,allow_redirects=False);assert rr.status_code==302 and rr.headers['Location']=='https://example.com'
 d.update(id=c['id'],payload='https://example.org');r=post(s,'save',d);assert r.ok and r.json()['code']['short_url']==link
 rr=requests.get(link,allow_redirects=False);assert rr.status_code==302 and rr.headers['Location']=='https://example.org'
 assert state(s)['codes'][0]['scans']==4
 other=requests.Session();assert post(other,'register',{'name':'Other','email':'other@example.com','password':'password-123!'}).ok;assert state(other)['codes']==[];assert post(other,'save',d).status_code==404
 assert post(s,'toggle',{'id':c['id']}).ok;assert requests.get(link,allow_redirects=False).status_code==404;assert post(s,'toggle',{'id':c['id']}).ok
 assert post(s,'logout',{}).ok;assert state(s)['user'] is None;assert post(s,'login',{'email':'demo@example.com','password':'password-123!'}).ok
 assert s.post(url,params={'api':'delete'},json={'id':c['id']}).status_code==403
 # Exercise actual QR JS matrix in Node and decode the generated matrix using OpenCV.
 for payload in [link,'https://wa.me/971501234567?text=Hello','Hello UAE','WIFI:T:WPA;S:Office;P:password;;']:
  js=f'global.window={{}};require({json.dumps(root+"/assets/qr.js")});console.log(JSON.stringify(window.QRMatrix({json.dumps(payload)})));'
  m=np.array(json.loads(subprocess.check_output(['node','-e',js])),dtype=np.uint8);im=np.pad((1-m)*255,4,constant_values=255);im=cv2.resize(im,None,fx=12,fy=12,interpolation=cv2.INTER_NEAREST);decoded,_,_=cv2.QRCodeDetector().detectAndDecode(im);print('QR decode:',decoded);assert decoded==payload
 assert post(s,'delete',{'id':c['id']}).ok;assert requests.get(link,allow_redirects=False).status_code==404
 print('PASS: accounts, CSRF, ownership, dynamic redirect, update, analytics, pause, logout/login, deletion, 4 QR payloads.')
finally:server.terminate();server.wait()
