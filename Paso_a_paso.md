 # Paso a paso — Clonar y ejecutar el proyecto (Windows / PowerShell)

 Este documento explica cómo clonar el repositorio y ejecutar localmente el prototipo (Flask + SQLite) que contiene:
 - la encuesta web (`templates/index.html`)
 - el backend (`app.py`) que guarda respuestas en `responses.db`
 - el seeder (`seeds.py`) para generar 384 registros de prueba
 - el análisis (`analysis.py`) para generar tablas, gráficos y un informe HTML/PDF en `output/`

 Requisitos
 - Git (para clonar el repositorio)
 - Python 3.8+ (recomendado). En Windows el lanzador `py` suele estar disponible.
 - Opcional: `wkhtmltopdf` para generar `report.pdf` automáticamente (instrucciones abajo).

 1) Clonar el repositorio

 Abre PowerShell y ejecuta:
 ```powershell
 cd $HOME\OneDrive\Desktop\UPDS\ProyectoFinal\Encuesta
 git clone https://github.com/<usuario>/<repo>.git
 cd <repo>  # o la carpeta creada por el clone
 ```

 2) Crear y activar entorno virtual
 ```powershell
 # Desde la carpeta del proyecto
 py -3 -m venv venv
 ; .\venv\Scripts\Activate.ps1

 # Si PowerShell bloquea la activación por política de ejecución, ejecutar (una sola vez, como usuario):
 Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
 ```

 3) Instalar dependencias Python
 ```powershell
 ; pip install -r requirements.txt
 ```

 4) Inicializar la base de datos y ejecutar la app (probar formulario)
 - La primera vez la app crea `responses.db` y la tabla necesaria.
 ```powershell
 ; py .\app.py
 # Abrir en el navegador: http://127.0.0.1:5000/
 ```

 5) (Opcional) Poblar la base con 384 encuestas de ejemplo
 - El script `seeds.py` inserta datos aleatorios representativos de estudiantes.
 ```powershell
 # Inserta 384 registros (append)
 py .\seeds.py

 # O para borrar registros previos y volver a insertar:
 py .\seeds.py --overwrite
 ```

 6) Exportar respuestas (CSV)
 - Puedes descargar desde la ruta `/export` cuando la app esté corriendo:
 ```text
 http://127.0.0.1:5000/export
 ```

 7) Generar análisis (tablas, gráficos y `report.html`)
 ```powershell
 py .\analysis.py
 # Salida en carpeta ./output/ (CSV, PNG y report.html)
 ```

 8) Generar PDF automático (opcional — requiere wkhtmltopdf)

 Instalar wkhtmltopdf (Windows):
 - Descarga el instalador desde https://wkhtmltopdf.org/downloads.html
 - Instala y recuerda la ruta del ejecutable, por ejemplo:
	 `C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe`

 Ejecutar `analysis.py` pidiendo PDF (pasa la ruta si no está en PATH):
 ```powershell
 py .\analysis.py --pdf --wkpath "C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe"
 # Resultado esperado: ./output/report.pdf
 ```

 Alternativa: abrir `output\report.html` en el navegador y usar el botón "Guardar/Exportar como PDF" (o impresión -> Guardar como PDF).

 9) Notas prácticas y seguridad
 - Para producción no uses `debug=True` en Flask.
 - Protege el endpoint `/export` si las respuestas contienen información sensible.
 - `responses.db` es un archivo SQLite local; copia o respáldalo si necesitas conservar resultados.

 10) Problemas frecuentes
 - `python` no se reconoce: usa `py -3` o instala Python y marca "Add to PATH".
 - Política de ejecución al activar venv: usa `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`.
 - Errores en generación de PDF: confirma que `wkhtmltopdf` funciona desde línea de comandos y que la ruta es correcta.

 11) Comandos rápidos resumen
 ```powershell
 # Clonar
 git clone https://github.com/<usuario>/<repo>.git; cd <repo>

 # Venv e instalar
 py -3 -m venv venv; .\venv\Scripts\Activate.ps1; pip install -r requirements.txt

 # Ejecutar servidor
 py .\app.py

 # Seeder (opcional)
 py .\seeds.py --overwrite

 # Análisis y generar HTML
 py .\analysis.py

 # Generar PDF (si wkhtmltopdf está instalado)
 py .\analysis.py --pdf --wkpath "C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe"
 ```

 Si quieres, puedo crear un `make_pdf.ps1` que intente detectar `wkhtmltopdf` automáticamente y ejecute la conversión; dime si lo prefieres y lo añado.

