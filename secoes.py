# Formação, certificações, voluntariado e idiomas (vindos do perfil do GitHub e do currículo).
# Nomes de cursos, certificados e instituições ficam como foram emitidos (em português).
# Os rótulos e as descrições são traduzidos. Revisão nativa recomendada antes de divulgar.

FORMACAO = [
    # (instituição, curso, período)
    ("Faculdade Senac de Pernambuco", "Tecnologia em Análise e Desenvolvimento de Sistemas", "08/2025 – 12/2027"),
    ("Fuctura Tecnologia", "Academia Java Full-Stack", "05/2026 – 01/2027"),
    ("Faculdade Senac de Pernambuco", "Certificação em Programador de Sistemas", "2025 – 2026"),
    ("Senac EAD", "Curso de Representante Comercial", "concluído 02/2024"),
]

CERTIFICADOS = [
    # (título, instituição, data)
    ("Hacka Business Avanade NextGen 2026 — 1º lugar", "Avanade Next Gen", "2026"),
    ("Bootcamp CI&T – Java AI Copilot (53 h)", "DIO (via CI&T)", "08/2026 – 09/2026"),
    ("Curso sobre AI-102", "DIO", "05/2026"),
    ("ChatGPT for Devs", "DIO", "05/2026"),
    ("Bradesco GenAI & Dados", "DIO", "05/2026"),
    ("Formação Back-End Avanade Protagonize Tech (100h)", "Impacta", "04/2026"),
    ("SQL - Criando e Manipulando Banco de Dados (30h)", "Impacta", "04/2026"),
    ("Programando com C# (20h)", "Impacta", "04/2026"),
    ("Desenvolvimento com Web ASP.NET (20h)", "Impacta", "04/2026"),
    ("N8N - Fundamentos (5h)", "Impacta", "04/2026"),
    ("Curso preparatório de Scrum Master", "DIO", "02/2026"),
    ("GitHub Certification", "DIO", "02/2026"),
    ("Fundamentos de Inteligência Artificial", "DIO", "02/2026"),
    ("Lógica de Programação", "DIO", "02/2026"),
    ("Versionamento de Código com Git e GitHub", "DIO", "09/2025"),
    ("Introdução às IDEs e Configuração de Ambiente .NET", "DIO", "09/2025"),
    ("Introdução ao .NET", "DIO", "08/2025"),
    ("Introdução ao Back-end com .NET e IA", "DIO", "08/2025"),
    ("Lógica de Programação com JavaScript", "Alura", "10/2025"),
    ("Python Básico", "Fundação Bradesco", "10/2025"),
    ("Implementando Banco de Dados", "Fundação Bradesco", "10/2025"),
    ("IA para Estudantes", "Fundação Bradesco", "10/2025"),
    ("Letramento Digital", "Fundação Bradesco", "10/2025"),
    ("Pensamento Computacional", "Fundação Bradesco", "10/2025"),
]

VOLUNTARIADO = {
    "título": "Educação ambiental — Zoológico Dois Irmãos",
    "local": "Biotopia · Proteção animal · Recife-PE · 08–09/2019",
    "texto": "Projeto “Bicho do Mês”: conscientização sobre a importância dos animais no ecossistema.",
}

