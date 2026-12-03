// Acessos de demonstração: abre e fecha o painel do canto e copia usuário e senha com um toque.
(function () {
  var base = document.getElementById("acessos");
  if (!base) return;
  var abrir = base.querySelector(".acessos-abrir");
  var painel = document.getElementById("acessos-painel");
  var fechar = base.querySelector(".acessos-fechar");
  function alternar(mostrar) {
    painel.hidden = !mostrar;
    abrir.setAttribute("aria-expanded", mostrar ? "true" : "false");
    if (mostrar) { fechar.focus(); }
  }
  abrir.addEventListener("click", function () { alternar(painel.hidden); });
  fechar.addEventListener("click", function () { alternar(false); abrir.focus(); });
  document.addEventListener("keydown", function (ev) { if (ev.key === "Escape" && !painel.hidden) { alternar(false); abrir.focus(); } });
  base.addEventListener("click", function (ev) {
    var botao = ev.target.closest("[data-copiar]");
    if (!botao) return;
    var texto = botao.getAttribute("data-copiar");
    var feito = function () { botao.textContent = botao.getAttribute("data-feito") || "OK"; setTimeout(function () { botao.textContent = botao.getAttribute("data-rotulo"); }, 1500); };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(texto).then(feito, function () {});
    } else {
      var campo = botao.parentElement.querySelector("input"); campo.select(); document.execCommand("copy"); feito();
    }
  });
  base.querySelectorAll("input[readonly]").forEach(function (campo) {
    campo.addEventListener("focus", function () { campo.select(); });
  });
})();
