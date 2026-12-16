/* Ituran site: header, mega menu, search, mobile menu */
(function(){
  /* utility dropdown */
  var dd=document.getElementById('loginDD'),ddb=dd.querySelector('button');
  ddb.addEventListener('click',function(){var o=!dd.classList.contains('open');dd.classList.toggle('open',o);ddb.setAttribute('aria-expanded',o)});
  document.addEventListener('click',function(e){if(!dd.contains(e.target)){dd.classList.remove('open');ddb.setAttribute('aria-expanded',false)}});

  /* stagger order for the animated panels */
  [].forEach.call(document.querySelectorAll('.mega, #loginList'),function(p){[].forEach.call(p.querySelectorAll('li'),function(li,i){li.style.setProperty('--i',i+1)})});
  /* mega menu */
  var btns=[].slice.call(document.querySelectorAll('.mnav button')),hdr=document.getElementById('hdr');
  var sb=document.getElementById('searchBtn'),sbar=document.getElementById('searchbar');
  function closeAll(except){
    btns.forEach(function(b){if(b!==except){b.setAttribute('aria-expanded','false');document.getElementById(b.getAttribute('aria-controls')).classList.remove('open')}});
    if(except!==sb){sb.setAttribute('aria-expanded','false');sbar.classList.remove('open')}
  }
  btns.forEach(function(b){
    var p=document.getElementById(b.getAttribute('aria-controls'));
    b.addEventListener('click',function(){var o=b.getAttribute('aria-expanded')!=='true';closeAll(b);b.setAttribute('aria-expanded',o);p.classList.toggle('open',o)});
  });
  sb.addEventListener('click',function(){var o=sb.getAttribute('aria-expanded')!=='true';closeAll(sb);sb.setAttribute('aria-expanded',o);sbar.classList.toggle('open',o);if(o)document.getElementById('q').focus()});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'){closeAll(null);closeDrawer()}});
  document.addEventListener('click',function(e){if(!hdr.contains(e.target))closeAll(null)});

  /* drawer */
  var dr=document.getElementById('drawer'),bg=document.getElementById('burger'),dc=document.getElementById('drawerClose');
  function openDrawer(){dr.classList.add('open');bg.setAttribute('aria-expanded','true');document.body.style.overflow='hidden';dc.focus()}
  function closeDrawer(){if(!dr.classList.contains('open'))return;dr.classList.remove('open');bg.setAttribute('aria-expanded','false');document.body.style.overflow='';bg.focus()}
  bg.addEventListener('click',openDrawer);dc.addEventListener('click',closeDrawer);
})();

/* Cookie notice (wording taken from Ituran's site). Shown until the visitor clicks "אישור וסגירה". */
(function(){
  var KEY='ituran-cookie-ok';
  try{if(localStorage.getItem(KEY))return}catch(e){}
  var box=document.createElement('section');
  box.className='cookie';
  box.setAttribute('role','region');
  box.setAttribute('aria-label','הודעה על שימוש בעוגיות');
  box.innerHTML='<div class="wrap"><p>אתר זה נעשה שימוש בטכנולוגיות איסוף מידע כגון קבצי עוגיות (Cookies) לצורך תפעולו התקין ושיפור חווית השימוש. המשך הגלישה באתר מהווה הסכמתך לכך. למידע נוסף בנושא: <a href="about-privacy-policy.html">מדיניות הפרטיות</a>.</p>'+
    '<button type="button" class="btn btn-primary">אישור וסגירה</button></div>';
  document.body.appendChild(box);
  requestAnimationFrame(function(){box.classList.add('in')});
  box.querySelector('button').addEventListener('click',function(){
    try{localStorage.setItem(KEY,'1')}catch(e){}
    box.classList.remove('in');
    setTimeout(function(){box.remove()},300);
  });
})();
