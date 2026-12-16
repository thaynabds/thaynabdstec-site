// Confere as regras das demos (02/12/2026): projeto com front-end usa o próprio; demo feita à parte só para projeto sem front-end, e igual à pasta demo/ do GitHub.
// Uso:
//   node verificar-demos.mjs <site>                        falha se houver link ou pasta de demonstração inventada
//   node verificar-demos.mjs <site> --esperar-inventadas   controle positivo: passa só se ENCONTRAR inventadas
//   node verificar-demos.mjs <site> --reais                passa se as páginas apontam para os deploys reais
//   node verificar-demos.mjs - --ao-vivo                   no ar: inventadas dão 404 e os deploys reais respondem
import { readdirSync, readFileSync, statSync, existsSync } from "node:fs";
import { join } from "node:path";

// Demos feitas à parte para projetos que JÁ têm front-end no repositório: proibidas (usar o front-end real).
const INVENTADAS = ["congo-demo", "fin-demo"];
// Demos permitidas (projetos sem front-end): o site tem de publicar exatamente a pasta demo/ do repositório.
const NO_GITHUB = {
  "contabanco-demo": "ContaBanco---Simula-o-de-Conta-Banc-ria-via-Terminal",
  "voice-chatgpt-demo": "Conversando-por-Voz-Com-o-ChatGPT-Utilizando-Whisper-OpenAI-e-Python",
  "calculadora-demo": "CalculadoraDePartidasRankeadas",
  "sistema-academico-demo": "sistemaGerenciadorAcademico",
  "vetclinic-demo": "VeterinaryClinicThaynaBDSVet",
  "orcamento-demo": "API-Inteligente-com-Reconhecimento-de-Fala-e-Spring-Boot",
  "clientes-demo": "design-patterns-java-spring-github",
};
// Deploys reais e a página do projeto que deve apontar para cada um.
// Decisão da dona (15/12/2026): a API de Orçamento usa a demo /orcamento-demo/, sem link para o Render.
// Páginas por projeto saíram do site (b880e2b); o que hoje linka os deploys é o index.html.
const REAIS = [
  ["/FIN/", "index.html"],
  ["/ProjectCongoGreyParrot/", "index.html"],
  ["/gerenciador-tarefas-demo/", "index.html"],
  ["https://medcall.grupotp.polyclub.com.br/", "index.html"],
  ["/contabanco-demo/", "index.html"],
  ["/PlannerComercial/", "index.html"],
  ["/AccessAbilityWidget/demo/", "index.html"],
];
const [raiz, modo] = process.argv.slice(2);

if (modo === "--ao-vivo") {
  const base = "https://thaynabdstec.com";
  const erros = [];
  const pedir = async (url) => {
    try {
      const r = await fetch(url, { redirect: "manual", headers: { "user-agent": "verificar-demos" }, signal: AbortSignal.timeout(90_000) });
      return r.status;
    } catch {
      return 0;
    }
  };
  for (const nome of INVENTADAS) {
    const s = await pedir(`${base}/${nome}/`);
    if (s !== 404) erros.push(`/${nome}/ respondeu ${s} (esperado 404)`);
  }
  for (const alvo of [...REAIS.map(([a]) => a), ...Object.keys(NO_GITHUB).map((d) => `/${d}/`)]) {
    const url = alvo.startsWith("http") ? alvo + "/" : base + alvo;
    const s = await pedir(url);
    if (s < 200 || s >= 400) erros.push(`${alvo} respondeu ${s}`);
  }
  if (erros.length) {
    console.log("AO_VIVO_FALHOU");
    for (const e of erros) console.log(" - " + e);
    process.exit(1);
  }
  console.log("AO_VIVO_OK");
  process.exit(0);
}

