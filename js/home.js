/* Home page: hero video + rotating text */
(function(){
  /* hero video */
  var hero=document.getElementById('hero'),pause=document.getElementById('pause'),icon=document.getElementById('pauseIcon');
  var reduced=matchMedia('(prefers-reduced-motion: reduce)').matches,playing=!reduced;
  var bg=hero.querySelector('.hero-bg'),vid=document.getElementById('bgVideo'),frames=[].slice.call(bg.querySelectorAll('.frame')),fi=0,ft=null,hasVideo=false;
  function nextFrame(){
    clearTimeout(ft);
    if(!playing||hasVideo)return;
    ft=setTimeout(function(){frames[fi].classList.remove('on');fi=(fi+1)%frames.length;var f=frames[fi];f.style.animation='none';void f.offsetWidth;f.style.animation='';f.classList.add('on');nextFrame()},7000);
  }
  var slot=document.getElementById('slot'),words=[].slice.call(slot.querySelectorAll('.word')),wi=0,rt=null;
  function fit(){var w=words[wi];slot.style.width=(innerWidth<=760?'100%':w.offsetWidth+'px')}
  function rotate(){
    clearTimeout(rt);
    if(!playing)return;
    rt=setTimeout(function(){
      var cur=words[wi];cur.classList.remove('on');cur.classList.add('out');
      wi=(wi+1)%words.length;var nx=words[wi];nx.classList.remove('out');
      void nx.offsetWidth;nx.classList.add('on');fit();
      setTimeout(function(){cur.classList.remove('out')},800);
      rotate();
    },3400);
  }
  addEventListener('resize',fit);
  document.fonts&&document.fonts.ready.then(fit);fit();
  function setPlaying(p){
    playing=p;hero.classList.toggle('playing',p);rotate();
    pause.setAttribute('aria-label',p?'עצירת הסרטון והטקסט המתחלף':'הפעלת הסרטון והטקסט המתחלף');
    icon.className=p?'ph-fill ph-pause':'ph-fill ph-play';
    if(hasVideo){p?vid.play().catch(function(){}):vid.pause()}
    nextFrame();
  }
  vid.addEventListener('error',function(){hasVideo=false;bg.classList.remove('has-video');nextFrame()});
  vid.addEventListener('canplay',function(){if(hasVideo)return;hasVideo=true;bg.classList.add('has-video');clearTimeout(ft);if(playing)vid.play().catch(function(){})});
  // reduced motion: the video still loads, shown paused on its first frame
  vid.src=vid.getAttribute(innerWidth<=760&&innerHeight>innerWidth?'data-mobile':'data-desktop');
  pause.addEventListener('click',function(){setPlaying(!playing)});
  setPlaying(playing);
})();
