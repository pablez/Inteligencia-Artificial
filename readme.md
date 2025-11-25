Encuesta sobre el uso de la Inteligencia Artificial en el aprendizaje técnico – UPDS Cochabamba
El propósito de esta encuesta es conocer cómo los estudiantes de la
UPDS, sede Cochabamba, utilizan las herramientas de Inteligencia Artificial
(IA) en su aprendizaje técnico y qué impacto tienen en sus estudios. Las
respuestas que se obtengan serán confidenciales y se utilizarán únicamente con
fines académicos

Propósito
El propósito de esta encuesta es conocer cómo los estudiantes de la UPDS (sede Cochabamba) utilizan herramientas de Inteligencia Artificial (IA) en su aprendizaje técnico y qué impacto tienen en su rendimiento y prácticas académicas. Las respuestas serán confidenciales y se usarán únicamente con fines académicos.

**Objetivo general**
Conocer el uso, la percepción y el impacto de las herramientas de IA en el aprendizaje técnico de estudiantes de la UPDS (Cochabamba).

**Objetivos específicos**
- Identificar la frecuencia y el tipo de herramientas de IA utilizadas.
- Evaluar el nivel de conocimiento y uso responsable de la IA por parte de los estudiantes.
- Determinar las ventajas y riesgos percibidos del uso de IA en el aprendizaje técnico.
- Recoger evidencia cuantitativa (384 encuestas) y cualitativa para recomendaciones pedagógicas.

Tamaño de la muestra
Se trabajará con un total de 384 encuestas válidas. La distribución por zonas se ha escalado proporcionalmente desde la tabla ubicada en la imagen "Tabla N°12" (valores originales sumaban 100), aplicando un factor de escala para alcanzar 384 encuestas.

Distribución propuesta (escalado desde la tabla N°12)

