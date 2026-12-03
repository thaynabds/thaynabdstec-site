# thaynabdstec.com — portfólio de Thayná Batista da Silva

<!-- testes -->[![Testes](https://img.shields.io/badge/testes-11%20automatizados-2e7d32)](.github/workflows/testes.yml)<!-- /testes -->

Código do site **https://thaynabdstec.com**: portfólio estático em 10 idiomas, gerado em Python.

> **Licença fechada.** Todos os direitos reservados. O código está aqui só para consulta; não é permitido usar, copiar ou criar derivados sem autorização por escrito. Veja [LICENSE](LICENSE).

## Rodar em 1 minuto

**Requisitos:** Python 3.10+, Git, Bash e Node.js 18+ (só para os verificadores). Nenhuma biblioteca extra.

```bash
git clone https://github.com/thaynabds/thaynabdstec-site.git && cd thaynabdstec-site && python3 gerar.py && bash espelhar.sh && python3 -m http.server 8000 -d site
```

**Como saber que funcionou:** o terminal mostra `SITE_OK` e depois `ESPELHO_OK`. Abra http://localhost:8000 e o portfólio aparece; troque o idioma no topo da página.

Para conferir o site gerado:

```bash
node verificar.mjs portfolioLocal && node verificar-demos.mjs site && node verificar-demos.mjs site --github
```

Saída esperada: `PORTFOLIO_LOCAL_OK`, `SEM_DEMOS_INVENTADAS` e `GITHUB_IGUAL 7`.

Testes automatizados do gerador (também rodam no CI a cada push):

```bash
python3 -m unittest discover -s tests
```

Saída esperada: `OK` no fim.

---

## Como é organizado

| Arquivo | O que tem |
|---|---|
| `gerar.py` | Gera `site/` (português na raiz, os outros idiomas em `/<código>/`). Todo texto passa por `html.escape`. |
| `dados.py`, `secoes.py`, `projetos_extra.py` | Conteúdo: perfil, projetos, experiências, formação e certificados. |
| `idiomas.py` | Traduções. |
| `espelhar.sh` | Copia do GitHub as páginas que vivem nos repositórios dos projetos (Congo Grey Parrot, AccessAbilityWidget, Aeroclube, FIN, currículo e as pastas `demo/`), só com arquivos de site. |
| `verificar.mjs`, `verificar-demos.mjs` | Verificações antes de publicar. |
| `assets/` | Estilo, menu, imagens e a fonte OpenDyslexic. |

## Regras das demonstrações

- Projeto que já tem front-end no repositório: a demonstração é esse front-end.
- Projeto sem front-end: a demonstração fica na pasta `demo/` do repositório do projeto, e o site só copia. `node verificar-demos.mjs site --github` confere byte a byte que o site e o GitHub são iguais.

## O que não está aqui

A configuração e os instaladores do servidor, os builds de projetos de equipe e o site gerado ficam fora do repositório (`.gitignore`). Sem a pasta `planner-dist/`, o Planner Comercial não é copiado; o resto do site é gerado normalmente.
