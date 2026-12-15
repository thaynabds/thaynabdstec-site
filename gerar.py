#!/usr/bin/env python3
"""Gera o portfólio estático em site/ nos 10 idiomas: pt na raiz e os demais em /<código>/.
Tudo passa por html.escape: nada do dados.py/idiomas.py vira HTML cru."""
from html import escape as e
from pathlib import Path
import re
import shutil

from dados import PESSOA, TEXTOS, PROJETOS, EXPERIENCIA, COMPETENCIAS, COMPETENCIAS_EN
from idiomas import IDIOMAS, PROJETOS_TRAD, EXPERIENCIA_TRAD, COMPETENCIAS_TRAD
from secoes import FORMACAO, CERTIFICADOS, SECOES
from projetos_extra import PROJETOS_EXTRA

RAIZ = Path(__file__).parent
SAIDA = RAIZ / "site"
DOMINIO = "https://thaynabdstec.com"

# Ordem do seletor de idioma. pt fica na raiz; os demais em /<código>/.
ORDEM = ["pt", "en", "es", "zh", "hi", "ar", "fr", "bn", "id", "ur"]
NOMES = {"pt": "Português", "en": "English", **{k: v["nome_idioma"] for k, v in IDIOMAS.items()}}
LANG_TAG = {"pt": "pt-BR", "en": "en", **{k: v["lang"] for k, v in IDIOMAS.items()}}
RTL = {"ar", "ur"}
SKIP = {"pt": "Pular para o conteúdo", "en": "Skip to content", "es": "Saltar al contenido", "zh": "跳到内容",
        "hi": "सामग्री पर जाएँ", "ar": "تخطَّ إلى المحتوى", "fr": "Aller au contenu", "bn": "বিষয়বস্তুতে যান",
        "id": "Lewati ke konten", "ur": "مواد پر جائیں"}
ROTULO_IDIOMA = {"pt": "Idioma", "en": "Language", **{k: v["outro_idiomas"] for k, v in IDIOMAS.items()}}


def pasta(code):
    return "" if code == "pt" else code + "/"


def dados_do_idioma(code):
    """Devolve (textos, projetos, experiências, competências) no mesmo formato para todos os idiomas."""
    if code in ("pt", "en"):
        t = TEXTOS[code]
        en = code == "en"
        projetos = []
        for emoji, npt, nen, dpt, den, tec, links, no_ar in PROJETOS:
            rotulos = [(rot_en if en else rot_pt) for rot_pt, rot_en, _ in links]
            ligacoes = [(rot, u) for rot, (_, _, u) in zip(rotulos, links)]
            projetos.append((emoji, nen if en else npt, den if en else dpt, tec, ligacoes, no_ar))
        exps = [(cen if en else cpt, den_ if en else dpt_, oen if en else opt, xen if en else xpt)
                for cpt, cen, opt, oen, dpt_, den_, xpt, xen in EXPERIENCIA]
        return t, projetos + cards_extra(code), exps, (COMPETENCIAS_EN if en else COMPETENCIAS)
    t = IDIOMAS[code]
    projetos = []
    for i, (emoji, _npt, _nen, _dpt, _den, tec, links, no_ar) in enumerate(PROJETOS):
        nome, desc, rotulos = PROJETOS_TRAD[code][i]
        ligacoes = [(rot, u) for rot, (_, _, u) in zip(rotulos, links)]
        projetos.append((emoji, nome, desc, tec, ligacoes, no_ar))
    exps = [(c[0], c[1], c[2], c[3]) for c in EXPERIENCIA_TRAD[code]]
    return t, projetos + cards_extra(code), exps, COMPETENCIAS_TRAD[code]


ESQUEMA = re.compile(r"^\s*([a-z][a-z0-9+.-]*):", re.I)
ESQUEMAS_OK = {"http", "https", "mailto", "tel"}


def link(url, rotulo, classe=""):
    # Só http(s), mailto, tel e caminhos do próprio site: "javascript:" e "data:" nunca viram href.
    esquema = ESQUEMA.match(url)
    if esquema and esquema.group(1).lower() not in ESQUEMAS_OK:
        raise ValueError(f"link recusado: {url!r}")
    externo = url.startswith("http")
    alvo = ' target="_blank" rel="noopener noreferrer"' if externo else ""
    cls = f' class="{classe}"' if classe else ""
    return f'<a href="{e(url)}"{cls}{alvo}>{e(rotulo)}</a>'


