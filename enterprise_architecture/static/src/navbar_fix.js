/* Recompute the navbar overflow ("+" menu) once web fonts have loaded, so long section
   menus never overlap the systray / user menu on desktop. */
(function () {
    var fire = function () { window.dispatchEvent(new Event('resize')); };
    if (document.fonts) {
        document.fonts.addEventListener('loadingdone', function () { setTimeout(fire, 60); });
        if (document.fonts.ready) { document.fonts.ready.then(function () { setTimeout(fire, 60); }); }
    }
    window.addEventListener('load', function () { setTimeout(fire, 400); setTimeout(fire, 1500); });
})();
