# Currículum del portfolio

Hay dos PDF públicos, en español y en inglés: `public/CV_Javi_Paez.pdf` y
`public/CV_Javi_Paez_EN.pdf`. Astro los copia a `dist/` al compilar y el despliegue
existente los publica en https://portfolio.javistudio.dev/CV_Javi_Paez.pdf y
https://portfolio.javistudio.dev/CV_Javi_Paez_EN.pdf. La portada enlaza los dos.

## Fuente editable y generación

El texto y la maquetación están en `scripts/cv.py`; la fotografía es
`public/javi-paez.jpg`. Los textos de los dos idiomas viven juntos en el
diccionario `TEXTS` (`es` y `en`), con la misma estructura: al cambiar uno hay
que cambiar el otro en el mismo commit. Un test comprueba que los dos tienen los
mismos apartados y el mismo número de viñetas. El generador se reconstruyó el 15 de septiembre de 2026
a partir del PDF anterior: no es el script original recuperado.

Requiere Python 3 y las dependencias fijadas en `scripts/requirements-cv.txt`.
La revisión de maquetación usa Helvetica, una de las familias estándar de PDF,
sin depender de Segoe UI ni copiar fuentes propietarias de Windows a la VPS.
El cuerpo principal tiene 9,4 puntos; la columna lateral, 9 puntos. Los márgenes
laterales son de 36 puntos y el panel lateral tiene 16 puntos de margen interior.

```sh
python -m venv .venv-cv
# Linux: source .venv-cv/bin/activate
# PowerShell: .\.venv-cv\Scripts\Activate.ps1
python -m pip install -r scripts/requirements-cv.txt
python scripts/cv.py              # genera los dos idiomas
python -m unittest discover -s scripts -p test_cv.py
npm run build
```

También se puede generar una propuesta sin sobrescribir el PDF del repositorio:

```sh
python scripts/cv.py --lang en --output /ruta/a/propuesta.pdf
```

Antes de publicar, abrir el PDF y revisar la página completa, acentos, fotografía,
columnas y enlaces. Las pruebas comprueban una página, texto esperado, enlaces,
ausencia de los errores corregidos y generación repetible en el mismo entorno.
El generador detiene la ejecución si el contenido supera el margen inferior, y al
terminar imprime el margen libre de cada columna, para saber cuánto cabe aún.
Los metadatos de fecha son fijos por la opción de generación determinista;
la fecha real de una modificación debe consultarse en Git.

Versionar juntos el generador y el PDF actualizado. El flujo existente despliega
al hacer push a `master`; no ejecuta Python automáticamente. Un cambio solo en
el generador no actualiza por sí mismo el PDF servido.

## Corrección del 15 de septiembre de 2026

- Corregido el literal `D&D;` a `D&D`.
- Sustituida la mención a Supabase en proyectos independientes por PostgreSQL,
  coherente con la corrección ya aplicada al portfolio en `bc56b93`.
- Sustituido Supabase por PocketBase en la sección Datos y explicitado PocketBase
  en DM Command, cuya persistencia ya estaba verificada en la VPS.
- Conservados nombre, contacto, fechas, formación y experiencia del documento previo.
- Mantenida la composición de una página con cabecera, fotografía y dos columnas;
  cambia la tipografía para permitir regeneración sin fuentes del sistema.

La segunda revisión mejora tipografía, márgenes y reparto vertical respecto al
commit `735859d`. Sustituye DM Command por Dumelis como proyecto destacado:
calendarios compartidos, invitaciones y sincronización en tiempo real con Next.js,
WebSocket y SQLite, contrastado con el repositorio de Dumelis. Los títulos de
Tanke y Dumelis enlazan directamente a sus aplicaciones públicas.

No se deduce de estas correcciones que Javier nunca haya usado Supabase: se alinea
este documento con los proyectos y el texto actual del portfolio.

## Versión en inglés y casos de iabot (16 de diciembre de 2026)

- El generador produce el CV en español y en inglés desde los mismos datos.
  El inglés figura como «B2 (certified)» / «B2 acreditado», sin subirlo a C1.
- La experiencia en iabot pasa de describir el producto a contar casos concretos,
  comprobados en el servidor de producción: empleados IA con herramientas, permisos
  y aprobación humana; ordenadores para los agentes (Daytona y escritorios Windows),
  servidores MCP por empresa, trabajos en GPU, facturación por consumo con Stripe,
  y la base técnica (Node.js/Express, Next.js/React/TypeScript, PostgreSQL en
  Supabase, publicaciones diarias, más de 1.500 ficheros de tests).
- Supabase vuelve a aparecer en Datos porque iabot lo usa; la corrección del 15 de
  septiembre se refería a los proyectos independientes.
- Para que cupiera en una página se acortaron el perfil y las descripciones de
  Tanke y Dumelis, sin cambiar la tipografía ni los márgenes.

## Proyectos con IA (21 de diciembre de 2026)

- Los proyectos destacados pasan a ser Tanke (búsqueda con Claude), Trío (tres
  agentes de IA) y Winter Arc (servidor MCP). Sale Dumelis.
- Los tres se probaron en funcionamiento antes de publicar: búsqueda real en Tanke,
  ejecución completa en Trío y un turno de la entrevista de Winter Arc.
- Para que cupiera en una página se acortaron los resúmenes de freelance y de
  Cristalgana, y el hueco entre proyectos baja de 10 a 8 pt.

## Selección de proyectos (24 de diciembre de 2026)

- Se mantienen Tanke, Trío y Winter Arc. Winter Arc pasa a contar la entrevista con Claude
  que propone rutina y dieta, publicada ese mismo día.
- La experiencia en iabot se centra en la plataforma de empleados IA y en el ERP/CRM.
