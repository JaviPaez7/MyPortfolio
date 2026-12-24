"""Generate the portfolio CV in Spanish and English. Run from any directory:

    python scripts/cv.py              # both languages into public/
    python scripts/cv.py --lang en    # one language
    python scripts/cv.py --lang es --output /tmp/cv.pdf

Uses the standard PDF Helvetica family, so Windows fonts are not required.
Both versions share the layout and keep their texts side by side in TEXTS, so a
change in one language is easy to carry over to the other.
public/javi-paez.jpg is the existing portrait.
"""
from pathlib import Path
from xml.sax.saxutils import escape
import argparse

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

ROOT = Path(__file__).resolve().parents[1]
NAVY = colors.HexColor('#0B2A44')
YELLOW = colors.HexColor('#F4BC30')
INK = colors.HexColor('#172C40')
MUTED = colors.HexColor('#526A80')
LIGHT = colors.HexColor('#D7E5EE')
DATE = colors.HexColor('#00619A')
WHITE = colors.white

EMAIL = 'javipaeztoledo@gmail.com'
LINKS = [
    ('portfolio.javistudio.dev', 'https://portfolio.javistudio.dev/'),
    ('github.com/JaviPaez7', 'https://github.com/JaviPaez7'),
    ('linkedin.com/in/javipaez', 'https://linkedin.com/in/javipaez'),
]
OUTPUTS = {'es': 'CV_Javi_Paez.pdf', 'en': 'CV_Javi_Paez_EN.pdf'}
BOTTOM = 38  # Lowest y (pt) any text may reach; below it the CV would need a second page.