def seletor(atual):
    itens = []
    for c in ORDEM:
        marca = ' aria-current="true"' if c == atual else ""
        itens.append(f'<li><a href="/{pasta(c)}" hreflang="{LANG_TAG[c]}"{marca}>{e(NOMES[c])}</a></li>')
    return (f'<details class="idiomas"><summary>{e(ROTULO_IDIOMA[atual])}: {e(NOMES[atual])}</summary>'
            f'<ul>{"".join(itens)}</ul></details>')


def extras(code):
    """Formação, certificados, voluntariado e idiomas, na seção de experiência."""
    s = SECOES.get(code, SECOES["en"])
    formacao = "".join(
        f"<li><strong>{e(inst)}</strong> · {e(curso)} · {e(periodo)}</li>"
        for (inst, _c, periodo), curso in zip(FORMACAO, s["cursos"]))
    certs = "".join(f"<li>{e(titulo)} · {e(inst)} · {e(data)}</li>" for titulo, inst, data in CERTIFICADOS)
    vol = s["vol"]
    idiomas = "".join(f"<li>{e(lingua)} · {e(nivel)}</li>" for lingua, nivel in s["idiomas_lista"])
    return (f'<h3>{e(s["formacao"])}</h3><ul>{formacao}</ul>'
            f'<h3>{e(s["certificados"])}</h3><ul>{certs}</ul>'
            f'<h3>{e(s["voluntariado"])}</h3><p><strong>{e(vol["título"])}</strong><br>{e(vol["local"])}<br>{e(vol["texto"])}</p>'
            f'<h3>{e(s["idiomas"])}</h3><ul>{idiomas}</ul>')


def _prefixo(code):
    return "" if code == "pt" else f"{code}/"


def _caminho_projeto(code, slug):
    """URL da página própria do projeto: thaynabdstec.com/<slug>/ (pt) ou /<idioma>/<slug>/."""
    return f"/{_prefixo(code)}{slug}/"


# Rótulos do bloco de contato. Idiomas sem tradução própria usam o inglês.
CONTATO_ROTULOS = {
    "pt": {"tel": "Telefone", "email": "E-mail", "email_acad": "E-mail acadêmico", "linkedin": "LinkedIn",
           "github": "GitHub", "site": "Site", "portfolio": "Portfólio anterior", "dio": "DIO",
           "lattes": "Lattes", "cv": "Currículo em PDF"},
    "en": {"tel": "Phone", "email": "E-mail", "email_acad": "Academic e-mail", "linkedin": "LinkedIn",
           "github": "GitHub", "site": "Website", "portfolio": "Previous portfolio", "dio": "DIO",
           "lattes": "Lattes", "cv": "Résumé (PDF)"},
}


def contato_lista(code):
    r = CONTATO_ROTULOS.get(code, CONTATO_ROTULOS["en"])
    cv = PESSOA["cv_en"] if code == "en" else PESSOA["cv_pt"]
    itens = [
        (r["tel"], "(81) 97912-6121", "tel:+5581979126121"),
        (r["email"], PESSOA["email"], "mailto:" + PESSOA["email"]),
        (r["email_acad"], "thayna.silva4815352@edu.pe.senac.br", "mailto:thayna.silva4815352@edu.pe.senac.br"),
        (r["linkedin"], "linkedin.com/in/thaynabds", PESSOA["linkedin"]),
        (r["github"], "github.com/thaynabds", PESSOA["github"]),
        (r["site"], "thaynabdstec.com", "https://thaynabdstec.com/"),
        (r["portfolio"], "thaynabds.github.io/cv", "https://thaynabds.github.io/cv/"),
        (r["dio"], "web.dio.me/users/thaynabds", "https://web.dio.me/users/thaynabds"),
        (r["lattes"], "lattes.cnpq.br/9706695368434002", "https://lattes.cnpq.br/9706695368434002"),
        (r["cv"], "PDF", cv),
    ]
    return '<ul class="contatos">' + "".join(
        f"<li><strong>{e(rot)}:</strong> {link(url, texto)}</li>" for rot, texto, url in itens) + "</ul>"


