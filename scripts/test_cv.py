"""Regression checks: python -m unittest discover -s scripts -p test_cv.py."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from pypdf import PdfReader
from cv import TEXTS, generate

COMMON = ['José Javier Páez Toledo', 'Winter Arc', 'Chromium', 'Vercel Workflows', 'PostgreSQL', 'Supabase',
          'Tanke', 'Iluzona Innova SL', 'Iluzona Control', 'Nett Digital School', 'B2',
          'Reboot Academy', 'Daytona', 'MCP', 'Stripe']
EXPECTED = {
    'es': ['IDIOMAS', 'Inglés', 'Director General IA', 'acreditado'],
    'en': ['LANGUAGES', 'English', 'AI General Manager', 'certified'],
}
# Errores ya corregidos que no deben volver.
STALE = ['Prácticas', 'DM Command', 'D&D;', 'Canary Options', 'En curso', '�',
         'Hub iabot', 'participo', 'Participo', 'equipo de dos',
         'iabot Studio', 'vibe coding']
# Restos de la otra lengua.
STALE_BY_LANG = {'es': ['EXPERIENCE', 'Building', 'LANGUAGES'],
                 'en': ['EXPERIENCIA', 'Desarrollo de', 'IDIOMAS', 'Inglés']}
URLS = {
    'https://portfolio.javistudio.dev/', 'https://github.com/JaviPaez7',
    'https://linkedin.com/in/javipaez', 'mailto:javipaeztoledo@gmail.com',
    'https://tanke.javistudio.dev/', 'https://equipo-agentes-delta.vercel.app/',
    'https://gym.javistudio.dev/',
}


class CurriculumTests(unittest.TestCase):
    def test_both_languages_share_structure(self):
        es, en = TEXTS['es'], TEXTS['en']
        self.assertEqual(es.keys(), en.keys())
        for key in ('jobs', 'projects', 'education', 'skills'):
            self.assertEqual(len(es[key]), len(en[key]), key)
        for job_es, job_en in zip(es['jobs'], en['jobs']):
            self.assertEqual(len(job_es.get('bullets', [])), len(job_en.get('bullets', [])))

    def test_single_page_content_links_and_deterministic_output(self):
        for lang in ('es', 'en'):
            with self.subTest(lang=lang), TemporaryDirectory() as folder:
                first, second = Path(folder) / 'first.pdf', Path(folder) / 'second.pdf'
                generate(first, lang)
                generate(second, lang)
                self.assertEqual(first.read_bytes(), second.read_bytes())
                pdf = PdfReader(first)
                self.assertEqual(len(pdf.pages), 1)
                page = pdf.pages[0]
                text = page.extract_text()
                for expected in COMMON + EXPECTED[lang]:
                    self.assertIn(expected, text)
                for stale in STALE + STALE_BY_LANG[lang]:
                    self.assertNotIn(stale, text)
                urls = {annotation.get_object()['/A']['/URI'] for annotation in page['/Annots']}
                self.assertEqual(urls, URLS)


if __name__ == '__main__':
    unittest.main()