if (modo === "--github") {
  // Compara byte a byte site/<demo>/ com a pasta demo/ do repositório no GitHub (clone novo, sem cache).
  const { execFileSync } = await import("node:child_process");
  const { mkdtempSync, rmSync } = await import("node:fs");
  const { tmpdir } = await import("node:os");
  const { createHash } = await import("node:crypto");
  const hash = (f) => createHash("sha256").update(readFileSync(f)).digest("hex");
  const lista = (d) => readdirSync(d).flatMap((n) => (statSync(join(d, n)).isDirectory() ? lista(join(d, n)).map((x) => join(n, x)) : [n])).sort();
  const tmp = mkdtempSync(join(tmpdir(), "demos-gh-"));
  const erros = [];
  try {
    for (const [demo, repo] of Object.entries(NO_GITHUB)) {
      const destino = join(tmp, repo);
      execFileSync("git", ["clone", "-q", "--depth", "1", `https://github.com/thaynabds/${repo}.git`, destino]);
      const gh = join(destino, "demo"), site = join(raiz, demo);
      if (!existsSync(gh)) { erros.push(`${repo} sem pasta demo/`); continue; }
      if (!existsSync(site)) { erros.push(`site sem ${demo}/`); continue; }
      const a = lista(gh), b = lista(site);
      if (JSON.stringify(a) !== JSON.stringify(b)) { erros.push(`${demo}: arquivos diferentes (${a.join(",")} x ${b.join(",")})`); continue; }
      for (const f of a) if (hash(join(gh, f)) !== hash(join(site, f))) erros.push(`${demo}/${f} difere do GitHub`);
    }
  } finally {
    rmSync(tmp, { recursive: true, force: true });
  }
  if (erros.length) { console.log("GITHUB_DIFERENTE"); for (const e of erros) console.log(" - " + e); process.exit(1); }
  console.log(`GITHUB_IGUAL ${Object.keys(NO_GITHUB).length}`);
  process.exit(0);
}

if (modo === "--curriculo") {
  // raiz = pasta dos currículos; confere a versão mais nova em PT e em EN (texto extraído com pdftotext).
  const { execFileSync } = await import("node:child_process");
  const versao = (n) => Number((n.match(/_v(\d+)/) || [0, -1])[1]);
  const pdfs = readdirSync(raiz).filter((n) => /_v\d+(_EN)?\.pdf$/.test(n));
  const maisNovo = (filtro) => pdfs.filter(filtro).sort((a, b) => versao(b) - versao(a))[0];
  const alvos = [maisNovo((n) => n.startsWith("Curriculo_")), maisNovo((n) => n.endsWith("_EN.pdf"))];
  const erros = [];
  for (const nome of alvos) {
    if (!nome) { erros.push("currículo não encontrado"); continue; }
    const texto = execFileSync("pdftotext", ["-layout", join(raiz, nome), "-"], { encoding: "utf8" });
    for (const inv of INVENTADAS) if (texto.includes(`/${inv}`)) erros.push(`${nome} cita /${inv}/`);
    for (const real of ["/FIN/", ...Object.keys(NO_GITHUB).map((d) => `/${d}/`)]) if (!texto.includes(real)) erros.push(`${nome} sem ${real}`);
  }
  if (erros.length) { console.log("CURRICULO_FALHOU"); for (const e of erros) console.log(" - " + e); process.exit(1); }
  console.log(`CURRICULO_OK ${alvos.join(" ")}`);
  process.exit(0);
}

if (!raiz || !existsSync(raiz)) {
  console.log("PASTA_INEXISTENTE");
  process.exit(2);
}

if (modo === "--reais") {
  const faltam = REAIS.filter(([alvo, pagina]) => {
    const arq = join(raiz, pagina);
    return !existsSync(arq) || !readFileSync(arq, "utf8").includes(`href="${alvo}`);
  });
  if (faltam.length) {
    console.log("REAIS_FALTANDO");
    for (const [alvo, pagina] of faltam) console.log(` - ${pagina} sem link para ${alvo}`);
    process.exit(1);
  }
  console.log(`REAIS_OK ${REAIS.length}`);
  process.exit(0);
}

const achados = [];
for (const nome of INVENTADAS) {
  if (existsSync(join(raiz, nome))) achados.push(`pasta ${nome}/`);
}
const padrao = new RegExp(`/(${INVENTADAS.join("|")})(/|["'?#])`);
const varrer = (dir) => {
  for (const nome of readdirSync(dir)) {
    const caminho = join(dir, nome);
    const info = statSync(caminho);
    if (info.isDirectory()) varrer(caminho);
    else if (/\.(html|xml|js|txt)$/.test(nome)) {
      const m = readFileSync(caminho, "utf8").match(padrao);
      if (m) achados.push(`${caminho.slice(raiz.length + 1)} -> /${m[1]}/`);
    }
  }
};
varrer(raiz);

if (modo === "--esperar-inventadas") {
  console.log(achados.length > 0 ? `CONTROLE_POSITIVO_OK ${achados.length}` : "CONTROLE_POSITIVO_FALHOU");
  process.exit(achados.length > 0 ? 0 : 1);
}
if (achados.length > 0) {
  console.log(`INVENTADAS_ENCONTRADAS ${achados.length}`);
  for (const a of achados.slice(0, 40)) console.log(" - " + a);
  process.exit(1);
}
console.log("SEM_DEMOS_INVENTADAS");