def readme_html(slug):
    """Corpo do README do repositório (convertido em projetos-md/). Links relativos viram texto,
    porque o README aponta para arquivos que não existem no portfólio."""
    # Cópias de README saíram do portfólio: o site só mostra projetos rodando de verdade.
    return ""
    arq = RAIZ / "projetos-md" / f"{slug}.html"
    if not arq.exists():
        return ""
    corpo = arq.read_text(encoding="utf-8")
    corpo = re.sub(r'<a href="(?!https?:|#|mailto:)[^"]*"[^>]*>(.*?)</a>', r"\1", corpo, flags=re.S)
    # Links para o domínio da equipe (GrupoTP/Polyclub) saem: o portfólio mostra só a demonstração própria.
    corpo = re.sub(r'<a href="[^"]*(?:grupotp|polyclub)[^"]*"[^>]*>(.*?)</a>', r"\1", corpo, flags=re.S | re.I)
    # Parágrafos e itens que citam a infraestrutura da equipe (domínios, contas de teste) também saem.
    corpo = re.sub(r'<(p|li|h[1-6]|td|th)\b[^>]*>(?:(?!</\1>).)*?(?:polyclub|grupotp)(?:(?!</\1>).)*?</\1>', "", corpo, flags=re.S | re.I)
    # Chaves de exemplo ("sk-xxxx") viram um texto neutro, para o portfólio não parecer ter segredo.
    corpo = re.sub(r"sk-x+", "sua-chave-aqui", corpo)
    return f'<section class="readme" aria-label="README">{corpo}</section>'


def cards_extra(code):
    """Cards dos projetos sem deploy público; o link leva à página própria em thaynabdstec.com."""
    lang = "pt" if code == "pt" else "en"
    if code == "pt":
        rot_demo, rot_cod = "Demonstração", "Código"
    else:
        rot_demo, rot_cod = "Demo", "Code"
    out = []
    for p in PROJETOS_EXTRA:
        if not p.get("card", True):
            continue
        # Sem página própria: o card leva à demonstração ao vivo (se existir) e ao código.
        ligacoes = ([(rot_demo, p["demo"]["url"])] if p.get("demo", {}).get("url", "").startswith("/") else []) + [(rot_cod, p["codigo"])]
        out.append((p["emoji"], p["nome"][lang], p["desc"][lang], p["tec"], ligacoes, False))
    return out


def projeto_pagina(code, p):
    """Página própria de um projeto sem deploy público (mesmo visual do portfólio)."""
    lang = "pt" if code == "pt" else "en"
    voltar = {"pt": "← Voltar ao portfólio", "en": "← Back to the portfolio"}[lang]
    aviso = {
        "pt": "Este projeto não tem uma versão no ar: é um projeto de estudo ou protótipo. O código está no GitHub.",
        "en": "This project is not running online: it is a study project or prototype. The code is on GitHub.",
    }[lang]
    home = f"/{_prefixo(code)}"
    return f"""<!doctype html>
<html lang="{LANG_TAG[code]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(p['nome'][lang])} · thaynabdstec</title>
<meta name="description" content="{e(p['desc'][lang])}">
<link rel="canonical" href="{DOMINIO}{_caminho_projeto(code, p['slug'])}">
<link rel="icon" href="/assets/thayna-icone.webp">
<link rel="stylesheet" href="/assets/estilo-v3.css?v=3">
</head>
<body>
<header class="topo"><nav class="nav" aria-label="Menu"><a class="marca" href="{home}"><img src="/assets/thayna-icone.webp" alt="" width="36" height="36">thaynabdstec</a></nav></header>
<main id="conteudo">
<section class="heroi"><div>
  <p class="papel"><span aria-hidden="true">{p['emoji']}</span> {e(p['nome'][lang])}</p>
  <p class="chamada">{e(p['tec'])}</p>
  <p>{e(p['desc'][lang])}</p>
  <p class="intro">{e(p['aviso'][lang]) if 'aviso' in p else e(aviso)}</p>
  {('<p class="acoes">' + link(p['api'], 'API', 'botao secundario') + '</p>') if p.get('api') else ''}
  {('<p class="acoes">' + link(p['demo']['url'], p['demo'][lang], 'botao') + '</p>') if p.get('demo') else ''}
  {('<p class="acoes">' + link(p['prototipo']['url'], p['prototipo'][lang], 'botao secundario') + '</p>') if p.get('prototipo') else ''}
  <div class="acoes">{link(p['codigo'], 'GitHub', 'botao')} {link(home, voltar, 'botao secundario')}</div>
</div></section>
{readme_html(p['slug'])}
</main>
<footer class="rodape"><p>© 2026 {e(PESSOA['nome'])}</p></footer>
</body>
</html>
"""