TEXTS = {
    'es': {
        'title': 'CV José Javier Páez Toledo - Desarrollador Full Stack',
        'subject': 'Currículum profesional 2026',
        'headline': 'Desarrollador Full Stack · Web e Inteligencia Artificial',
        'contact': 'Las Palmas, Canarias · 620 871 380 · ',
        'profile_h': 'PERFIL',
        'profile': 'Desarrollador Full Stack especializado en productos web con IA. Desarrollo iabot en Iluzona Innova SL y he puesto en producción un ERP/CRM a medida, de la interfaz al despliegue.',
        'experience_h': 'EXPERIENCIA',
        'jobs': [
            {
                'date': 'ABRIL 2026 - ACTUALIDAD',
                'role': 'Desarrollador Full Stack',
                'org': 'Iluzona Innova SL · iabot',
                'bullets': [
                    'Desarrollo de iabot: un Director General IA coordina empleados IA que trabajan con herramientas, permisos y aprobación humana.',
                    'Cola con prioridades y varios procesos para aguantar picos: en prueba de carga, la espera mediana del chat bajó de 20 s a 2 s.',
                    'Ordenadores para los agentes (Daytona y Windows remoto), servidores MCP por empresa, GPU y facturación por consumo con Stripe.',
                    'Node.js/Express y Next.js/React/TypeScript sobre PostgreSQL (Supabase), con publicaciones diarias y más de 1.500 ficheros de tests.',
                    'Desarrollo y despliegue de Iluzona Control, ERP/CRM integrado con Holded para presupuestos, catálogo y auditoría.',
                ],
            },
            {
                'date': 'ENERO 2023 - ACTUALIDAD',
                'role': 'Desarrollador web freelance',
                'org': 'Proyectos independientes',
                'summary': 'Aplicaciones con React, Astro, PostgreSQL y APIs, en producción.',
            },
            {
                'date': '2020 - 2024',
                'role': 'Manipulador de vidrio plano',
                'org': 'Cristalgana Lanzarote SL',
                'summary': 'Precisión técnica, plazos e incidencias en un entorno industrial.',
            },
        ],
        'projects_h': 'PROYECTOS DESTACADOS',
        'projects': [
            ('https://tanke.javistudio.dev/', 'Tanke · Comparador de gasolineras',
             'Precios de toda España y búsqueda con IA. Si cae la fuente oficial, usa la última copia y avisa. React, Express, Prisma y PostgreSQL.'),
            ('https://equipo-agentes-delta.vercel.app/', 'Trío · Tres agentes de IA que programan y prueban',
             'Orquestador, Develop y Testing con Claude planifican, editan y prueban la web en Chromium. Next.js, Vercel Workflows y Postgres.'),
            ('https://gym.javistudio.dev/', 'Winter Arc · Entrenamiento con IA y servidor MCP',
             'Claude entrevista y propone rutina y dieta; el servidor calcula las calorías y revisa las alergias. MCP con OAuth, Next.js, Prisma y PostgreSQL.'),
        ],
        'education_h': 'FORMACIÓN',
        'education': [
            ('DIC. 2025 - OCT. 2026', 'Máster DWA · Desarrollo Web Avanzado Full Stack', 'Nett Digital School · Finalizado · TFM: Tanke'),
            ('FEBRERO - JUNIO 2024', 'Bootcamp Full Stack Web Development', 'Reboot Academy · Con honores'),
            ('2015 - 2017', 'Técnico Superior en Actividad Física y Animación Deportiva', 'I.E.S. Nueva Isleta Tony Gallardo'),
        ],
        'skills_h': 'TECNOLOGÍAS',
        'skills': [
            ('IA', 'Integración de LLMs · agentes · MCP · automatización'),
            ('Frontend', 'TypeScript · JavaScript · React · Next.js · Astro · Tailwind CSS'),
            ('Backend', 'Node.js · Express · APIs REST'),
            ('Datos', 'PostgreSQL · Supabase · Prisma · PocketBase'),
            ('Infraestructura', 'Docker · Git · VPS · CI/CD'),
        ],
        'languages_h': 'IDIOMAS',
        'languages': ('Castellano · Nativo', 'Inglés · B2 acreditado'),
    },
    'en': {
        'title': 'CV José Javier Páez Toledo - Full Stack Developer',
        'subject': 'Professional resume 2026',
        'headline': 'Full Stack Developer · Web and Artificial Intelligence',
        'contact': 'Las Palmas, Canary Islands, Spain · +34 620 871 380 · ',
        'profile_h': 'PROFILE',
        'profile': 'Full Stack Developer focused on web products with AI. I build iabot at Iluzona Innova SL and have taken a custom ERP/CRM to production, from the interface to deployment.',
        'experience_h': 'EXPERIENCE',
        'jobs': [
            {
                'date': 'APRIL 2026 - PRESENT',
                'role': 'Full Stack Developer',
                'org': 'Iluzona Innova SL · iabot',
                'bullets': [
                    'Building iabot, a platform where an AI General Manager coordinates AI employees that work with tools, permissions and human approval.',
                    'Priority queue and multiple worker processes to handle spikes: in load testing, median chat wait fell from 20 s to 2 s.',
                    'Computers for the agents (Daytona and remote Windows), per-company MCP servers, GPU jobs and Stripe usage-based billing.',
                    'Node.js/Express and Next.js/React/TypeScript on PostgreSQL (Supabase), with several releases a day and 1,500+ test files.',
                    'Built and deployed Iluzona Control, an ERP/CRM integrated with Holded for quotes, catalogue and audit trail.',
                ],
            },
            {
                'date': 'JANUARY 2023 - PRESENT',
                'role': 'Freelance Web Developer',
                'org': 'Independent projects',
                'summary': 'Apps with React, Astro, PostgreSQL and APIs, from idea to production.',
            },
            {
                'date': '2020 - 2024',
                'role': 'Flat Glass Handler',
                'org': 'Cristalgana Lanzarote SL',
                'summary': 'Technical precision, meeting deadlines and troubleshooting in an industrial setting.',
            },
        ],
        'projects_h': 'FEATURED PROJECTS',
        'projects': [
            ('https://tanke.javistudio.dev/', 'Tanke · Fuel price comparison',
             'Prices across Spain, with AI search. If the official source fails, it uses the last saved copy and alerts me. React, Express, Prisma and PostgreSQL.'),
            ('https://equipo-agentes-delta.vercel.app/', 'Trío · Three AI agents that code and test',
             'Orchestrator, Develop and Testing on Claude: they plan, edit the site and test it in Chromium until it passes. Next.js, Vercel Workflows and Postgres.'),
            ('https://gym.javistudio.dev/', 'Winter Arc · AI training app with an MCP server',
             'Claude plans training and diet from an interview; the server sets calories and checks allergies. OAuth MCP, Next.js, Prisma and PostgreSQL.'),
        ],
        'education_h': 'EDUCATION',
        'education': [
            ('DEC 2025 - OCT 2026', "Master's in Advanced Full Stack Web Development (DWA)", 'Nett Digital School · Completed · Thesis: Tanke'),
            ('FEBRUARY - JUNE 2024', 'Full Stack Web Development Bootcamp', 'Reboot Academy · With honours'),
            ('2015 - 2017', 'Higher Technician Diploma in Physical Activity and Sports Coaching', 'I.E.S. Nueva Isleta Tony Gallardo'),
        ],
        'skills_h': 'SKILLS',
        'skills': [
            ('AI', 'LLM integration · agents · MCP · automation'),
            ('Frontend', 'TypeScript · JavaScript · React · Next.js · Astro · Tailwind CSS'),
            ('Backend', 'Node.js · Express · REST APIs'),
            ('Data', 'PostgreSQL · Supabase · Prisma · PocketBase'),
            ('Infrastructure', 'Docker · Git · VPS · CI/CD'),
        ],
        'languages_h': 'LANGUAGES',
        'languages': ('Spanish · Native', 'English · B2 (certified)'),
    },
}


