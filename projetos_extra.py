# Projetos com página própria. "demo" só aponta para deploy real do sistema, com o front-end do repositório (nunca tela feita à parte).
# Projetos sem deploy público. Cada um ganha uma página própria em thaynabdstec.com (/projetos/<slug>/),
# com descrição e link do código. Os idiomas sem texto próprio usam o inglês.
# Os textos vêm dos READMEs dos próprios repositórios.

PROJETOS_EXTRA = [
    {
        "slug": "contabanco", "emoji": "🏦",
        "nome": {"pt": "ContaBanco — simulação de conta bancária", "en": "ContaBanco — bank account simulation"},
        "desc": {
            "pt": "Simulação de abertura de conta bancária pelo terminal, com depósito, saque e consulta de saldo. Feito em Java, no módulo de sintaxe básica da trilha Java da DIO.",
            "en": "Terminal simulation of opening a bank account, with deposits, withdrawals and balance checks. Built in Java as part of the DIO Java track.",
        },
        "tec": "Java · BigDecimal · JUnit · GitHub Actions",
        "demo": {"pt": "Abrir a demonstração ao vivo", "en": "Open the live demo", "url": "/contabanco-demo/"},
        "aviso": {"pt": "Demonstração web feita para o portfólio (o projeto original roda no terminal). O código e a aparência dela estão na pasta demo/ do repositório no GitHub.", "en": "Web demo built for the portfolio (the original project runs in the terminal). Its code and look are in the demo/ folder of the GitHub repository."},
        "codigo": "https://github.com/thaynabds/ContaBanco---Simula-o-de-Conta-Banc-ria-via-Terminal",
    },
    {
        "slug": "voice-chatgpt", "emoji": "🎙️",
        "nome": {"pt": "Voice ChatGPT — conversa por voz com IA", "en": "Voice ChatGPT — voice conversation with AI"},
        "desc": {
            "pt": "Conversa completa por voz em português: reconhecimento de fala com Whisper, respostas do GPT-3.5 Turbo e síntese de voz com gTTS. Projeto do Desafio da DIO.",
            "en": "Full voice conversation in Portuguese: speech recognition with Whisper, GPT-3.5 Turbo answers and speech synthesis with gTTS. A DIO challenge project.",
        },
        "tec": "Python · Whisper · OpenAI API · gTTS",
        "demo": {"pt": "Abrir a demonstração ao vivo", "en": "Open the live demo", "url": "/voice-chatgpt-demo/"},
        "aviso": {"pt": "Demonstração web feita para o portfólio (o projeto original é um script Python com Whisper e OpenAI; a demonstração usa a voz do navegador). O código e a aparência dela estão na pasta demo/ do repositório no GitHub.", "en": "Web demo built for the portfolio (the original project is a Python script with Whisper and OpenAI; the demo uses the browser voice). Its code and look are in the demo/ folder of the GitHub repository."},
        "codigo": "https://github.com/thaynabds/Conversando-por-Voz-Com-o-ChatGPT-Utilizando-Whisper-OpenAI-e-Python",
    },
    {
        "slug": "medsmart", "emoji": "🏥",
        "nome": {"pt": "MedSmart — protótipo de app de medicação", "en": "MedSmart — medication app prototype"},
        "desc": {
            "pt": "App móvel para organizar remédios, receber alertas em tempo real e acompanhar a adesão ao tratamento. Protótipo do Senac Recife (ago–dez/2025).",
            "en": "Mobile app to organize medications, receive real-time alerts and track treatment adherence. Prototype from Senac Recife (Aug–Dec 2025).",
        },
        "tec": "Protótipo mobile · Senac Recife",
        "demo": {"pt": "Abrir o protótipo interativo", "en": "Open the interactive prototype", "url": "https://www.figma.com/make/MsNZkHpprtDGEdfiXkXYav/App-MedSmart-2025-Prot%C3%B3tipo-?fullscreen=1"},
        "codigo": "https://github.com/thaynabds/AppMedSmart",
    },
    {
        "slug": "mangue-city", "emoji": "🌿",
        "nome": {"pt": "MangueCity — solução web Mangue Limpo", "en": "MangueCity — Mangue Limpo web solution"},
        "desc": {
            "pt": "Solução web gamificada para ensinar sobre o mangue nas escolas, com painéis de aluno, professor e moderação. Squad 35, Kick Off Porto Digital 2025.2.",
            "en": "Gamified web solution to teach about mangroves in schools, with student, teacher and moderation panels. Squad 35, Porto Digital Kick Off 2025.2.",
        },
        "tec": "Web · Porto Digital",
        "demo": {"pt": "Abrir o protótipo interativo", "en": "Open the interactive prototype", "url": "https://www.figma.com/make/T1T2dKOrnz9WOFKcreg6B9"},
        "codigo": "https://github.com/thaynabds/AppMangueLimpo",
    },
    {
        "slug": "calculadora-partidas", "emoji": "🎮",
        "nome": {"pt": "Calculadora de Partidas Rankeadas", "en": "Ranked Match Calculator"},
        "desc": {
            "pt": "Programa em Python que calcula o saldo de vitórias e derrotas de um jogador e classifica o nível dele.",
            "en": "Python program that computes a player's win/loss balance and classifies their level.",
        },
        "tec": "Python",
        "demo": {"pt": "Abrir a demonstração ao vivo", "en": "Open the live demo", "url": "/calculadora-demo/"},
        "aviso": {"pt": "Demonstração web feita para o portfólio (o projeto original roda no terminal). O código e a aparência dela estão na pasta demo/ do repositório no GitHub.", "en": "Web demo built for the portfolio (the original project runs in the terminal). Its code and look are in the demo/ folder of the GitHub repository."},
        "codigo": "https://github.com/thaynabds/CalculadoraDePartidasRankeadas",
    },
    {
        "slug": "medcall", "emoji": "🏫", "card": False,
        "nome": {"pt": "MedCall — acolhimento antes da consulta", "en": "MedCall — patient intake before the appointment"},
        "desc": {
            "pt": "App mobile e PWA para clínicas parceiras: pré-triagem informativa em quatro etapas, agendamento em três e confirmação no servidor, para evitar o agendamento duplicado do mesmo horário. Interface com linguagem simples, alto contraste e poucos cliques. Projeto Integrador do Senac Pernambuco (ago–dez/2026).",
            "en": "Mobile app and PWA for partner clinics: a four-step informative pre-screening, a three-step booking, and server-side confirmation to prevent duplicate bookings of the same slot. Plain language, high contrast and few clicks. Senac Pernambuco capstone project (Aug–Dec 2026).",
        },
        "tec": "Kotlin JVM 21 · Ktor · JWT · React Native · TypeScript · PWA · WCAG 2.2",
        "demo": {"pt": "Abrir o app no ar", "en": "Open the live app", "url": "/medcall-demo/"},
        "codigo": "https://github.com/GrupoTP/App-Recife-Saudavel-Senac-PE-2026.2",
        "aviso": {"pt": "Projeto feito em equipe (GrupoTP, Senac PE). Esta página é o meu resumo; o código está no GitHub.", "en": "Team project (GrupoTP, Senac PE). This page is my summary; the code is on GitHub."},
    },
    {
        "slug": "observatorio", "emoji": "🏫", "card": False,
        "demo": {"pt": "Abrir o sistema ao vivo", "en": "Open the live system",
                 "url": "/observatoriodeprojetos/"},
        "prototipo": {"pt": "Protótipo interativo no Figma", "en": "Interactive prototype on Figma",
                 "url": "https://www.figma.com/make/XETVIneDIARTVrgXoidrN4/OBSERVAT%C3%93RIO-DE-PROJETOS-INTEGRADORES--SENAC-?fullscreen=1&t=vf5Kz8t2XzB1XtNc-1&code-node-id=0-10"},
        "nome": {"pt": "Observatório de Projetos Integradores", "en": "Integrative Projects Observatory"},
        "desc": {
            "pt": "Plataforma para gestão de projetos acadêmicos: submissão, prazos, feedbacks por rubricas e portfólio com selos de conquista. Projeto do Senac Pernambuco (jan–jun/2026), com design, requisitos e protótipo meus.",
            "en": "Platform to manage academic projects: submissions, deadlines, rubric-based feedback and a portfolio with achievement badges. Senac Pernambuco project (Jan–Jun 2026), with the design, requirements and prototype by me.",
        },
        "tec": "Figma · UX/UI · PHP · HTML + Bootstrap · MySQL",
        "codigo": "https://github.com/GrupoTP/Sistema-de-Envio-e-Armazenamento-dos-Projetos-ADS",
        "aviso": {"pt": "Demonstração com dados fictícios. Entre com aluno@aluno e senha senac123 (professor@professor e admin@admin também funcionam).", "en": "Demo with fictional data. Sign in with aluno@aluno and password senac123 (professor@professor and admin@admin also work)."},
    },
    {
        "slug": "thaynabdsvet", "emoji": "🐾",
        "nome": {"pt": "ThaynaBDSVet — cadastro de clínica pet", "en": "ThaynaBDSVet — pet clinic registration"},
        "desc": {
            "pt": "Sistema de cadastro para pet shop em Java, com arquitetura em camadas (Controller, Service, Repository e Model). Um animal só entra na ficha de um tutor já cadastrado. Testes automatizados no GitHub Actions.",
            "en": "Pet shop registration system in Java, with layered architecture (Controller, Service, Repository and Model). An animal can only be added to an existing owner's record. Automated tests on GitHub Actions.",
        },
        "tec": "Java 17 · Maven · JUnit 5 · GitHub Actions",
        "demo": {"pt": "Abrir a demonstração ao vivo", "en": "Open the live demo", "url": "/vetclinic-demo/"},
        "aviso": {"pt": "Demonstração web feita para o portfólio (o projeto original é um sistema de console). O código e a aparência dela estão na pasta demo/ do repositório no GitHub.", "en": "Web demo built for the portfolio (the original project is a console system). Its code and look are in the demo/ folder of the GitHub repository."},
        "codigo": "https://github.com/thaynabds/VeterinaryClinicThaynaBDSVet",
        "api": "/vetclinic/",
    },
    {
        "slug": "design-patterns-api", "emoji": "🧩",
        "nome": {"pt": "API de clientes com padrões de projeto", "en": "Customer API with design patterns"},
        "desc": {
            "pt": "API de cadastro de clientes em Java e Spring Boot, com padrões GoF, gateway e consulta de CEP. Roda com Docker Compose (API, gateway, serviços e PostgreSQL).",
            "en": "Customer registration API in Java and Spring Boot, with GoF patterns, an API gateway and postal-code lookup. Runs with Docker Compose (API, gateway, services and PostgreSQL).",
        },
        "tec": "Java · Spring Boot · GoF · Docker Compose · PostgreSQL",
        "demo": {"pt": "Abrir a demonstração ao vivo", "en": "Open the live demo", "url": "/clientes-demo/"},
        "aviso": {"pt": "Demonstração web feita para o portfólio (o projeto original é só API; a demonstração usa a API real que roda no meu servidor). O código e a aparência dela estão na pasta demo/ do repositório no GitHub.", "en": "Web demo built for the portfolio (the original project is an API only; the demo uses the real API running on my server). Its code and look are in the demo/ folder of the GitHub repository."},
        "codigo": "https://github.com/thaynabds/design-patterns-java-spring-github",
    },
    {
        "slug": "api-orcamento", "emoji": "☕", "card": False,
        "nome": {"pt": "API de Orçamento — CI&T DIO", "en": "Budget API — CI&T DIO"},
        "desc": {
            "pt": "API REST de transações financeiras em camadas, com testes JUnit 5 e Mockito, CI no GitHub Actions e Docker Compose.",
            "en": "Layered REST API for financial transactions, with JUnit 5 and Mockito tests, CI on GitHub Actions and Docker Compose.",
        },
        "tec": "Java 21 · Spring Boot · Spring AI · MySQL · Docker",
        "demo": {"pt": "Abrir a demonstração ao vivo", "en": "Open the live demo", "url": "/orcamento-demo/"},
        "aviso": {"pt": "Demonstração web feita para o portfólio (o projeto original é só API). O código e a aparência dela estão na pasta demo/ do repositório no GitHub.", "en": "Web demo built for the portfolio (the original project is an API only). Its code and look are in the demo/ folder of the GitHub repository."},
        "api": "https://api-inteligente-com-reconhecimento-de.onrender.com",
        "codigo": "https://github.com/thaynabds/API-Inteligente-com-Reconhecimento-de-Fala-e-Spring-Boot",
    },
    {
        "slug": "sistema-academico", "emoji": "☕", "card": False,
        "nome": {"pt": "Sistema Gerenciador Acadêmico", "en": "Academic Management System"},
        "desc": {
            "pt": "Console Java em camadas com JDBC e PostgreSQL, credenciais fora do código.",
            "en": "Layered Java console app with JDBC and PostgreSQL, credentials kept out of the code.",
        },
        "tec": "Java 21 · JDBC · PostgreSQL · Maven",
        "demo": {"pt": "Abrir a demonstração ao vivo", "en": "Open the live demo", "url": "/sistema-academico-demo/"},
        "aviso": {"pt": "Demonstração web feita para o portfólio (o projeto original é um console Java com PostgreSQL). O código e a aparência dela estão na pasta demo/ do repositório no GitHub.", "en": "Web demo built for the portfolio (the original project is a Java console app with PostgreSQL). Its code and look are in the demo/ folder of the GitHub repository."},
        "codigo": "https://github.com/thaynabds/sistemaGerenciadorAcademico",
    },
    {
        "slug": "gerenciador-tarefas", "emoji": "✅", "card": False,
        "nome": {"pt": "Gerenciador de Tarefas — Avanade Protagonize", "en": "Task Manager — Avanade Protagonize"},
        "desc": {
            "pt": "Aplicação full-stack com API REST em ASP.NET Core 8 e front-end Angular 17.",
            "en": "Full-stack app with an ASP.NET Core 8 REST API and an Angular 17 front end.",
        },
        "tec": ".NET 8 · ASP.NET Core · Angular 17 · SQL Server",
        "demo": {"pt": "Abrir demonstração ao vivo", "en": "Open the live demo", "url": "/gerenciador-tarefas-demo/"},
        "codigo": "https://github.com/thaynabds/DESAFIO-TECNICO-PROTAGONIZE-TECH",
    },
    {
        "slug": "biblioteca-sabado", "emoji": "📚",
        "nome": {"pt": "Biblioteca Sábado — API REST e painel com login", "en": "Biblioteca Sábado — REST API and web panel with login"},
        "desc": {
            "pt": "Sistema de biblioteca com API REST e painel web: categorias e livros, login com perfis de administrador e visitante e 38 testes automatizados. Projeto do módulo J3 Spring da Fuctura Tecnologia.",
            "en": "Library system with a REST API and a web panel: categories and books, login with administrator and visitor profiles and 38 automated tests. Project from the J3 Spring module at Fuctura Tecnologia.",
        },
        "tec": "Java 21 · Spring Boot 4 · Spring Security · Thymeleaf · JPA · H2",
        "demo": {"pt": "Abrir a demonstração ao vivo", "en": "Open the live demo", "url": "/biblioteca/"},
        "codigo": "https://github.com/thaynabds/Fuctura-J3-Spring-2026.2",
    },
]