DEMO_CLIENTES_HTML = """<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Demonstração · API de clientes · thaynabdstec</title>
<meta name="description" content="Demonstração ao vivo da API de clientes com padrões de projeto: entre, cadastre um cliente e veja a lista.">
<link rel="canonical" href="DOMINIO/clientes-demo/">
<link rel="icon" href="/assets/thayna-icone.webp">
<link rel="stylesheet" href="/assets/estilo-v3.css?v=3">
</head>
<body>
<header class="topo"><nav class="nav" aria-label="Menu"><a class="marca" href="/"><img src="/assets/thayna-icone.webp" alt="" width="36" height="36">thaynabdstec</a></nav></header>
<main id="conteudo">
<section class="heroi"><div>
  <p class="papel"><span aria-hidden="true">🧩</span> API de clientes com padrões de projeto</p>
  <p class="chamada">Spring Boot · gateway · JWT · endereço por CEP</p>
  <p class="intro">Demonstração real: a API roda no servidor de Thayná. Entre com o usuário e a senha de demonstração, cadastre um cliente e veja a lista.</p>
  <p class="intro"><strong>Usuário:</strong> admin · <strong>Senha:</strong> admin123</p>
</div></section>

<section id="entrar"><h2>1. Entrar</h2>
  <form id="form-login" class="formulario">
    <label>Usuário <input name="usuario" value="admin" autocomplete="username" required></label>
    <label>Senha <input name="senha" type="password" value="admin123" autocomplete="current-password" required></label>
    <button class="botao" type="submit">Entrar na API</button>
  </form>
  <p id="status-login" class="intro" role="status"></p>
</section>

<section id="cadastrar" hidden><h2>2. Cadastrar cliente</h2>
  <form id="form-cliente" class="formulario">
    <label>Nome <input name="name" required maxlength="120"></label>
    <label>E-mail <input name="email" type="email" required maxlength="120"></label>
    <label>Documento (CPF ou CNPJ) <input name="document" required maxlength="18"></label>
    <label>Tipo
      <select name="customerType"><option value="INDIVIDUAL">Pessoa física</option><option value="BUSINESS">Pessoa jurídica</option></select>
    </label>
    <label>CEP <input name="cep" required maxlength="9" placeholder="50030-000"></label>
    <label>Número <input name="number" required maxlength="10"></label>
    <button class="botao" type="submit">Cadastrar</button>
  </form>
  <p id="status-cliente" class="intro" role="status"></p>
</section>

<section id="lista" hidden><h2>3. Clientes cadastrados</h2>
  <button class="botao secundario" id="atualizar" type="button">Atualizar lista</button>
  <ul id="clientes" class="contatos"></ul>
</section>
</main>
<footer class="rodape"><p>© 2026 Thayná Batista da Silva · <a href="/">Voltar ao portfólio</a></p></footer>
<script src="/clientes-demo/demo.js" defer></script>
</body>
</html>
"""