| Distrito / Zona (referencia) | Conteo original | Conteo escalado (objetivo) |
|--------------------------------|-----------------|----------------------------:|
| Distrito 4 — Villa Bush (Hipódromo Sud / Hipermaxi Av. Blanco Galindo) | 15 | 58 |
| Distrito 12 — Sarco (Verbo Divino / Hipermaxi Av. Juan de la Rosa) | 15 | 58 |
| Distrito 3 — Villa Bush (IC Norte Av. D'Orbigny) | 14 | 54 |
| Distrito 12 — Queru Queru (IC Norte Av. América) | 14 | 54 |
| Distrito 10 — Noroeste (Sebastián Barba de Padilla / Hipermaxi El Prado) | 14 | 54 |
| Distrito 11 — Muyurina (Seminario San Luis / Hipermaxi Av. Oquendo) | 14 | 53 |
| Distrito 2 — Condebamba (Maryknoll / Hipermaxi Av. Circunvalación Beijing) | 14 | 53 |

Total objetivo: 384 encuestas

Nota: los conteos escalados se han obtenido multiplicando cada conteo original por 3.84 (factor = 384/100) y redondeando para llegar a 384. Si prefieres otra regla de asignación (p. ej. proporcional a población local), puedo recalcularlo.

Marco y estructura de informe
- **Marco conceptual (5 palabras clave):** Inteligencia artificial, aprendizaje técnico, competencias, herramientas, evaluación.
- **Marco teórico (5 palabras clave):** Pedagogía, ética digital, automatización, evaluación formativa, habilidades técnicas.

Estructura del documento final
- Introducción
- Definición y utilidad de la encuesta para el proyecto
- Metodología (muestra, instrumentos, recolección)
- Resultados de la encuesta (tablas y gráficos)
- Análisis y discusión
- Conclusiones y recomendaciones

Plantilla: Tabla de Variables (ejemplo)
| Variable | Definición conceptual | Definición operacional | Indicadores | Instrumento |
|----------|----------------------|------------------------|-------------|-------------|
| Uso de IA | Uso de herramientas de IA en tareas técnicas | Número de horas/semana y frecuencia de uso en 3 meses | Horas semanales; frecuencia (n veces/mes) | Encuesta (cuestionario) |
| Tipo de IA | Clasificación por tipo de herramienta usada | Texto/Multimodal/Especializada/No usa | Porcentaje por tipo | Encuesta |
| Competencia docente | Percepción del estudiante sobre guía docente en IA | Escala Likert sobre competencias del docente | % que responde "Sí"/"No"/"Tolerado" | Encuesta |
| Conocimiento responsable | Nivel de conocimiento sobre uso responsable de IA | Categorías: Nulo/Básico/Intermedio/Avanzado | Distribución porcentual | Encuesta |
| Percepción de mejora | Autoevaluación de mejora en comprensión técnica por IA | Escala: Ninguna/Ligera/Bastante/Mucha | % por categoría | Encuesta |

Formato de la encuesta
- La encuesta será principalmente de opción múltiple (una respuesta), con algunos ítems de casillas múltiples y una pregunta numérica para horas/semana.
- Se propondrá una versión digital (formulario web) y una versión impresa si se requiere apoyo de campo.

Resultados y presentación
- Exportar datos a CSV/Excel.
- Generar tablas de frecuencia y gráficos (gráficos de torta, barras, tablas cruzadas).
- Adjuntar anotaciones de campo y observaciones cualitativas si se recogen.

Conclusiones (formato requerido por la materia)
- Cada párrafo debe responder: Estudio netnográfico / Pregunta de investigación / 2 párrafos relacionados a la encuesta (según plantilla de la materia).

Decisión tecnológica: PHP vs Python (resumen y recomendación)

Opción A — PHP + MySQL + HTML/CSS/JS
- Pros: muy fácil de desplegar en hosting compartido; configuración simple con XAMPP/WAMP; buen soporte para formularios y almacenamiento en MySQL.
- Contras: menos flexible para APIs modernas; el desarrollo de lógica compleja puede resultar más verboso que en Python.

Opción B — Python (Flask o Django) + SQLite/Postgres + HTML/CSS/JS
- Pros: desarrollo rápido con Flask; buenas bibliotecas para análisis de datos (pandas), exportar resultados y generar gráficos; fácil de probar localmente; mejor para integración futura con análisis automatizado.
- Contras: requiere instalar Python/entorno (aunque es sencillo en Windows) y configurar servidor (pero también se puede usar XAMPP o herramientas como Gunicorn/Waitress para producción).

Recomendación inicial
- Recomiendo usar **Python (Flask) + HTML/CSS/JS + SQLite** para el prototipo: permite montar rápidamente un formulario web, guardar respuestas localmente y usar las mismas herramientas (Python) para analizar los datos y generar gráficos. Si prefieres despliegue en hosting compartido sin instalar Python, optamos por **PHP + MySQL**.

¿Qué prefieres? Si estás de acuerdo, en el siguiente paso genero el scaffold inicial del proyecto en la opción que elijas (formularios, endpoints para guardar respuestas y scripts básicos para exportar/análisis).

Formato y archivos a entregar
- `readme.md` (este documento actualizado)
- Carpeta `images/` con las imágenes de soporte
- Plantilla de encuesta en HTML
- Script de backend (según stack elegido)
- Instrucciones rápidas para ejecutar localmente



Indique su rango de edad:
*
Opción múltiple (una respuesta
18 a 19 años
20 a 24 años
25 a 29 años
30 a 34 años
35 años o más

Indique su género:
*
Opción múltiple (una respuesta
Femenino
Masculino


Indique la carrera que estudia en la UPDS, sede Cochabamba:
*
Opción múltiple (una respuesta)

Ingeniería de Sistemas
Ingeniería Comercial
Ingeniería Industrial
Administración de Empresas
Contaduría Pública
Derecho
Otros:


Indique el semestre que actualmente cursa:
*
Opción múltiple (una respuesta)

1.º
2.º
3.º
4.º
5.º
6.º
7.º
8.º o superior


¿Qué tipo de IA utiliza principalmente para resolver tareas técnicas específicas de su carrera (código, cálculos, diseño, etc.)?

*
Opción múltiple (una respuesta)

Solo utilizo IA de Lenguaje/Texto (Ej: ChatGPT, para generar ideas o borradores).
Utilizo IA especializada en mi campo (Ej: IA para programar, simular, o análisis de datos).
No utilizo IA para tareas técnicas; solo para tareas generales (búsqueda de información)
No utilizo ninguna herramienta de IA


En los últimos 3 meses, ¿con qué frecuencia ha utilizado herramientas de inteligencia artificial (por ejemplo, ChatGPT u otras) para sus estudios o tareas técnicas?
*
Opción múltiple (una respuesta)
No las he utilizado
1 vez al mes o menos
2 a 3 veces al mes
1 a 2 veces por semana
3 o más veces por semana


Aproximadamente, ¿cuántas horas a la semana utiliza herramientas de inteligencia artificial para sus estudios o tareas técnicas?
*
Respuesta corta (numérica)




¿Cree que el profesorado de su carrera tiene las competencias necesarias para guiarlo en el uso pedagógico y responsable de la IA en clase?

*
Opción múltiple (una respuesta)
No, el docente no integra la IA o la prohíbe
El docente la tolera, pero no ofrece guía pedagógica
Sí, el docente la usa como herramienta de apoyo en clase
Sí, el docente me enseña a usar la IA para mejorar mi aprendizaje técnico



En general, ¿qué tipo de apoyo prefiere para fortalecer su aprendizaje técnico en su carrera?

*
Opción múltiple (una respuesta)

Acompañamiento del docente
Uso de herramientas de inteligencia artificial
Una combinación equilibrada entre docente e inteligencia artificial
No requiere apoyo
Otros:



Puntúe su nivel de conocimiento sobre el uso responsable de herramientas de inteligencia artificial en sus estudios técnicos:

*
Opción múltiple (una respuesta)

Nulo: no sé cómo usarlas de forma responsable
Básico: conozco algunas recomendaciones generales
Intermedio: aplico varias buenas prácticas de uso responsable
Avanzado: conozco y aplico criterios éticos, académicos y técnicos de uso



Cuando utiliza IA para apoyar sus tareas o estudios, ¿con qué frecuencia analiza críticamente las respuestas antes de usarlas?

*
 Opción múltiple (una respuesta)
Nunca las reviso críticamente
Solo a veces las reviso
Casi siempre las reviso
Siempre las reviso y contrasto con otras fuentes



¿En qué medida considera que el uso de IA ha mejorado su comprensión de los contenidos técnicos de su carrera?

*
 Opción múltiple (una respuesta)
No ha mejorado mi comprensión
La ha mejorado ligeramente
La ha mejorado bastante
La ha mejorado mucho



¿Cuáles considera que son las principales ventajas del uso de inteligencia artificial en su aprendizaje técnico?
*
Casillas de verificación (puede marcar más de una opción)
Ahorro de tiempo al realizar tareas
Acceso rápido a explicaciones y ejemplos técnicos
Organización de ideas y estructura de trabajos
Apoyo para practicar ejercicios o problemas
Mejora de la calidad de mis trabajos escritos
Me ayuda a adaptarme a entornos digitales de aprendizaje
Considero que mejora mi perfil profesional
Otros:



En relación con el uso de inteligencia artificial en sus estudios técnicos, ¿qué dificultades o riesgos ha observado?

*
Casillas de verificación (puede marcar más de una opción)

Me cuesta distinguir información correcta de la incorrecta
Siento que dependo demasiado de la IA para hacer mis tareas
Me resulta difícil aplicar por mí mismo/a lo que la IA me explica
Siento que, a pesar de usar IA, me cuesta aplicar los conocimientos en situaciones reales
Tengo dificultades para adaptarme a nuevas tecnologías o plataformas de IA
No tengo suficiente orientación docente sobre cómo usarla
Me preocupa que afecte mi pensamiento crítico
Otros: