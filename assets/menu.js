// Menu do celular: abre e fecha a lista e fecha ao escolher um item.
const botao = document.querySelector(".menu-botao");
const menu = document.getElementById("menu");
if (botao && menu) {
  botao.addEventListener("click", () => {
    const aberto = menu.classList.toggle("aberto");
    botao.setAttribute("aria-expanded", String(aberto));
  });
  menu.addEventListener("click", (ev) => {
    if (ev.target instanceof HTMLAnchorElement) {
      menu.classList.remove("aberto");
      botao.setAttribute("aria-expanded", "false");
    }
  });
}