DEMO_CLIENTES_JS = """(() => {
  const API = '/design-patterns/api';
  let token = null;
  const status = (id, msg) => { document.getElementById(id).textContent = msg; };
  const mostrar = (id) => { document.getElementById(id).hidden = false; };

  async function carregar() {
    const res = await fetch(API + '/customers', { headers: { Authorization: 'Bearer ' + token } });
    const lista = document.getElementById('clientes');
    lista.replaceChildren();
    if (!res.ok) { status('status-cliente', 'Não foi possível carregar a lista (' + res.status + ').'); return; }
    const dados = await res.json();
    const itens = Array.isArray(dados) ? dados : (dados.content || []);
    if (!itens.length) { const li = document.createElement('li'); li.textContent = 'Nenhum cliente ainda. Cadastre o primeiro.'; lista.append(li); return; }
    for (const c of itens) {
      const li = document.createElement('li');
      const strong = document.createElement('strong'); strong.textContent = c.name || 'Cliente';
      li.append(strong, document.createTextNode(' · ' + (c.email || '') + ' · ' + (c.customerType || '')));
      if (c.address) li.append(document.createTextNode(' · ' + (c.address.street || c.address.logradouro || '')));
      lista.append(li);
    }
  }

  document.getElementById('form-login').addEventListener('submit', async (e) => {
    e.preventDefault();
    const f = new FormData(e.target);
    status('status-login', 'Entrando…');
    const res = await fetch(API + '/auth/login', {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ username: f.get('usuario'), password: f.get('senha') })
    });
    if (!res.ok) { status('status-login', 'Usuário ou senha inválidos.'); return; }
    token = (await res.json()).token;
    status('status-login', 'Dentro da API. Agora cadastre um cliente.');
    mostrar('cadastrar'); mostrar('lista'); carregar();
  });

  document.getElementById('form-cliente').addEventListener('submit', async (e) => {
    e.preventDefault();
    const f = new FormData(e.target);
    const corpo = Object.fromEntries(f.entries());
    status('status-cliente', 'Cadastrando…');
    const res = await fetch(API + '/customers', {
      method: 'POST', headers: { 'Content-Type': 'application/json', Authorization: 'Bearer ' + token },
      body: JSON.stringify(corpo)
    });
    if (res.status === 201 || res.ok) { status('status-cliente', 'Cliente cadastrado.'); e.target.reset(); carregar(); }
    else { status('status-cliente', 'Não foi possível cadastrar (' + res.status + '). Confira os dados, como CEP e documento.'); }
  });

  document.getElementById('atualizar').addEventListener('click', carregar);
})();
"""

ICONE_SECAO = {"sobre": "👤", "projetos": "🚀", "experiencia": "💼", "competencias": "🧰", "contato": "✉️"}
ICONE_COMP = ["☕", "🎨", "📱", "🗄️", "🐍", "🧪", "🐳", "🤖", "✍️"]
ALT_BANNER = {
    "pt": "Banner com o nome e os contatos de Thayná Batista da Silva",
    "en": "Banner with Thayná Batista da Silva's name and contact details",
}


def _demo_acessos():
    """Logins de teste das demonstrações ficam num arquivo local fora do repositório; sem ele, não há pop-up."""
    try:
        from demo_acessos import DEMO_ACESSOS
    except ModuleNotFoundError:
        return []
    return DEMO_ACESSOS


def _acessos_idx():
    DEMO_ACESSOS = _demo_acessos()
    return {d["link"]: (i, d) for i, d in enumerate(DEMO_ACESSOS)}


def botao_ou_link(code, url, rotulo):
    """Demonstração com login abre o pop-up dela; as demais continuam como link."""
    achado = _acessos_idx().get(url)
    if not achado:
        return link(url, rotulo, "botao pequeno")
    idx, _ = achado
    return f'<button type="button" class="botao pequeno acessos-disparo" aria-controls="acessos-{idx}-{code}" aria-expanded="false" data-alvo="acessos-{idx}-{code}">{e(rotulo)}</button>'


