/* CarryOS Writer card deck: click the front card to send it to the back */
(function () {
  var deck = document.querySelector(".wdeck");
  if (!deck) return;
  var cards = [].slice.call(deck.querySelectorAll(".wd-card")), nav = deck.querySelector(".wd-nav"), front = 0, busy = false;
  var calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var T = {
    en: [["Start", "Meet the wizard and choose whether to send anonymous statistics."], ["USB drive", "Pick your USB drive. Everything on it will be erased."], ["Write", "Downloads and writes straight to the drive, then reads it back to verify."], ["Finish", "Writing is done. Restart the computer and boot from the USB drive."], "Your USB is ready", "Enlarge"],
    tr: [["Başlangıç", "Sihirbazı tanırsın, anonim istatistik gönderip göndermeyeceğini seçersin."], ["USB sürücü", "USB belleğini seçersin. İçindeki her şey silinir."], ["Yazma", "Sistemi indirip doğrudan belleğe yazar, sonra geri okuyup doğrular."], ["Bitiş", "Yazma tamamlandı. Bilgisayarı yeniden başlatıp USB’den aç."], "USB belleğin hazır", "Büyüt"],
    de: [["Start", "Du lernst den Assistenten kennen und wählst, ob anonyme Statistiken gesendet werden."], ["USB-Stick", "Wähle deinen USB-Stick. Alle Daten darauf werden gelöscht."], ["Schreiben", "Lädt und schreibt direkt auf den Stick und prüft ihn danach."], ["Fertig", "Das Schreiben ist beendet. Starte den Rechner neu vom USB-Stick."], "Dein Stick ist bereit", "Vergrößern"],
    es: [["Inicio", "Conoce el asistente y elige si enviar estadísticas anónimas."], ["Memoria USB", "Elige tu memoria USB. Se borrará todo su contenido."], ["Escritura", "Descarga y escribe directo en la memoria y luego la verifica."], ["Final", "La escritura ha terminado. Reinicia y arranca desde la memoria USB."], "Tu USB está lista", "Ampliar"]
  };
  function paint() {
    cards.forEach(function (c, i) {
      var p = (i - front + cards.length) % cards.length;
      c.style.setProperty("--p", p);
      c.inert = p !== 0;
    });
    [].forEach.call(nav.children, function (b, i) { b.setAttribute("aria-current", i === front ? "step" : "false"); });
  }
  function go(n) {
    if (busy || n === front) return;
    if (calm) { front = n; paint(); return; }
    busy = true;
    var old = cards[front];
    old.classList.add("fly");
    setTimeout(function () { front = n; old.classList.remove("fly"); paint(); busy = false; }, 300);
  }
  function words() {
    var t = T[document.documentElement.lang] || T.en;
    cards.forEach(function (c, i) {
      c.querySelector("h3").textContent = t[i][0];
      c.querySelector("p").textContent = t[i][1];
      nav.children[i].textContent = (i + 1) + ". " + t[i][0];
      var z = c.querySelector(".wd-zoom");
      if (z) z.textContent = t[5];
    });
    deck.querySelector(".wd-done span").textContent = t[4];
  }
  cards.forEach(function (_, i) {
    var b = document.createElement("button");
    b.type = "button";
    b.onclick = function () { go(i); };
    nav.appendChild(b);
  });
  /* the whole stack listens, so the peeking edges of back cards work too */
  deck.querySelector(".wd-stack").addEventListener("click", function (e) {
    if (!e.target.closest("a")) go((front + 1) % cards.length);
  });
  deck.classList.add("on");
  words(); paint();
  new MutationObserver(words).observe(document.documentElement, { attributes: true, attributeFilter: ["lang"] });
})();
