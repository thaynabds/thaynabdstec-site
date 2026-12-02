#!/usr/bin/env node
// Verificações dos critérios do GATES.md. Cada subcomando imprime um marcador *_OK só quando tudo passou; senão sai com 1.
import { execFileSync } from "node:child_process";
import { existsSync, readdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

import { dirname } from "node:path";
import { fileURLToPath } from "node:url";

// Caminhos e o IP de origem vêm do ambiente, para não ficarem no repositório público.
const AQUI = dirname(fileURLToPath(import.meta.url));
const JDQ = process.env.JDQ_DIR || join(process.env.HOME, "Documentos/Claude/JDQ-e2e-termos");
const SITE = join(AQUI, "site");
const ORIGEM = process.env.THAYNABDSTEC_ORIGEM || "";
const falha = (m) => { console.error("FALHOU: " + m); process.exit(1); };
const sh = (cmd, args, opts = {}) => execFileSync(cmd, args, { encoding: "utf8", stdio: ["ignore", "pipe", "pipe"], ...opts });
const pegar = async (url) => { const r = await fetch(url, { redirect: "manual" }); return { status: r.status, h: r.headers, corpo: await r.text() }; };

const verificacoes = {
  // Os commits novos da develop: e-mail dela e nenhuma linha de crédito para IA.
  async commits() {
    sh("git", ["-C", JDQ, "fetch", "-q", "origin"]);
    try { sh("git", ["-C", JDQ, "merge-base", "--is-ancestor", "feature/candidatura-simples", "origin/develop"]); }
    catch { falha("feature/candidatura-simples ainda não está na origin/develop"); }
    // Só os commits deste trabalho: o merge do #308 na develop e o que ele trouxe.
    const merge = sh("git", ["-C", JDQ, "log", "origin/develop", "--merges", "--grep=Merge #308", "-1", "--format=%H"]).trim();
    if (!merge) falha("merge do #308 não encontrado na origin/develop");
    const log = sh("git", ["-C", JDQ, "log", merge + "^1.." + merge, "--format=%ae|%ce%n%B%n---"]);
    if (!log.trim()) falha("nenhum commit novo encontrado");
    for (const linha of log.split("\n").filter((l) => l.includes("|") && l.includes("@"))) {
      if (linha !== "thaynabdstec@gmail.com|thaynabdstec@gmail.com" && /^[^ ]+@[^ ]+\|[^ ]+@[^ ]+$/.test(linha)) falha("commit com outro e-mail: " + linha);
    }
    if (/co-authored-by:\s*claude|generated with|claude code|feito com ia/i.test(log)) falha("mensagem com crédito para IA");
    console.log("COMMITS_OK");
  },
  // CI do GitHub: todas as verificações do último commit do PR terminaram com sucesso (ou foram puladas).
  async ci() {
    const pr = process.argv[3];
    if (!/^\d+$/.test(pr ?? "")) falha("use: ci <número do PR>");
    const sha = sh("gh", ["api", "repos/thaynabds/JobDragonQuest/pulls/" + pr, "--jq", ".head.sha"]).trim();
    const runs = JSON.parse(sh("gh", ["api", "repos/thaynabds/JobDragonQuest/commits/" + sha + "/check-runs?per_page=100", "--jq", "[.check_runs[] | {name, status, conclusion}]"]));
    if (!runs.length) falha("nenhuma verificação no PR " + pr);
    const ruins = runs.filter((r) => r.status !== "completed" || !["success", "skipped", "neutral"].includes(r.conclusion));
    if (ruins.length) falha("PR " + pr + ": " + ruins.map((r) => `${r.name}=${r.conclusion ?? r.status}`).join(", "));
    console.log(`CI_${pr}_OK (${runs.length} verificações)`);
  },
  // O site no ar já é a versão nova: o bundle tem a rota da Candidatura Automática.
  async jobdragonNoAr() {
    const { status, corpo } = await pegar("https://jobdragon.works/");
    if (status !== 200) falha("jobdragon.works respondeu " + status);
    const js = [...corpo.matchAll(/src="(\/assets\/[^"]+\.js)"/g)].map((m) => m[1]);
    if (!js.length) falha("bundle não encontrado");
    const textos = await Promise.all(js.map(async (p) => (await pegar("https://jobdragon.works" + p)).corpo));
    if (!textos.some((t) => t.includes("candidatura-automatica"))) falha("versão nova ainda não publicada");
    console.log("JOBDRAGON_NO_AR_OK");
  },
  // Descrição dos repositórios: produto pago, no ar, domínio próprio; nada de "avaliação".
  async descricoes() {
    for (const repo of ["thaynabds/JobDragonQuest", "thaynabds/JobDragonQuest-publico"]) {
      const d = sh("gh", ["api", "repos/" + repo, "--jq", ".description + \" \" + (.homepage // \"\")"]);
      if (!d.includes("jobdragon.works")) falha(repo + " sem jobdragon.works na descrição/site");
      if (/avalia|portf[oó]lio|estudo|evaluation/i.test(d)) falha(repo + " ainda fala em avaliação: " + d.trim());
    }
    console.log("DESCRICOES_OK");
  },
  // O build local do portfólio está completo e sem segredo.
  async portfolioLocal() {
    for (const p of ["index.html", "en/index.html", "404.html", "assets/estilo-v3.css", "assets/menu.js", "assets/thayna-v3.webp", "assets/accessability-widget.js", "assets/fonts/OpenDyslexic-Regular.woff",
      "ProjectCongoGreyParrot/index.html", "AccessAbilityWidget/demo/index.html", "AeroclubeAsasAbertas/index.html", "FIN/index.html", "cv/index.html"]) {
      if (!existsSync(join(SITE, p))) falha("falta " + p);
    }
    const pt = readFileSync(join(SITE, "index.html"), "utf8");
    for (const s of ["Job Dragon", "Planner Comercial", "/ProjectCongoGreyParrot/", 'href="#projetos"', 'href="#contato"']) if (!pt.includes(s)) falha("index sem " + s);
    if (/<script(?![^>]*src=)/i.test(pt)) falha("index com script inline (quebraria o CSP)");
    const segredo = /sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{30,}|-----BEGIN [A-Z ]*PRIVATE KEY/;
    const andar = (d) => readdirSync(d).flatMap((n) => { const c = join(d, n); return statSync(c).isDirectory() ? andar(c) : [c]; });
    for (const f of andar(SITE)) {
      if (/(^|\/)\.[^/]+/.test(f.slice(SITE.length))) falha("arquivo oculto publicado: " + f);
      if (/\.(html|js|css|json|txt|xml)$/.test(f) && segredo.test(readFileSync(f, "utf8"))) falha("possível segredo em " + f);
    }
    console.log("PORTFOLIO_LOCAL_OK");
  },
  // O portfólio está no ar pelo Cloudflare, com os sub-caminhos e os cabeçalhos de segurança.
  async portfolioNoAr() {
    const raiz = await pegar("https://thaynabdstec.com/");
    if (raiz.status !== 200 || !raiz.corpo.includes("Thayná Batista da Silva")) falha("página principal: " + raiz.status);
    if (!/cloudflare/i.test(raiz.h.get("server") ?? "")) falha("não está passando pelo Cloudflare (proxy desligado?)");
    for (const h of ["content-security-policy", "strict-transport-security", "x-content-type-options"]) if (!raiz.h.get(h)) falha("sem cabeçalho " + h);
    for (const p of ["/en/", "/ProjectCongoGreyParrot/", "/AccessAbilityWidget/demo/", "/AeroclubeAsasAbertas/", "/FIN/", "/cv/"]) {
      const r = await pegar("https://thaynabdstec.com" + p);
      if (r.status !== 200) falha(p + " respondeu " + r.status);
    }
    const git = await pegar("https://thaynabdstec.com/.git/config");
    if (git.status === 200) falha(".git exposto");
    console.log("PORTFOLIO_NO_AR_OK");
  },
  // Quem acessa o IP do servidor direto (sem Cloudflare) não recebe o site.
  async origemFechada() {
    if (!ORIGEM) falha("defina THAYNABDSTEC_ORIGEM com o IP do servidor");
    let saida = "";
    try { saida = sh("curl", ["-sS", "-m", "10", "-o", "/dev/null", "-w", "%{http_code}", "--resolve", "thaynabdstec.com:443:" + ORIGEM, "https://thaynabdstec.com/"]); }
    catch { console.log("ORIGEM_FECHADA_OK"); return; }
    if (saida.trim() === "200") falha("origem responde 200 sem Cloudflare");
    console.log("ORIGEM_FECHADA_OK");
  },
};

const nome = process.argv[2];
if (!verificacoes[nome]) falha("use: " + Object.keys(verificacoes).join(" | "));
await verificacoes[nome]();
