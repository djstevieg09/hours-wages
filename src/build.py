import re, json
from PIL import Image, ImageDraw, ImageFont
import os
base=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')+'/'
src=open(base+'src/app.html').read()
title=re.search(r'<title>.*?</title>',src).group(0)
body=src.replace(title,'').replace('<meta name="claude:viewport-fit-sides" content="cover">','')
style=re.search(r'<style>.*?</style>',body,re.S).group(0)
body=body.replace(style,'')
head=f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
{title}
<meta name="theme-color" content="#1E6B55">
<link rel="manifest" href="manifest.json">
<link rel="icon" href="icon-192.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Wages">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<style>:root{{padding-top:env(safe-area-inset-top,0px)}}[hidden]{{display:none!important}}</style>
{style}
</head>
<body>'''
tail='''<script>if('serviceWorker' in navigator && location.protocol==='https:'){navigator.serviceWorker.register('sw.js').catch(function(){})}</script>
</body>
</html>
'''
open(base+'index.html','w').write(head+body+tail)
json.dump({"name":"Hours & Wages","short_name":"Wages","start_url":"./","scope":"./","display":"standalone","background_color":"#F3F5F2","theme_color":"#1E6B55",
 "icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png","purpose":"any maskable"}]},open(base+'manifest.json','w'),indent=1)
open(base+'sw.js','w').write('''const C='hours-wages-v1';
const FILES=['./','index.html','manifest.json','icon-192.png','icon-512.png','apple-touch-icon.png','https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==C).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;
 e.respondWith(fetch(e.request).then(r=>{const cp=r.clone();caches.open(C).then(c=>c.put(e.request,cp));return r}).catch(()=>caches.match(e.request,{ignoreSearch:true})))});
''')
fp='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
for s,n in [(192,'icon-192.png'),(512,'icon-512.png'),(180,'apple-touch-icon.png')]:
    im=Image.new('RGB',(s,s),'#1E6B55');d=ImageDraw.Draw(im)
    try: f=ImageFont.truetype(fp,int(s*.58))
    except: f=ImageFont.load_default()
    d.text((s/2,s/2),'£',fill='white',font=f,anchor='mm')
    im.save(base+n)
print('ok')
