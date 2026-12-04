(()=>{
const b=document.body,h=document.getElementById('top'),d=document.getElementById('drawer'),ob=document.querySelector('[data-open]');
if(b.classList.contains('home')){const f=()=>h.classList.toggle('solid',scrollY>40);addEventListener('scroll',f,{passive:true});f();}
const open=()=>{b.classList.add('menu-open','lock');d.removeAttribute('inert');d.setAttribute('aria-hidden','false');ob.setAttribute('aria-expanded','true');d.querySelector('.dclose').focus();};
const close=()=>{b.classList.remove('menu-open','lock');d.setAttribute('inert','');d.setAttribute('aria-hidden','true');ob.setAttribute('aria-expanded','false');};
ob.addEventListener('click',open);document.querySelectorAll('[data-close]').forEach(x=>x.addEventListener('click',()=>{close();ob.focus();}));
addEventListener('keydown',ev=>{if(ev.key==='Escape'&&b.classList.contains('menu-open')){close();ob.focus();}});
d.querySelectorAll('a').forEach(a=>a.addEventListener('click',close));
const spy=document.querySelector('[data-spy]');
if(spy){const links=[...spy.querySelectorAll('a')],map=new Map(links.map(a=>[a.hash.slice(1),a]));
 const top=links.filter(a=>!a.parentElement.classList.contains('sub'));
 const io=new IntersectionObserver(es=>{es.forEach(en=>{if(en.isIntersecting){const a=map.get(en.target.id);if(!a)return;links.forEach(x=>x.classList.remove('on'));a.classList.add('on');
  let li=a.parentElement;while(li&&li.classList.contains('sub'))li=li.previousElementSibling;const t=li&&li.querySelector('a');if(t){t.classList.add('on');spy.querySelectorAll('.sub').forEach(s=>s.classList.remove('show'));let n=li.nextElementSibling;while(n&&n.classList.contains('sub')){n.classList.add('show');n=n.nextElementSibling;}
  if(getComputedStyle(spy).display==='flex'){spy.scrollTo({left:t.offsetLeft-spy.clientWidth/2+t.offsetWidth/2,behavior:'smooth'});}}}});},{rootMargin:'-30% 0px -60% 0px'});
 map.forEach((a,id)=>{const el=document.getElementById(id);if(el)io.observe(el);});}
const fb=document.querySelectorAll('[data-f]');
if(fb.length){const cards=document.querySelectorAll('.proj');const set=r=>{fb.forEach(x=>x.setAttribute('aria-pressed',x.dataset.f===r));cards.forEach(c=>c.hidden=!(r==='all'||c.dataset.r===r));};
 fb.forEach(x=>x.addEventListener('click',()=>{set(x.dataset.f);history.replaceState(null,'',x.dataset.f==='all'?location.pathname:'#'+x.dataset.f);}));
 const sync=()=>{const r=location.hash.slice(1);set([...fb].some(x=>x.dataset.f===r)?r:'all');};sync();addEventListener('hashchange',sync);}
})();