# Rótulos e itens por idioma: título das seções, cursos da formação, idiomas e o voluntariado.
SECOES = {
    "pt": {
        "formacao": "Formação", "certificados": "Certificações e cursos", "voluntariado": "Voluntariado", "idiomas": "Idiomas",
        "cursos": [c for _, c, _ in FORMACAO], "idiomas_lista": [("Português", "nativo"), ("Inglês", "fluente"), ("Espanhol", "básico")],
        "vol": VOLUNTARIADO,
    },
    "en": {
        "formacao": "Education", "certificados": "Certifications and courses", "voluntariado": "Volunteering", "idiomas": "Languages",
        "cursos": ["Associate Degree in Systems Analysis and Development", "Java Full-Stack Academy", "Systems Programmer Certification", "Sales Representative Course"],
        "idiomas_lista": [("Portuguese", "native"), ("English", "fluent"), ("Spanish", "basic")],
        "vol": {"título": "Environmental education — Dois Irmãos Zoo", "local": "Biotopia · Animal protection · Recife-PE · Aug–Sep 2019",
                "texto": "“Animal of the Month” project: raising awareness of the animals' role in the ecosystem."},
    },
    "es": {
        "formacao": "Formación", "certificados": "Certificaciones y cursos", "voluntariado": "Voluntariado", "idiomas": "Idiomas",
        "cursos": ["Tecnología en Análisis y Desarrollo de Sistemas", "Academia Java Full-Stack", "Certificación en Programador de Sistemas", "Curso de Representante Comercial"],
        "idiomas_lista": [("Portugués", "nativo"), ("Inglés", "fluido"), ("Español", "básico")],
        "vol": {"título": "Educación ambiental — Zoológico Dois Irmãos", "local": "Biotopia · Protección animal · Recife-PE · 08–09/2019",
                "texto": "Proyecto «Bicho del mes»: concienciación sobre la importancia de los animales en el ecosistema."},
    },
    "zh": {
        "formacao": "教育经历", "certificados": "证书与课程", "voluntariado": "志愿服务", "idiomas": "语言",
        "cursos": ["系统分析与开发技术学位", "Java 全栈学院", "系统程序员认证", "销售代表课程"],
        "idiomas_lista": [("葡萄牙语", "母语"), ("英语", "流利"), ("西班牙语", "基础")],
        "vol": {"título": "环境教育——Dois Irmãos 动物园", "local": "Biotopia · 动物保护 · 累西腓 · 2019 年 8–9 月",
                "texto": "“本月动物”项目：提高人们对动物在生态系统中作用的认识。"},
    },
    "hi": {
        "formacao": "शिक्षा", "certificados": "प्रमाणपत्र और कोर्स", "voluntariado": "स्वयंसेवा", "idiomas": "भाषाएँ",
        "cursos": ["सिस्टम विश्लेषण और विकास में तकनीकी डिग्री", "Java फुल-स्टैक अकादमी", "सिस्टम प्रोग्रामर प्रमाणपत्र", "सेल्स रिप्रेजेंटेटिव कोर्स"],
        "idiomas_lista": [("पुर्तगाली", "मातृभाषा"), ("अंग्रेज़ी", "धाराप्रवाह"), ("स्पेनिश", "मूल")],
        "vol": {"título": "पर्यावरण शिक्षा — Dois Irmãos चिड़ियाघर", "local": "Biotopia · पशु संरक्षण · रेसिफ़े · अगस्त–सितंबर 2019",
                "texto": "“महीने का जानवर” परियोजना: पशुओं की पारिस्थितिक भूमिका के बारे में जागरूकता।"},
    },
    "ar": {
        "formacao": "التعليم", "certificados": "الشهادات والدورات", "voluntariado": "العمل التطوعي", "idiomas": "اللغات",
        "cursos": ["بكالوريوس تقنية في تحليل وتطوير الأنظمة", "أكاديمية Java Full-Stack", "شهادة مبرمج أنظمة", "دورة ممثل مبيعات"],
        "idiomas_lista": [("البرتغالية", "اللغة الأم"), ("الإنجليزية", "طلاقة"), ("الإسبانية", "أساسي")],
        "vol": {"título": "التوعية البيئية — حديقة Dois Irmãos للحيوانات", "local": "Biotopia · حماية الحيوان · ريسيفي · أغسطس–سبتمبر 2019",
                "texto": "مشروع «حيوان الشهر»: التوعية بدور الحيوانات في النظام البيئي."},
    },
    "fr": {
        "formacao": "Formation", "certificados": "Certifications et cours", "voluntariado": "Bénévolat", "idiomas": "Langues",
        "cursos": ["Technologie en analyse et développement de systèmes", "Académie Java Full-Stack", "Certification de programmeur de systèmes", "Cours de représentant commercial"],
        "idiomas_lista": [("Portugais", "natif"), ("Anglais", "courant"), ("Espagnol", "notions")],
        "vol": {"título": "Éducation environnementale — Zoo Dois Irmãos", "local": "Biotopia · Protection animale · Recife-PE · août–sept. 2019",
                "texto": "Projet « Animal du mois » : sensibilisation au rôle des animaux dans l'écosystème."},
    },
    "bn": {
        "formacao": "শিক্ষা", "certificados": "সার্টিফিকেট ও কোর্স", "voluntariado": "স্বেচ্ছাসেবা", "idiomas": "ভাষা",
        "cursos": ["সিস্টেম অ্যানালাইসিস ও ডেভেলপমেন্ট প্রযুক্তি ডিগ্রি", "Java ফুল-স্ট্যাক একাডেমি", "সিস্টেম প্রোগ্রামার সার্টিফিকেশন", "সেলস রিপ্রেজেন্টেটিভ কোর্স"],
        "idiomas_lista": [("পর্তুগিজ", "মাতৃভাষা"), ("ইংরেজি", "সাবলীল"), ("স্প্যানিশ", "মৌলিক")],
        "vol": {"título": "পরিবেশ শিক্ষা — Dois Irmãos চিড়িয়াখানা", "local": "Biotopia · প্রাণী সুরক্ষা · রেসিফে · আগস্ট–সেপ্টেম্বর ২০১৯",
                "texto": "“মাসের প্রাণী” প্রকল্প: বাস্তুতন্ত্রে প্রাণীদের গুরুত্ব সম্পর্কে সচেতনতা।"},
    },
    "id": {
        "formacao": "Pendidikan", "certificados": "Sertifikat dan kursus", "voluntariado": "Relawan", "idiomas": "Bahasa",
        "cursos": ["Teknologi Analisis dan Pengembangan Sistem", "Akademi Java Full-Stack", "Sertifikasi Programmer Sistem", "Kursus Perwakilan Penjualan"],
        "idiomas_lista": [("Portugis", "bahasa ibu"), ("Inggris", "lancar"), ("Spanyol", "dasar")],
        "vol": {"título": "Pendidikan lingkungan — Kebun Binatang Dois Irmãos", "local": "Biotopia · Perlindungan satwa · Recife-PE · Agustus–September 2019",
                "texto": "Proyek “Hewan Bulan Ini”: kesadaran akan peran satwa dalam ekosistem."},
    },
    "ur": {
        "formacao": "تعلیم", "certificados": "اسناد اور کورسز", "voluntariado": "رضاکارانہ خدمات", "idiomas": "زبانیں",
        "cursos": ["سسٹم تجزیہ و ترقی میں ٹیکنالوجی کی ڈگری", "Java فل اسٹیک اکیڈمی", "سسٹم پروگرامر سرٹیفکیشن", "سیلز ریپریزنٹیٹو کورس"],
        "idiomas_lista": [("پرتگالی", "مادری زبان"), ("انگریزی", "روانی"), ("ہسپانوی", "بنیادی")],
        "vol": {"título": "ماحولیاتی تعلیم — Dois Irmãos چڑیا گھر", "local": "Biotopia · جانوروں کا تحفظ · ریسیفے · اگست–ستمبر 2019",
                "texto": "“مہینے کا جانور” منصوبہ: ماحولیاتی نظام میں جانوروں کے کردار سے متعلق آگاہی۔"},
    },
}
