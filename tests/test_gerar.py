"""Testes do gerador do portfólio (python3 -m unittest discover -s tests). Geram o site numa pasta temporária."""
import os
import re
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import gerar  # noqa: E402
from dados import PROJETOS, EXPERIENCIA  # noqa: E402
from idiomas import IDIOMAS, PROJETOS_TRAD, EXPERIENCIA_TRAD  # noqa: E402


class LinkTest(unittest.TestCase):
    def test_escapa_url_e_rotulo(self):
        html = gerar.link('https://x.com/?a="><script>', '<b>oi</b>')
        self.assertNotIn('<script>', html)
        self.assertNotIn('<b>', html)
        self.assertIn('&lt;b&gt;oi&lt;/b&gt;', html)

    def test_externo_abre_em_nova_aba_sem_opener(self):
        self.assertIn('rel="noopener noreferrer"', gerar.link('https://github.com/thaynabds', 'GitHub'))
        self.assertNotIn('target=', gerar.link('/en/', 'English'))

    def test_recusa_esquemas_perigosos(self):
        for url in ('javascript:alert(1)', ' JavaScript:alert(1)', 'data:text/html,oi', 'vbscript:x'):
            with self.subTest(url=url), self.assertRaises(ValueError):
                gerar.link(url, 'x')

    def test_aceita_esquemas_do_site(self):
        for url in ('https://a.b', 'http://a.b', 'mailto:a@b.c', 'tel:+5500000000000', '/cv/', '#topo', 'pagina.html'):
            with self.subTest(url=url):
                self.assertIn('<a href=', gerar.link(url, 'x'))


class TraducoesTest(unittest.TestCase):
    def test_dez_idiomas_no_seletor(self):
        self.assertEqual(len(gerar.ORDEM), 10)
        self.assertEqual(set(gerar.ORDEM) - {'pt', 'en'}, set(IDIOMAS))

    def test_cada_idioma_traduz_todos_os_projetos_e_experiencias(self):
        for code in IDIOMAS:
            with self.subTest(code=code):
                self.assertEqual(len(PROJETOS_TRAD[code]), len(PROJETOS))
                self.assertEqual(len(EXPERIENCIA_TRAD[code]), len(EXPERIENCIA))
                for i, (_nome, _desc, rotulos) in enumerate(PROJETOS_TRAD[code]):
                    self.assertEqual(len(rotulos), len(PROJETOS[i][6]), f'{code} projeto {i}: rótulos dos links')


class SiteTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.saida = Path(cls.tmp.name) / 'site'
        with mock.patch.object(gerar, 'SAIDA', cls.saida), redirect_stdout(StringIO()) as out:
            gerar.main()
        cls.log = out.getvalue()

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def pagina(self, code):
        return (self.saida / gerar.pasta(code) / 'index.html').read_text(encoding='utf-8')

    def test_gera_uma_pagina_por_idioma_e_avisa_site_ok(self):
        self.assertIn('SITE_OK', self.log)
        for code in gerar.ORDEM:
            self.assertTrue((self.saida / gerar.pasta(code) / 'index.html').is_file(), code)

    def test_lang_e_direcao_corretos(self):
        for code in gerar.ORDEM:
            with self.subTest(code=code):
                html = self.pagina(code)
                self.assertIn(f'lang="{gerar.LANG_TAG[code]}"', html)
                self.assertEqual(' dir="rtl"' in html, code in gerar.RTL)

    def test_sem_script_inline_nem_link_javascript(self):
        for code in gerar.ORDEM:
            with self.subTest(code=code):
                html = self.pagina(code)
                self.assertIsNone(re.search(r'<script(?![^>]*\bsrc=)[^>]*>', html), 'script inline quebra o CSP estrito')
                self.assertNotRegex(html, r'href="\s*javascript:')

    def test_sitemap_robots_e_404(self):
        sitemap = (self.saida / 'sitemap.xml').read_text(encoding='utf-8')
        self.assertEqual(sitemap.count('<loc>'), len(gerar.ORDEM))
        self.assertIn('Sitemap: https://thaynabdstec.com/sitemap.xml', (self.saida / 'robots.txt').read_text(encoding='utf-8'))
        self.assertIn('404', (self.saida / '404.html').read_text(encoding='utf-8'))

    def test_sem_cpf_no_site(self):
        for code in gerar.ORDEM:
            with self.subTest(code=code):
                self.assertNotRegex(self.pagina(code), r'\b\d{3}\.\d{3}\.\d{3}-\d{2}\b')


if __name__ == '__main__':
    unittest.main()
