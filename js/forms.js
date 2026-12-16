/* Forms on generated pages.
   The fields mirror the original Ituran forms. Submissions still go through the original site:
   after a successful check, the original page opens so the details can be sent there. */
(function(){
  [].forEach.call(document.querySelectorAll('form.pform'),function(f){
    f.addEventListener('submit',function(e){
      e.preventDefault();
      var bad=null;
      [].forEach.call(f.querySelectorAll('.frow'),function(row){row.classList.remove('invalid')});
      [].forEach.call(f.querySelectorAll('[required]'),function(el){
        var ok=el.type==='checkbox'?el.checked:el.type==='radio'?!!f.querySelector('input[name="'+el.name+'"]:checked'):el.value.trim()!=='';
        if(ok&&el.type==='email')ok=/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(el.value.trim());
        if(!ok){var row=el.closest('.frow');row&&row.classList.add('invalid');bad=bad||el}
      });
      var note=f.querySelector('.fnote');
      if(bad){note.textContent='נא למלא את שדות החובה המסומנים.';bad.focus();return}
      note.textContent='הטופס נשלח דרך אתר איתוראן. העמוד המקורי נפתח בלשונית חדשה.';
      window.open(f.getAttribute('data-origin'),'_blank','noopener');
    });
  });
})();
