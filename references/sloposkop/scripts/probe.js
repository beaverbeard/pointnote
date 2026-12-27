/* Evaluate this expression in the target frame after fonts and layout settle.
   Read only. Returns geometry and potential issues, not authorship. */
() => {
  const selector='button,a[href],input:not([type=hidden]),textarea,select,[role=button],[data-vs-check]';
  const compact=s=>(s||'').trim().replace(/\s+/g,' ').slice(0,100);
  const describe=e=>e.id?'#'+e.id:e.tagName.toLowerCase()+' '+compact(e.innerText||e.getAttribute('aria-label'));
  const box=e=>{const r=e.getBoundingClientRect();return [r.x,r.y,r.width,r.height].map(n=>Math.round(n*10)/10)};
  const issues=[],targets=[];
  const rgb=v=>/^rgb\(\d+, \d+, \d+\)$/.test(v)?v.match(/\d+/g).map(Number):null;
  const lum=v=>v.map(x=>x/255).map(x=>x<=.04045?x/12.92:((x+.055)/1.055)**2.4)
    .reduce((a,x,i)=>a+x*[.2126,.7152,.0722][i],0)+.05;
  for (const e of document.querySelectorAll(selector)) {
    const r=e.getBoundingClientRect(),s=getComputedStyle(e);
    if(!r.width||!r.height||s.visibility!=='visible'||s.opacity==='0')continue;
    const loc=describe(e), rect=box(e);
    const flag=(kind,detail)=>issues.push({loc,kind,rect,detail});
    const action=e.matches('button,a[href],input,textarea,select,[role=button]');
    const x=r.left+r.width/2,y=r.top+r.height/2;
    if(action&&x>=0&&y>=0&&x<innerWidth&&y<innerHeight&&!e.matches(':disabled,[aria-disabled=true]')){
      const top=document.elementFromPoint(x,y);
      if(!top||!e.contains(top)&&!(e instanceof HTMLLabelElement&&top===e.control))flag('center-covered',top?describe(top):null);
    }
    const label=compact(e.getAttribute('aria-label')||e.innerText||e.getAttribute('title'));
    if(action&&!label&&!e.getAttribute('aria-labelledby')&&!e.labels?.length&&!e.querySelector('img[alt]:not([alt=""])')&&!e.value)flag('name-review','verify accessibility tree');
    if(e instanceof HTMLElement){
      if(['hidden','clip'].includes(s.overflowX)&&e.scrollWidth>e.clientWidth+1)flag('clip-x',e.scrollWidth-e.clientWidth);
      if(['hidden','clip'].includes(s.overflowY)&&e.scrollHeight>e.clientHeight+1)flag('clip-y',e.scrollHeight-e.clientHeight);
    }
    let bg=null,opaque=true;
    for(let n=e;n;n=n.parentElement){
      const a=getComputedStyle(n);
      if(a.opacity!=='1'||a.filter!=='none'||a.mixBlendMode!=='normal')opaque=false;
      if(bg)continue;
      if(a.backgroundImage!=='none')opaque=false;
      if(a.backgroundColor!=='rgba(0, 0, 0, 0)'){
        bg=rgb(a.backgroundColor);if(!bg)opaque=false;
      }
    }
    const fg=rgb(s.color);
    let contrast=null;
    if(fg&&bg&&opaque&&compact(e.innerText)){
      const a=lum(fg),b=lum(bg); contrast=Math.max(a,b)/Math.min(a,b);
      const required=Number(e.getAttribute('data-vs-min-contrast'));
      if(required>0&&contrast<required)flag('contrast-below-target',{contrast,required});
    }
    targets.push({loc,rect,contrast,font:s.fontFamily});
  }
  for(const img of document.images)if(img.complete&&!img.naturalWidth&&img.currentSrc)issues.push({loc:describe(img),kind:'image-unloaded',rect:box(img)});
  return {viewport:[innerWidth,innerHeight],documentWidth:document.documentElement.scrollWidth,targets,issues};
}
