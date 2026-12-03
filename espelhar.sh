#!/usr/bin/env bash
# Copia as páginas públicas (GitHub Pages) dos projetos para site/<Caminho>/, só com arquivos de site:
# nada de .git, scripts, .env, código-fonte ou cadernos. Uso: ./espelhar.sh (depois de ./gerar.py)
set -euo pipefail
cd "$(dirname "$0")"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
EXT='html|css|js|mjs|json|webmanifest|png|jpg|jpeg|webp|gif|svg|ico|pdf|woff|woff2|ttf|txt|xml|mp4|webm'

espelhar() { # repo  pasta-de-origem  caminho-no-site
  local repo="$1" origem="$2" destino="site/$3"
  git clone -q --depth 1 "https://github.com/thaynabds/$repo.git" "$TMP/$repo"
  mkdir -p "$destino"
  (cd "$TMP/$repo/$origem" && find . -type f -not -path './.git/*' -not -name '.*' -not -name 'google*.html' \
     -not -name 'package*.json' -not -name 'render.yaml' -not -path './node_modules/*' -not -path './src/*' -not -path './test/*' \
     | grep -E "\.($EXT)$" | grep -v -E '(^|/)(robots\.txt|sitemap\.xml)$' ) \
     | while IFS= read -r f; do mkdir -p "$destino/$(dirname "$f")"; cp "$TMP/$repo/$origem/$f" "$destino/$f"; done
  echo "ok $3 ($(du -sh "$destino" | cut -f1))"
}

espelhar CongoGreyParrot site ProjectCongoGreyParrot
# O contador e o histórico de testes (testes*.json) são gerados pelo GitHub Actions e não fica no Git: copia do GitHub Pages.
for f in testes.json testes-badge.json testes-historico.json; do
  curl -fsS --max-time 30 --proto =https "https://thaynabds.github.io/CongoGreyParrot/$f" -o "site/ProjectCongoGreyParrot/$f" \
    || echo "aviso: $f do Congo não baixado; a página mostra o aviso no lugar dos números"
done
espelhar accessability-widget . AccessAbilityWidget
espelhar AeroclubAsasAbertas . AeroclubeAsasAbertas
espelhar Construa-seu-Assistente-Virtual-com-Intelig-ncia-Artificial . FIN
espelhar cv . cv
# Demonstrações de projetos sem front-end: o código e a aparência ficam na pasta demo/ de cada repositório
# (regra de 02/12/2026: toda demo e toda mudança vão para o GitHub do projeto; o site só copia).
espelhar ContaBanco---Simula-o-de-Conta-Banc-ria-via-Terminal demo contabanco-demo
espelhar Conversando-por-Voz-Com-o-ChatGPT-Utilizando-Whisper-OpenAI-e-Python demo voice-chatgpt-demo
espelhar CalculadoraDePartidasRankeadas demo calculadora-demo
espelhar sistemaGerenciadorAcademico demo sistema-academico-demo
espelhar VeterinaryClinicThaynaBDSVet demo vetclinic-demo
espelhar API-Inteligente-com-Reconhecimento-de-Fala-e-Spring-Boot demo orcamento-demo
espelhar design-patterns-java-spring-github demo clientes-demo
echo ESPELHO_OK

# A demonstração do widget (site/AccessAbilityWidget/demo/) carrega ../src/accessability-widget.js: copia a versão hospedada.
mkdir -p site/AccessAbilityWidget/src && cp assets/accessability-widget.js site/AccessAbilityWidget/src/accessability-widget.js

# Planner Comercial: frontend do repositório da equipe, compilado com base /PlannerComercial/ (planner-dist/).
# A API fica no Render e chega por /api no mesmo domínio (nginx), então não há CORS.
if [ -d planner-dist ]; then mkdir -p site/PlannerComercial && cp -r planner-dist/. site/PlannerComercial/; else echo "planner-dist ausente: Planner Comercial não copiado"; fi