def generate(output: Path, lang: str = 'es'):
    t = TEXTS[lang]
    pdfmetrics.registerFont(pdfmetrics.Font('CV', 'Helvetica', 'WinAnsiEncoding'))
    pdfmetrics.registerFont(pdfmetrics.Font('CV-Bold', 'Helvetica-Bold', 'WinAnsiEncoding'))
    pdfmetrics.registerFontFamily('CV', normal='CV', bold='CV-Bold',
                                  italic='CV', boldItalic='CV-Bold')
    output.parent.mkdir(parents=True, exist_ok=True)
    c = canvas.Canvas(str(output), pagesize=A4, invariant=1)
    c.setTitle(t['title'])
    c.setAuthor('José Javier Páez Toledo')
    c.setSubject(t['subject'])
    c.setCreator('MyPortfolio/scripts/cv.py')
    width, height = A4
    c.setFillColor(NAVY)
    c.rect(0, height - 128, width, 128, fill=1, stroke=0)
    c.setFillColor(YELLOW)
    c.rect(0, height - 128, 5, 128, fill=1, stroke=0)

    def text(value, x, y, size=8, color=INK, bold=False):
        c.setFillColor(color)
        c.setFont('CV-Bold' if bold else 'CV', size)
        c.drawString(x, y, value)

    def para(value, x, y, w, size=9.4, color=INK, bold=False, gap=6):
        style = ParagraphStyle('cv', fontName='CV-Bold' if bold else 'CV',
                               fontSize=size, leading=size * 1.36, textColor=color)
        p = Paragraph(escape(value), style)
        _, h = p.wrap(w, height)
        if y - h < BOTTOM:
            raise ValueError(f'CV ({lang}) exceeds one page; adjust layout before publishing.')
        p.drawOn(c, x, y - h)
        return y - h - gap

    def section(value, x, y, w, sidebar=False):
        text(value, x, y - 11, 10.5, WHITE if sidebar else NAVY, True)
        c.setStrokeColor(YELLOW)
        c.setLineWidth(1)
        c.line(x, y - 18, x + w, y - 18)
        return y - 29

    text('José Javier Páez Toledo', 36, height - 48, 27, WHITE, True)
    text(t['headline'], 36, height - 70, 10.7, LIGHT)
    text(t['contact'] + EMAIL, 36, height - 94, 8, LIGHT)
    x = 36
    for label, url in LINKS:
        text(label, x, height - 109, 8, YELLOW)
        link_w = pdfmetrics.stringWidth(label, 'CV', 8)
        c.linkURL(url, (x, height - 111, x + link_w, height - 101), relative=0)
        x += link_w + 12
    email_x = 36 + pdfmetrics.stringWidth(t['contact'], 'CV', 8)
    c.linkURL('mailto:' + EMAIL, (email_x, height - 96,
              email_x + pdfmetrics.stringWidth(EMAIL, 'CV', 8), height - 86))

    # Clip the existing portrait into a circle without altering the source photo.
    px, py, radius = width - 73, height - 64, 35
    c.saveState()
    clip = c.beginPath()
    clip.circle(px, py, radius)
    c.clipPath(clip, stroke=0, fill=0)
    portrait = ImageReader(str(ROOT / 'public' / 'javi-paez.jpg'))
    image_w, image_h = portrait.getSize()
    scale = radius * 2 / min(image_w, image_h)
    draw_w, draw_h = image_w * scale, image_h * scale
    c.drawImage(portrait, px - draw_w / 2, py - draw_h / 2,
                width=draw_w, height=draw_h, mask='auto')
    c.restoreState()
    c.setStrokeColor(YELLOW)
    c.setLineWidth(2.2)
    c.circle(px, py, radius, stroke=1, fill=0)

    left, main_w = 36, 311
    right, side_w = 385, width - 36 - 385 - 16
    y = height - 160
    c.setFillColor(NAVY)
    c.roundRect(369, 36, width - 36 - 369, y + 16 - 36, 8, fill=1, stroke=0)

    main_y = section(t['profile_h'], left, y, main_w)
    main_y = para(t['profile'], left, main_y, main_w)
    main_y = section(t['experience_h'], left, main_y - 8, main_w)
    for job in t['jobs']:
        main_y = para(job['date'], left, main_y, main_w, 8, DATE, gap=3)
        main_y = para(job['role'], left, main_y, main_w, 10, NAVY, True, 2)
        if 'bullets' in job:
            main_y = para(job['org'], left, main_y, main_w, 8.8, MUTED)
            for bullet in job['bullets']:
                text('•', left + 2, main_y - 9, 9, YELLOW)
                main_y = para(bullet, left + 11, main_y, main_w - 11, gap=4)
            main_y -= 5
        else:
            main_y = para(job['org'], left, main_y, main_w, 8.8, MUTED, gap=4)
            main_y = para(job['summary'], left, main_y, main_w, color=MUTED, gap=10)
    main_y = section(t['projects_h'], left, main_y - 8 + 4, main_w)
    for url, title, summary in t['projects']:
        c.linkURL(url, (left, main_y - 14, left + main_w, main_y))
        main_y = para(title, left, main_y, main_w, 10, NAVY, True, 3)
        main_y = para(summary, left, main_y, main_w, color=MUTED, gap=8)

    side_y = section(t['education_h'], right, y, side_w, True)
    for date, title, school in t['education']:
        side_y = para(date, right, side_y, side_w, 8, YELLOW, gap=4)
        side_y = para(title, right, side_y, side_w, 9, WHITE, True, 4)
        side_y = para(school, right, side_y, side_w, 9, LIGHT, gap=20)
    side_y = section(t['skills_h'], right, side_y - 6, side_w, True)
    for label, value in t['skills']:
        side_y = para(label, right, side_y, side_w, 8.5, YELLOW, gap=3)
        side_y = para(value, right, side_y, side_w, 9, LIGHT, gap=16)
    side_y = section(t['languages_h'], right, side_y - 6, side_w, True)
    native, second = t['languages']
    side_y = para(native, right, side_y, side_w, 9, WHITE, True)
    side_y = para(second, right, side_y, side_w, 9, LIGHT)
    c.showPage()
    c.save()
    return round(main_y - BOTTOM), round(side_y - BOTTOM)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--lang', choices=['es', 'en', 'all'], default='all')
    parser.add_argument('--output', type=Path,
                        help='Output file; only with a single --lang. Default: public/<name>.pdf')
    args = parser.parse_args()
    langs = ['es', 'en'] if args.lang == 'all' else [args.lang]
    if args.output and len(langs) > 1:
        parser.error('--output needs --lang es or --lang en')
    for lang in langs:
        output = args.output or ROOT / 'public' / OUTPUTS[lang]
        free_main, free_side = generate(output, lang)
        print(f'{output.resolve()}  (margen libre: principal {free_main} pt, lateral {free_side} pt)')
