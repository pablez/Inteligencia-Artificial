# Tabla de variables

Propósito: Conocer cómo los estudiantes de la UPDS (sede Cochabamba) utilizan las herramientas de Inteligencia Artificial en su aprendizaje técnico y qué impacto tienen en sus estudios. Las respuestas serán confidenciales y se utilizarán únicamente con fines académicos.

A continuación se presenta la tabla de variables del estudio. Para cada variable se indica la definición conceptual, la definición operacional (cómo se medirá), los indicadores esperados y el instrumento a usar.

| Variable | Definición conceptual | Definición operacional | Indicadores (qué se espera obtener) | Instrumento |
|---|---|---|---:|---|
| Edad | Intervalo etario del encuestado | Rango de edad en categorías (18-19, 20-24, 25-29, 30-34, 35+) | Distribución porcentual por rango | Encuesta (pregunta 1) |
| Género | Identidad de género declarada | Categorías: F / M / Otro | % por categoría | Encuesta (pregunta 2) |
| Carrera | Carrera universitaria que cursa | Texto categorizado (lista de carreras + otros) | % por carrera; top carreras participantes | Encuesta (pregunta 3) |
| Semestre | Nivel académico actual | Semestre cursado (1..8+) | Distribución por semestre; mediana | Encuesta (pregunta 4) |
| Tipo de IA usada | Naturaleza de la herramienta IA que utiliza principalmente | Opciones: Solo texto / Especializada / No para tareas técnicas / Ninguna | % por tipo; identificación de herramientas comunes | Encuesta (pregunta 5) |
| Frecuencia de uso (3 meses) | Frecuencia con la que utiliza IA en tareas técnicas | Categorías: No uso / 1 vez mes / 2-3 veces mes / 1-2 sem / 3+ sem | % por categoría; tendencia de uso | Encuesta (pregunta 6) |
| Horas por semana | Tiempo semanal dedicado al uso de IA en estudio | Número entero: horas/semana | Media, mediana, percentiles; correlación con percepción de mejora | Encuesta (pregunta 7) |
| Competencia docente | Percepción sobre si el docente guía el uso pedagógico de IA | Categorías: No integra / Tolerado sin guía / Usa como apoyo / Enseña uso responsable | % por categoría; detectar brechas formativas | Encuesta (pregunta 8) |
| Apoyo preferido | Tipo de apoyo que prefieren los estudiantes | Opciones: Acompañamiento docente / Uso de IA / Combinación / No requiere / Otros | % por opción; identificar demanda de capacitación | Encuesta (pregunta 9) |
| Conocimiento responsable | Nivel de conocimiento sobre uso responsable de IA | Categorías: Nulo / Básico / Intermedio / Avanzado | % por nivel; necesita intervenciones formativas | Encuesta (pregunta 10) |
| Revisión crítica | Frecuencia con la que contrastan respuestas de IA | Categorías: Nunca / A veces / Casi siempre / Siempre y contrasto | % por nivel; indicador de pensamiento crítico en uso de IA | Encuesta (pregunta 11) |
| Mejora de comprensión | Percepción sobre si la IA ha mejorado su comprensión técnica | Categorías: No ha mejorado / Ligera / Bastante / Mucho | % por categoría; indicador de impacto percibido | Encuesta (pregunta 12) |
| Ventajas (multi) | Beneficios percibidos del uso de IA | Ítems múltiples (Ahorro tiempo, Acceso rápido, Organización, Práctica, Mejora calidad, Adaptación digital, Mejora perfil, Otros) | Frecuencia de selección por ítem; ranking de ventajas | Encuesta (pregunta 13; casillas múltiples) |
| Riesgos / Dificultades (multi) | Problemas percibidos o riesgos del uso de IA | Ítems múltiples (Errores info, Dependencia, Dificultad para aplicar, Falta de orientación, Pensamiento crítico, Adaptación, Otros) | Frecuencia de selección por ítem; ranking de riesgos | Encuesta (pregunta 14; casillas múltiples) |
| Fecha de respuesta | Fecha y hora en que se registró la encuesta | Timestamp (UTC) | Distribución temporal de recolección | Base de datos / app (created_at) |

## Notas sobre operacionalización

- Las variables de opción múltiple se codifican como texto en la base de datos para facilitar lectura humana y análisis exploratorio. Para análisis estadístico se recomienda normalizar categorías y, cuando proceda, crear variables dummy (0/1) para ítems múltiples (`ventajas`, `riesgos`).
- Para las preguntas de casillas múltiples (`ventajas`, `riesgos`) en la base de datos se almacenan como cadenas separadas por comas; `analysis.py` explota esas cadenas para calcular frecuencias por ítem.
- `hours_per_week` se almacena como entero; verificar valores atípicos antes de análisis (p. ej. > 100 horas).
- Se recomienda mantener un diccionario de códigos (codebook) adicional si se realizan recodificaciones o traducciones.

## Próximos pasos recomendados

- Crear un `codebook.csv` o `data_dictionary.xlsx` con columnas: `variable`, `tipo` (categórica/numérica), `etiquetas`, `valores_permitidos`, `observaciones`.
- Preparar una tabla de indicadores (por ejemplo: 5 indicadores clave) y las pruebas estadísticas propuestas (frecuencias, chi-cuadrado por carrera, ANOVA/kruskal por horas, correlaciones).
- Diseñar un consentimiento informado breve para la encuesta y guardarlo junto con los datos.

Si quieres, genero ahora el `codebook.csv` y la versión `data_dictionary.xlsx`, y preparo una plantilla de imágenes / tablas listos para insertar en el informe final.
