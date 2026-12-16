# Portfolio de Javier Páez

Portfolio profesional de Javier Páez, desarrollador Full Stack especializado en productos web e inteligencia artificial: experiencia, proyectos en producción, formación y CV descargable.

**En producción:** https://portfolio.javistudio.dev

## Stack

- [Astro](https://astro.build) con salida estática, sin JavaScript de framework en el cliente.
- Tailwind CSS y la fuente Onest.
- Iconos de tecnologías con [Simple Icons](https://simpleicons.org).
- CV en PDF, en español y en inglés, generado con Python y ReportLab (`scripts/cv.py`).

## Estructura

```text
public/
  CV_Javi_Paez.pdf     CV publicado en español (se genera con scripts/cv.py)
  CV_Javi_Paez_EN.pdf  CV publicado en inglés (mismo generador)
  projects/            Capturas de las tarjetas de proyectos
src/
  components/          Secciones: experiencia, proyectos, formación, sobre mí…
  layouts/Layout.astro Metadatos, Open Graph y estilos globales
  pages/index.astro    Página única
scripts/               Generador y pruebas del CV
docs/curriculum.md     Cómo regenerar y revisar el CV
```

## Desarrollo

```sh
npm install
npm run dev       # http://localhost:4321
npm run build     # genera dist/
npm run preview   # sirve dist/ en local
```

## CV

El texto y la maquetación del CV viven en `scripts/cv.py`. Cada cambio del CV regenera los dos PDF de `public/` en el mismo commit. Instrucciones y comprobaciones en [docs/curriculum.md](docs/curriculum.md).

## Despliegue

Cada push a `master` lanza el workflow «Deploy to VPS» (`.github/workflows/deploy.yml`): compila con Node 22 y sube `dist/` al servidor por rsync.
