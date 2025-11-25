import sqlite3
import os
import random
from datetime import datetime, timedelta
import argparse

DB_PATH = os.path.join(os.path.dirname(__file__), 'responses.db')

def random_date_within(days=90):
    now = datetime.utcnow()
    delta = timedelta(days=random.randint(0, days), seconds=random.randint(0, 86400))
    return (now - delta).isoformat()

def generate_one():
    age_ranges = ['18-19','20-24','25-29','30-34','35+']
    # University students bias towards 20-24 and 18-19
    age = random.choices(age_ranges, weights=[10, 60, 15, 8, 7])[0]

    gender = random.choices(['F','M','O'], weights=[55,44,1])[0]

    careers = [
        'Ingeniería de Sistemas','Ingeniería Comercial','Ingeniería Industrial',
        'Administración de Empresas','Contaduría Pública','Derecho','Otros'
    ]
    career = random.choices(careers, weights=[30,15,10,12,10,10,13])[0]

    semester = random.choices([str(i) for i in range(1,8)] + ['8+'], weights=[8,10,12,12,15,15,13,15])[0]

    type_ia = random.choices([
        'Solo IA de Lenguaje/Texto', 'IA especializada en mi campo',
        'No utilizo IA para tareas técnicas', 'No utilizo ninguna herramienta de IA'
    ], weights=[50,20,20,10])[0]

    freq_3months = random.choices([
        'No las he utilizado','1 vez al mes o menos','2 a 3 veces al mes','1 a 2 veces por semana','3 o más veces por semana'
    ], weights=[5,10,20,35,30])[0]

    # hours per week correlated with frequency
    freq_to_hours = {
        'No las he utilizado': 0,
        '1 vez al mes o menos': lambda: random.randint(0,1),
        '2 a 3 veces al mes': lambda: random.randint(0,3),
        '1 a 2 veces por semana': lambda: random.randint(1,6),
        '3 o más veces por semana': lambda: random.randint(3,20)
    }
    hours_per_week = freq_to_hours[freq_3months]() if callable(freq_to_hours[freq_3months]) else freq_to_hours[freq_3months]

    docente_competence = random.choices([
        'No, el docente no integra la IA o la prohíbe','El docente la tolera, pero no ofrece guía pedagógica',
        'Sí, el docente la usa como herramienta de apoyo en clase','Sí, el docente me enseña a usar la IA para mejorar mi aprendizaje técnico'
    ], weights=[15,40,30,15])[0]

    apoyo_pref = random.choices([
        'Acompañamiento del docente','Uso de herramientas de inteligencia artificial',
        'Una combinación equilibrada entre docente e inteligencia artificial','No requiere apoyo','Otros'
    ], weights=[40,20,30,5,5])[0]

    conocimiento_responsable = random.choices(['Nulo','Básico','Intermedio','Avanzado'], weights=[10,30,40,20])[0]

    revisar_criticamente = random.choices(['Nunca','Solo a veces','Casi siempre','Siempre y contrasto con otras fuentes'], weights=[5,25,40,30])[0]

    mejora_comprension = random.choices(['No ha mejorado','La ha mejorado ligeramente','La ha mejorado bastante','La ha mejorado mucho'], weights=[10,30,40,20])[0]

    ventajas_options = [
        'Ahorro de tiempo al realizar tareas','Acceso rápido a explicaciones y ejemplos técnicos',
        'Organización de ideas y estructura de trabajos','Apoyo para practicar ejercicios o problemas',
        'Mejora de la calidad de mis trabajos escritos','Me ayuda a adaptarme a entornos digitales de aprendizaje',
        'Considero que mejora mi perfil profesional'
    ]
    # choose 1-4 advantages
    k = random.choices([1,2,3,4], weights=[40,35,20,5])[0]
    ventajas = random.sample(ventajas_options, k)
    if random.random() < 0.05:
        ventajas.append('Otro: mayor rapidez en búsqueda')

    riesgos_options = [
        'Me cuesta distinguir información correcta de la incorrecta',
        'Siento que dependo demasiado de la IA para hacer mis tareas',
        'Me resulta difícil aplicar por mí mismo/a lo que la IA me explica',
        'Siento que, a pesar de usar IA, me cuesta aplicar los conocimientos en situaciones reales',
        'Tengo dificultades para adaptarme a nuevas tecnologías o plataformas de IA',
        'No tengo suficiente orientación docente sobre cómo usarla',
        'Me preocupa que afecte mi pensamiento crítico'
    ]
    # choose 0-3 risks
    kr = random.choices([0,1,2,3], weights=[5,50,30,15])[0]
    riesgos = random.sample(riesgos_options, kr)
    if random.random() < 0.03:
        riesgos.append('Otro: falta de ética en respuestas')

    return {
        'age_range': age,
        'gender': gender,
        'career': career,
        'semester': semester,
        'type_ia': type_ia,
        'freq_3months': freq_3months,
        'hours_per_week': hours_per_week,
        'docente_competence': docente_competence,
        'apoyo_pref': apoyo_pref,
        'conocimiento_responsable': conocimiento_responsable,
        'revisar_criticamente': revisar_criticamente,
        'mejora_comprension': mejora_comprension,
        'ventajas': ','.join(ventajas),
        'riesgos': ','.join(riesgos),
        'created_at': random_date_within(60)
    }

def insert_many(records, overwrite=False):
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
    if overwrite:
        cur.execute('DELETE FROM responses')
        con.commit()
    for r in records:
        cur.execute('''INSERT INTO responses
            (age_range,gender,career,semester,type_ia,freq_3months,hours_per_week,docente_competence,apoyo_pref,conocimiento_responsable,revisar_criticamente,mejora_comprension,ventajas,riesgos,created_at)
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        ''', (
            r['age_range'], r['gender'], r['career'], r['semester'], r['type_ia'], r['freq_3months'], r['hours_per_week'],
            r['docente_competence'], r['apoyo_pref'], r['conocimiento_responsable'], r['revisar_criticamente'], r['mejora_comprension'], r['ventajas'], r['riesgos'], r['created_at']
        ))
    con.commit()
    con.close()

def main():
    parser = argparse.ArgumentParser(description='Seeder para responses.db (genera 384 encuestas)')
    parser.add_argument('--count', type=int, default=384, help='Número de registros a generar')
    parser.add_argument('--overwrite', action='store_true', help='Borrar registros existentes antes de insertar')
    args = parser.parse_args()

    if not os.path.exists(DB_PATH):
        print('Base de datos no encontrada. Ejecuta primero la app para crear la BD (app.py) o crea la tabla responses.')
        return

    records = [generate_one() for _ in range(args.count)]
    insert_many(records, overwrite=args.overwrite)
    print(f'Inserción completada: {args.count} registros ({"sobrescribiendo" if args.overwrite else "append"}).')

if __name__ == '__main__':
    main()
