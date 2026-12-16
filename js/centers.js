/* Service centers: filters, list, map, nearest-to-me */
(function(){
  var DATA=(window.ITURAN_CENTERS||[]).map(function(c,i){c.id=i;return c});
  var REGIONS={dan:'גוש דן',south:'דרום',jerusalem:'ירושלים',north:'צפון',shfela:'שפלה',sharon:'השרון'};
  var $=function(s){return document.querySelector(s)};
  var list=$('#list'),count=$('#count'),geoMsg=$('#geoMsg'),form=$('#filters');
  var state={q:'',region:'',type:'',svc:'',origin:null};

  function esc(s){return String(s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
  function km(a,b){var R=6371,t=Math.PI/180,dLa=(b.lat-a.lat)*t,dLo=(b.lng-a.lng)*t;var h=Math.sin(dLa/2)*Math.sin(dLa/2)+Math.cos(a.lat*t)*Math.cos(b.lat*t)*Math.sin(dLo/2)*Math.sin(dLo/2);return 2*R*Math.asin(Math.sqrt(h))}
  function googleUrl(c){return c.google||(c.lat?'https://www.google.com/maps?q='+c.lat+','+c.lng:'https://www.google.com/maps/search/?api=1&query='+encodeURIComponent(c.address))}
  function wazeUrl(c){return c.waze||(c.lat?'https://waze.com/ul?ll='+c.lat+','+c.lng+'&navigate=yes':'')}

  /* map */
  var map=null,markers={},meMarker=null;
  if(window.L){
    map=L.map('map',{scrollWheelZoom:false,zoomControl:true,attributionControl:true}).setView([31.7,34.95],7);
    // Map tiles. With a (free) CARTO key the cleaner CARTO "Voyager" map is used; without one, standard OpenStreetMap tiles.
    // Get a key at https://carto.com/basemaps/apikey and put it in CARTO_KEY.
    var CARTO_KEY='cb1_563m_1_bf14d16cdf1d64fcbcba61ca';
    if(CARTO_KEY){
      L.tileLayer('https://{s}.basemaps.cartocdn.com/rastertiles/voyager/{z}/{x}/{y}{r}.png?key='+encodeURIComponent(CARTO_KEY),{maxZoom:19,subdomains:'abcd',attribution:'&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> &copy; <a href="https://carto.com/attributions">CARTO</a>'}).addTo(map);
    }else{
      L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:19,attribution:'&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'}).addTo(map);
    }
    DATA.forEach(function(c){
      if(!c.lat)return;
      var m=L.marker([c.lat,c.lng],{icon:L.divIcon({className:'',html:'<div class="pin" data-id="'+c.id+'"></div>',iconSize:[16,16],iconAnchor:[8,8]}),title:c.name,keyboard:false});
      m.bindPopup('<b>'+esc(c.name)+'</b><br>'+esc(c.address)+(c.tels[0]?'<br><a href="'+esc(c.tels[0][0])+'">'+esc(c.tels[0][1].replace(/^[^0-9]*/,''))+'</a>':''));
      m.on('click',function(){highlight(c.id,true)});
      markers[c.id]=m;
    });
  }else{$('#map').hidden=true}

  function pinEl(id){var m=markers[id];return m&&m.getElement()?m.getElement().querySelector('.pin'):null}
  var activeId=null;
  function highlight(id,fromMap){
    if(activeId!==null){var o=document.getElementById('c'+activeId);o&&o.classList.remove('active');var p=pinEl(activeId);p&&p.classList.remove('active')}
    activeId=id;if(id===null)return;
    var card=document.getElementById('c'+id);if(card){card.classList.add('active');if(fromMap)card.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'center'})}
    var pe=pinEl(id);pe&&pe.classList.add('active');
  }

  function matches(c){
    if(state.region&&c.region!==state.region)return false;
    if(state.type&&c.types.indexOf(state.type)<0)return false;
    if(state.svc&&c.services.indexOf(state.svc)<0)return false;
    if(state.q){var q=state.q.trim();if(q&&(c.name+' '+c.address).indexOf(q)<0)return false}
    return true;
  }

  function card(c){
    var tels=c.tels.map(function(t){var wa=/ווטסאפ/.test(t[1]),fax=/פקס/.test(t[1]);var num=t[1].replace(/^[^0-9]*/,'');
      return fax?'<span class="tag"><i class="ph ph-printer" aria-hidden="true"></i>&nbsp;פקס <bdi>'+esc(num)+'</bdi></span>':'<a href="'+esc(t[0])+'"><i class="'+(wa?'ph ph-whatsapp-logo':'ph ph-phone')+'" aria-hidden="true"></i>'+(wa?'ווטסאפ ':'')+'<bdi>'+esc(num)+'</bdi></a>'}).join('');
    var note=/שעות|תיאום|לתאם/.test(c.phoneText)?'<p class="note">'+esc(c.phoneText)+'</p>':'';
    var dist=state.origin&&c.lat?'<span class="dist">'+km(state.origin,c).toFixed(1)+' ק״מ</span>':'';
    var w=wazeUrl(c);
    return '<li class="center" id="c'+c.id+'" data-id="'+c.id+'">'+
      '<div class="top"><h3>'+esc(c.name)+'</h3>'+dist+'</div>'+
      '<p class="addr"><i class="ph ph-map-pin" aria-hidden="true"></i><span>'+esc(c.address)+(REGIONS[c.region]?' · '+REGIONS[c.region]:'')+'</span></p>'+
      '<div class="phones">'+tels+'</div>'+note+
      '<div class="tags">'+c.services.map(function(s){return '<span class="tag svc">'+esc(s)+'</span>'}).join('')+c.types.map(function(t){return '<span class="tag">'+esc(t)+'</span>'}).join('')+'</div>'+
      '<div class="nav">'+(w?'<a class="btn btn-ghost" href="'+esc(w)+'" target="_blank" rel="noopener"><i class="ph ph-navigation-arrow" aria-hidden="true"></i>ניווט ב-Waze</a>':'')+
      '<a class="btn btn-ghost" href="'+esc(googleUrl(c))+'" target="_blank" rel="noopener"><i class="ph ph-map-trifold" aria-hidden="true"></i>Google Maps</a>'+
      (c.lat&&map?'<button class="show" type="button" data-show="'+c.id+'"><i class="ph ph-map-pin-area" aria-hidden="true"></i>הצגה במפה</button>':'')+'</div>'+
      '</li>';
  }

  function render(){
    var rows=DATA.filter(matches);
    if(state.origin){rows.sort(function(a,b){if(!a.lat)return 1;if(!b.lat)return -1;return km(state.origin,a)-km(state.origin,b)})}
    count.textContent=rows.length===1?'נמצא מרכז שירות אחד':'נמצאו '+rows.length+' מרכזי שירות';
    list.innerHTML=rows.length?rows.map(card).join(''):'<li class="empty">לא נמצאו מרכזי שירות לפי הסינון שבחרתם.<br><button class="btn btn-ghost" type="button" id="emptyReset">איפוס</button></li>';
    activeId=null;
    if(map){
      var shown=[];
      DATA.forEach(function(c){var m=markers[c.id];if(!m)return;var on=rows.indexOf(c)>=0;if(on){m.addTo(map);shown.push([c.lat,c.lng])}else map.removeLayer(m)});
      if(state.origin)shown.push([state.origin.lat,state.origin.lng]);
      if(shown.length)map.fitBounds(shown,{padding:[36,36],maxZoom:13,animate:!matchMedia('(prefers-reduced-motion: reduce)').matches});
    }
  }

  /* events */
  form.addEventListener('submit',function(e){e.preventDefault();read();render()});
  form.addEventListener('input',function(){read();render()});
  form.addEventListener('change',function(){read();render()});
  function read(){
    state.q=$('#q2').value;state.type=$('#type').value;state.svc=$('#svc').value;
    var r=form.querySelector('input[name=region]:checked');state.region=r?r.value:'';
  }
  function reset(){
    form.reset();state.origin=null;geoMsg.textContent='';
    if(meMarker&&map){map.removeLayer(meMarker);meMarker=null}
    read();render();
  }
  $('#resetBtn').addEventListener('click',reset);
  list.addEventListener('click',function(e){
    if(e.target.id==='emptyReset')return reset();
    var b=e.target.closest('[data-show]');if(!b)return;
    var id=+b.getAttribute('data-show'),m=markers[id];if(!m)return;
    map.setView(m.getLatLng(),14,{animate:true});m.openPopup();highlight(id,false);
    if(innerWidth<=900)document.getElementById('map').scrollIntoView({behavior:'smooth',block:'center'});
  });
  list.addEventListener('mouseover',function(e){var c=e.target.closest('.center');if(c){var id=+c.dataset.id;if(id!==activeId)highlight(id,false)}});

  $('#near').addEventListener('click',function(){
    if(!navigator.geolocation){geoMsg.textContent='הדפדפן לא תומך באיתור מיקום.';return}
    geoMsg.textContent='מאתרים את המיקום שלכם…';
    navigator.geolocation.getCurrentPosition(function(p){
      state.origin={lat:p.coords.latitude,lng:p.coords.longitude};
      geoMsg.textContent='המרכזים מסודרים לפי המרחק מכם.';
      if(map){if(meMarker)map.removeLayer(meMarker);meMarker=L.marker([state.origin.lat,state.origin.lng],{icon:L.divIcon({className:'',html:'<div class="me"></div>',iconSize:[18,18],iconAnchor:[9,9]}),title:'המיקום שלי',keyboard:false}).addTo(map)}
      render();
    },function(){geoMsg.textContent='לא הצלחנו לאתר את המיקום. אפשר לבחור אזור במקום.'},{enableHighAccuracy:false,timeout:10000,maximumAge:300000});
  });

  read();render();
})();
