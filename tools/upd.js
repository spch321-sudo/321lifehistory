/* ── 自動更新（說明見 README）── */
var UPD={reg:null,target:'',pending:false,tm:0,pfx:'lc321-',k:'lc_upd'};
function ssG(k){try{return sessionStorage.getItem(k)||''}catch(e){return ''}}
function ssS(k,v){try{sessionStorage.setItem(k,v)}catch(e){}}
function updBusy(){try{
 if(window.TTS321&&TTSOK&&TTS321.isOn())return 1;if(XZ&&XZ.busy)return 1;
 if(typeof LV!=='undefined'&&LV&&LV.on)return 1;
 if(typeof SO!=='undefined'&&SO&&SO.play)return 1;
 var a=document.activeElement;if(a&&a.value&&(a.tagName==='TEXTAREA'||(a.tagName==='INPUT'&&/^(text|search|)$/.test(a.type||''))))return 1;
 var m=document.querySelectorAll('audio,video'),i;for(i=0;i<m.length;i++)if(!m[i].paused&&!m[i].ended)return 1;
}catch(e){}return 0}
function verFetch(ok,fail){var x=new XMLHttpRequest();x.open('GET','version.json?t='+Date.now(),true);try{x.setRequestHeader('Cache-Control','no-cache')}catch(e){}x.timeout=15000;
 x.onload=function(){var v='';try{v=JSON.parse(x.responseText).v||''}catch(e){}if(v)ok(v);else if(fail)fail()};
 x.onerror=x.ontimeout=function(){if(fail)fail()};x.send()}
function updBar(on){var b=$('updbar');if(!on){if(b)b.parentNode.removeChild(b);return}
 if(!b){b=document.createElement('div');b.id='updbar';b.setAttribute('role','button');b.style.cssText='position:fixed;left:12px;right:12px;bottom:calc(88px + env(safe-area-inset-bottom));z-index:98;background:#0f7a78;color:#fff;font-weight:700;text-align:center;padding:14px 12px;border-radius:14px;box-shadow:0 4px 16px rgba(0,0,0,.4);cursor:pointer';b.onclick=function(){applyUpdate(ssG(UPD.k)===UPD.target)};document.body.appendChild(b)}
 b.textContent='已有新版本，點這裡更新'}
function reloadFresh(){if(window.__reloading)return;window.__reloading=1;location.replace(location.pathname+'?u='+Date.now()+location.hash)}
function applyUpdate(hard){updBar(false);toast('正在更新到新版…');ssS(UPD.k,UPD.target||'x');
 if(!hard&&UPD.reg){try{if(UPD.reg.waiting)UPD.reg.waiting.postMessage('skip');UPD.reg.update()}catch(e){}setTimeout(reloadFresh,900);return}
 ssS(UPD.k+'H',UPD.target||'x');
 var done=0,fin=function(){if(!done){done=1;reloadFresh()}};
 try{var p=[];
  if(window.caches&&caches.keys)p.push(caches.keys().then(function(ks){return Promise.all(ks.filter(function(k){return k.indexOf(UPD.pfx)===0}).map(function(k){return caches['delete'](k)}))}));
  if(UPD.reg)p.push(UPD.reg.unregister());
  Promise.all(p).then(fin,fin)}catch(e){}
 setTimeout(fin,1500)}
function onNewVersion(v){if(!v||v===APPVER)return;UPD.target=v;
 if(updBusy()){UPD.pending=true;updBar(true);if(!UPD.tm)UPD.tm=setInterval(updIdle,20000);return}
 if(ssG(UPD.k+'H')===v){updBar(true);return}
 applyUpdate(ssG(UPD.k)===v)}
function updIdle(){if(UPD.pending&&!updBusy()){UPD.pending=false;if(UPD.tm){clearInterval(UPD.tm);UPD.tm=0}onNewVersion(UPD.target)}}
function chkUpd(manual){if(navigator.onLine===false){if(manual)toast('現在連不上，稍後再試');return}
 try{if(UPD.reg)UPD.reg.update()}catch(e){}
 verFetch(function(v){if(v===APPVER){if(manual)toast('已經是最新版');return}
  if(manual){UPD.target=v;applyUpdate(true)}else onNewVersion(v)},function(){if(manual)toast('現在連不上，稍後再試')})}
function forceUpd(){UPD.target=UPD.target||APPVER;applyUpdate(true)}
function initUpd(){if(!/^https?:/.test(location.protocol))return;
 if(/[?&]u=\d+/.test(location.search)&&history.replaceState){try{history.replaceState(null,'',location.pathname+location.hash)}catch(e){}}
 if('serviceWorker' in navigator){var sw=navigator.serviceWorker;
  sw.register('sw.js',{updateViaCache:'none'}).then(function(reg){UPD.reg=reg;
   var track=function(w){if(w)w.addEventListener('statechange',function(){if(w.state==='installed'&&sw.controller)chkUpd()})};
   track(reg.installing);track(reg.waiting);reg.addEventListener('updatefound',function(){track(reg.installing)})})['catch'](function(){});
  sw.addEventListener('message',function(e){var d=e.data||{};if(d.t==='sw-updated'&&d.v&&d.v!==APPVER)onNewVersion(d.v)});
  sw.addEventListener('controllerchange',function(){if(UPD.target&&UPD.target!==APPVER&&!updBusy())reloadFresh()})}
 setTimeout(chkUpd,2500);setInterval(chkUpd,30*60*1000);
 document.addEventListener('visibilitychange',function(){if(document.visibilityState==='visible')chkUpd()});
 window.addEventListener('pageshow',function(e){if(e.persisted)chkUpd()});
 window.addEventListener('online',function(){chkUpd()})}

