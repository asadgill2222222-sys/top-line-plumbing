const menu=document.querySelector('#menu');
const toggle=document.querySelector('.toggle');
toggle.addEventListener('click',()=>{
  menu.showModal();
  toggle.setAttribute('aria-expanded','true');
  document.body.classList.add('locked');
});
menu.querySelector('button').onclick=()=>menu.close();
menu.addEventListener('close',()=>{
  document.body.classList.remove('locked');
  toggle.setAttribute('aria-expanded','false');
  toggle.focus({preventScroll:true});
});
const controls=[...menu.querySelectorAll('button,a')];
menu.querySelectorAll('nav a').forEach((item,index)=>item.style.setProperty('--i',index));
menu.addEventListener('keydown',event=>{
  if(event.key!=='Tab')return;
  if(event.shiftKey && document.activeElement===controls[0]){
    event.preventDefault();controls.at(-1).focus();
  }else if(!event.shiftKey && document.activeElement===controls.at(-1)){
    event.preventDefault();controls[0].focus();
  }
});
const hero=document.querySelector('.hero');
const floating=document.querySelector('.float');
const header=document.querySelector('header');
function showContact(){
  const beyondHero=hero.getBoundingClientRect().bottom<=0;
  header.classList.toggle('past-hero',beyondHero);
  floating.inert=!beyondHero;
  floating.hidden=!beyondHero;
}
new IntersectionObserver(showContact).observe(hero);
const responsive=document.querySelector('[data-wide-alt]');
if(responsive){
  const wide=matchMedia('(min-width:800px)');
  function describe(){responsive.alt=wide.matches?responsive.dataset.wideAlt:responsive.dataset.mobileAlt}
  describe();wide.addEventListener('change',describe);
}
const wheels=new IntersectionObserver(entries=>{
  for(const entry of entries) if(entry.isIntersecting){
    entry.target.classList.add('seen');
    wheels.unobserve(entry.target);
  }
});
document.querySelectorAll('.number').forEach(wheel=>wheels.observe(wheel));
menu.addEventListener('click',event=>{
  if(event.target===menu && event.clientX<menu.getBoundingClientRect().left) menu.close();
});