def popups_demo(code):
    """Um pop-up por demonstração com login: fica escondido e só aparece quando a pessoa clica nela no card."""
    DEMO_ACESSOS = _demo_acessos()
    if not DEMO_ACESSOS:
        return ""
    lang = "pt" if code == "pt" else "en"
    t = {
        "pt": {"abrir": "Abrir a demonstração", "copiar": "Copiar", "feito": "Copiado", "fechar": "Fechar", "usuario": "Usuário", "senha": "Senha", "acesso": "Acesso à demonstração"},
        "en": {"abrir": "Open the demo", "copiar": "Copy", "feito": "Copied", "fechar": "Close", "usuario": "User", "senha": "Password", "acesso": "Demo login"},
    }[lang]
    saida = ['<link rel="stylesheet" href="/assets/acessos.css">']
    for i, d in enumerate(DEMO_ACESSOS):
        nome = d["projeto"][lang]
        # "abrir" é o endereço do app onde as contas foram testadas (padrão: o próprio link do card).
        corpo = [f'<a class="acessos-ir" href="{e(d.get("abrir", d["link"]))}" target="_blank" rel="noopener">{e(t["abrir"])} ↗</a>']
        for pn in d["paineis"]:
            corpo.append(f'<p class="acessos-painel-nome">{e(pn["nome"][lang])}</p>')
            if pn.get("abrir"):
                # Painel com endereço próprio (ex.: /admin/ do MedCall, conforme o README do GitHub).
                corpo.append(f'<a class="acessos-ir" href="{e(pn["abrir"])}" target="_blank" rel="noopener">{e(t["abrir"])} ↗</a>')
            for rotulo, valor in ((t["usuario"], pn["usuario"]), (t["senha"], pn["senha"])):
                corpo.append(
                    f'<div class="acessos-campo"><input readonly aria-label="{e(rotulo)}" value="{e(valor)}">'
                    f'<button type="button" class="acessos-copiar" data-rotulo="{e(t["copiar"])}" data-feito="{e(t["feito"])}" '
                    f'data-copiar="{e(valor)}">{e(t["copiar"])}</button></div>')
        saida.append(
            f'<section id="acessos-{i}-{code}" class="acessos-painel" hidden aria-label="{e(t["acesso"])}: {e(nome)}">'
            f'<div class="acessos-cab"><strong>{e(t["acesso"])}: {e(nome)}</strong>'
            f'<button type="button" class="acessos-fechar" aria-label="{e(t["fechar"])}">×</button></div>'
            + "".join(corpo) + '</section>')
    saida.append('<script src="/assets/acessos.js" defer></script>')
    return "".join(saida)


