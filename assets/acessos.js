// Acessos de demonstração: cada demonstração abre o próprio pop-up no canto, ao clicar nela no card.
(function () {
  var disparos = document.querySelectorAll(".acessos-disparo");
  if (!disparos.length) return;
  function fecharTodos() {
    document.querySelectorAll(".acessos-painel").forEach(function (p) { p.hidden = true; });
    disparos.forEach(function (d) { d.setAttribute("aria-expanded", "false"); });
  }
  function abrir(disparo) {
    var painel = document.getElementById(disparo.getAttribute("data-alvo"));
    if (!painel) return;
    var estava = !painel.hidden;
    fecharTodos();
    if (estava) return;
    painel.hidden = false;
    disparo.setAttribute("aria-expanded", "true");
    var fechar = painel.querySelector(".acessos-fechar");
    if (fechar) fechar.focus();
  }
  disparos.forEach(function (d) { d.addEventListener("click", function () { abrir(d); }); });
  document.addEventListener("click", function (ev) {
    if (ev.target.closest(".acessos-fechar")) { fecharTodos(); }
    var copiar = ev.target.closest("[data-copiar]");
    if (!copiar) return;
    var texto = copiar.getAttribute("data-copiar");
    var feito = function () { copiar.textContent = copiar.getAttribute("data-feito") || "OK"; setTimeout(function () { copiar.textContent = copiar.getAttribute("data-rotulo"); }, 1500); };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(texto).then(feito, function () {});
    } else {
      var campo = copiar.parentElement.querySelector("input"); campo.select(); document.execCommand("copy"); feito();
    }
  });
  document.addEventListener("keydown", function (ev) { if (ev.key === "Escape") fecharTodos(); });
  document.querySelectorAll(".acessos-painel input[readonly]").forEach(function (c) { c.addEventListener("focus", function () { c.select(); }); });
})();
