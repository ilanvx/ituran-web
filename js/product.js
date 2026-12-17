/* Click-to-play YouTube videos that play inside the page.
   YouTube only plays embedded videos on a page served over http(s). When the site is opened
   straight from the folder (file://), the video box explains how to open it with start-site.bat
   instead of sending the visitor to YouTube. */
(function () {
  var local = !/^https?:$/.test(location.protocol);

  // Sharper previews: the pages ship YouTube's small preview (480px, with black bars).
  // Swap in the largest one the video has, only once it has loaded.
  // YouTube answers a missing size with a 120px grey placeholder, so anything that small is skipped.
  function upgrade(img, id, sizes) {
    if (!sizes.length) return;
    var probe = new Image();
    probe.onload = function () {
      if (probe.naturalWidth > 120) img.src = probe.src;
      else upgrade(img, id, sizes.slice(1));
    };
    probe.onerror = function () { upgrade(img, id, sizes.slice(1)); };
    probe.src = 'https://i.ytimg.com/vi/' + id + '/' + sizes[0] + '.jpg';
  }
  [].forEach.call(document.querySelectorAll('.yt[data-id] img'), function (img) {
    var id = img.closest('.yt').getAttribute('data-id');
    if (/hqdefault|sddefault/.test(img.src)) upgrade(img, id, ['maxresdefault', 'sddefault']);
  });

  [].forEach.call(document.querySelectorAll('.yt[data-id]'), function (b) {
    b.addEventListener('click', function () {
      var id = b.getAttribute('data-id');
      var box = document.createElement('div');
      box.className = 'yt yt-on';

      if (local) {
        box.classList.add('yt-local');
        box.innerHTML =
          '<div class="msg" role="status">' +
          '<i class="ph ph-play-circle" aria-hidden="true"></i>' +
          '<p><strong>הסרטון יתנגן כאן כשהאתר פתוח דרך שרת.</strong></p>' +
          '<p>פתחו את הקובץ <b>start-site.bat</b> שבתיקיית האתר, והאתר ייפתח בדפדפן עם סרטונים שעובדים.</p>' +
          '</div>';
      } else {
        var f = document.createElement('iframe');
        f.src = 'https://www.youtube-nocookie.com/embed/' + id + '?autoplay=1&rel=0&modestbranding=1&playsinline=1';
        f.title = b.getAttribute('aria-label') || 'סרטון';
        f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
        f.allowFullscreen = true;
        f.referrerPolicy = 'strict-origin-when-cross-origin';
        box.appendChild(f);
      }
      b.replaceWith(box);
      if (!local) box.querySelector('iframe').focus();
    });
  });
})();