def pagina(code):
    t, projetos, exps, comps = dados_do_idioma(code)
    dir_attr = ' dir="rtl"' if code in RTL else ""
    menu = "".join(f'<li><a href="#{a}">{e(r)}</a></li>' for a, r in t["menu"])
    cv = PESSOA["cv_en"] if code == "en" else PESSOA["cv_pt"]
    cards = []
    for emoji, nome, desc, tec, ligacoes, no_ar in projetos:
        botoes = " ".join(botao_ou_link(code, u, rot) for rot, u in ligacoes)
        selo = f'<span class="selo">{e(t["no_ar"])}</span>' if no_ar else ""
        cards.append(
            f'<article class="card"><div class="card-topo"><span class="emoji" aria-hidden="true">{emoji}</span>{selo}</div>'
            f'<h3>{e(nome)}</h3><p>{e(desc)}</p>'
            f'<p class="tec">{e(tec)}</p><div class="acoes">{botoes}</div></article>')
    exp = "".join(
        f'<li><div class="exp-cab"><h3>{e(c)}</h3><span class="data">{e(d)}</span></div>'
        f'<p class="org">{e(o)}</p><p>{e(x)}</p></li>'
        for c, d, o, x in exps)
    comp = "".join(f'<div class="comp"><h3><span aria-hidden="true">{ICONE_COMP[n % len(ICONE_COMP)]}</span> {e(g)}</h3><p>{e(i)}</p></div>' for n, (g, i) in enumerate(comps))
    sobre = "".join(f"<p>{e(p)}</p>" for p in t["sobre"])
    alt_foto = {
        "pt": "Avatar roxo da Thayná com um lobo, um gato e um dragão",
        "en": "Purple avatar of Thayná with a wolf, a cat and a dragon",
    }.get(code, "Thayná")
    alternativos = "".join(f'<link rel="alternate" hreflang="{LANG_TAG[c]}" href="{DOMINIO}/{pasta(c)}">' for c in ORDEM)
    return f"""<!doctype html>
<html lang="{LANG_TAG[code]}"{dir_attr}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t['titulo'])}</title>
<meta name="description" content="{e(t['descricao'])}">
<meta property="og:title" content="{e(t['titulo'])}">
<meta property="og:description" content="{e(t['descricao'])}">
<meta property="og:image" content="{DOMINIO}/assets/thayna-v3.webp">
<meta property="og:url" content="{DOMINIO}/{pasta(code)}">
<link rel="canonical" href="{DOMINIO}/{pasta(code)}">
{alternativos}
<link rel="alternate" hreflang="x-default" href="{DOMINIO}/">
<link rel="icon" href="/assets/thayna-icone.webp">
<link rel="stylesheet" href="/assets/estilo-v3.css?v=3">
</head>
<body>
<a class="pular" href="#conteudo">{e(SKIP[code])}</a>
<header class="topo">
  <nav class="nav" aria-label="Menu">
    <a class="marca" href="#inicio"><img src="/assets/thayna-icone.webp" alt="" width="36" height="36">thaynabdstec</a>
    <button class="menu-botao" aria-expanded="false" aria-controls="menu">☰<span class="sr">Menu</span></button>
    <ul id="menu">{menu}<li>{seletor(code)}</li></ul>
  </nav>
</header>
<main id="conteudo">
<section id="inicio" class="heroi">
  <img class="avatar" src="/assets/thayna-v3.webp" alt="{e(alt_foto)}" width="200" height="200">
  <div>
    <h1>{e(PESSOA['nome'])}</h1>
    <p class="papel">{e(t['papel'])}</p>
    <p class="chamada">{e(t['chamada'])}</p>
    <p class="aberta">{e(t['aberta'])}</p>
    <p class="destaque">{e(t['destaque'])}</p>
    <div class="acoes">{link('#projetos', t['botao_projetos'], 'botao')} {link(cv, t['botao_cv'], 'botao secundario')}</div>
  </div>
</section>
<section id="sobre"><h2><span aria-hidden="true">{ICONE_SECAO['sobre']}</span> {e(t['sobre_titulo'])}</h2>{sobre}</section>
<section id="projetos"><h2><span aria-hidden="true">{ICONE_SECAO['projetos']}</span> {e(t['projetos_titulo'])}</h2><p class="intro">{e(t['projetos_intro'])}</p><div class="grade">{''.join(cards)}</div></section>
<section id="experiencia"><h2><span aria-hidden="true">{ICONE_SECAO['experiencia']}</span> {e(t['experiencia_titulo'])}</h2><ul class="linha">{exp}</ul>{extras(code)}</section>
<section id="competencias"><h2><span aria-hidden="true">{ICONE_SECAO['competencias']}</span> {e(t['competencias_titulo'])}</h2><div class="comps">{comp}</div></section>
<section id="contato"><h2><span aria-hidden="true">{ICONE_SECAO['contato']}</span> {e(t['contato_titulo'])}</h2><p>{e(t['contato_texto'])}</p>
  {contato_lista(code)}
</section>
</main>
<footer class="rodape"><p>© 2026 {e(PESSOA['nome'])} · {e(t['rodape'])}</p></footer>
{popups_demo(code)}
<script src="/assets/menu.js" defer></script>
<script src="/assets/accessability-widget.js" defer></script>
</body>
</html>
"""


def gravar(code):
    d = SAIDA if code == "pt" else SAIDA / code
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(pagina(code), encoding="utf-8")


def main():
    if SAIDA.exists():
        shutil.rmtree(SAIDA)
    SAIDA.mkdir(parents=True)
    shutil.copytree(RAIZ / "assets", SAIDA / "assets")
    for code in ORDEM:
        gravar(code)
    # Demonstração só com deploy real do sistema, usando o front-end do próprio repositório
    # (pedido de 02/12/2026). As telas feitas à parte em demos/ e a clientes-demo não são mais publicadas.
    (SAIDA / "404.html").write_text(
        '<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
        '<title>Página não encontrada</title><link rel="stylesheet" href="/assets/estilo-v3.css?v=3"></head><body><main>'
        '<section class="heroi"><div><h1>404</h1><p>Página não encontrada · Page not found</p>'
        '<p><a class="botao" href="/">thaynabdstec.com</a></p></div></section></main></body></html>\n', encoding="utf-8")
    (SAIDA / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {DOMINIO}/sitemap.xml\n", encoding="utf-8")
    urls = "".join(f"<url><loc>{DOMINIO}/{pasta(c)}</loc></url>" for c in ORDEM)
    (SAIDA / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + urls + "</urlset>\n",
        encoding="utf-8")
    print("SITE_OK", SAIDA)


if __name__ == "__main__":
    main()
