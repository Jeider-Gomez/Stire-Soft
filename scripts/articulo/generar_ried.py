"""Artículo de implementación y evaluación de STIRE, en dos formatos a partir del mismo texto.

- RIED: sobre su plantilla oficial (Times New Roman, apartados en MAYÚSCULAS, sin numerar).
- Docente: la «Plantilla Guía V2 - Estructura Genérica de Artículo Científico (IMRyD)» de Toscano (secciones 1 a 7
  numeradas, interlineado 1,15, agradecimientos, financiamiento y conflictos de interés).

El análisis de qué está probado y qué no está en docs/curso-ddse3/articulo-ried/ANALISIS_PROCESO_Y_VERIFICACION.md.
Las referencias son solo las ya verificadas en el artículo de Acta; lo que falta va marcado «[Por escribir: …]».

    python scripts/articulo/generar_ried.py
"""
from pathlib import Path

import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Cm, RGBColor

RAIZ = Path(__file__).resolve().parents[2] / 'docs' / 'curso-ddse3' / 'articulo-ried'
PLANTILLA = RAIZ / 'plantilla_articulos_ried.docx'
SALIDA_RIED = RAIZ / 'STIRE_RIED_borrador.docx'
SALIDA_DOCENTE = RAIZ / 'STIRE_formato_docente_borrador.docx'

TITULO = 'Un tutor inteligente para aprender a programar: implementación y evaluación de STIRE con usuarios principiantes'
TITULO_EN = 'An intelligent tutor for learning to program: implementation and evaluation of STIRE with novice users'

RESUMEN = (
    'Aprender a programar exige retener conceptos que se acumulan de una semana a otra y recibir ayuda cuando el '
    'estudiante se equivoca. Este trabajo presenta la implementación y una evaluación exploratoria de STIRE, un sistema '
    'tutor inteligente web diseñado para el curso Fundamentos de Algoritmia de una universidad pública colombiana. '
    'STIRE combina ejercicios calificados automáticamente, un tutor conversacional basado en un modelo de lenguaje que '
    'orienta con preguntas en lugar de dar la solución, repasos programados con una adaptación del algoritmo SM-2 y un '
    'nivel por competencia que sugiere el siguiente ejercicio. La evaluación combinó una inspección heurística del '
    'equipo con un instrumento de 34 ítems, la observación de 10 personas de 18 a 24 años sin formación en programación, '
    'elegidas por conveniencia, una prueba de estrés de 10 a 100 estudiantes simultáneos y simulaciones con estudiantes '
    'virtuales. La heurística dio 4,21 sobre 5. Las 10 personas completaron el recorrido; las barreras más frecuentes '
    'fueron activar el tutor con una clave personal y entender los repasos (6 de 10 cada una), y la usabilidad '
    'percibida (SUS, cuatro respuestas) fue de 63,1. El servidor no falló con 100 estudiantes, aunque la ejecución de '
    'código fue el cuello de botella. En simulación, el nivel por competencia se correlacionó moderadamente con la '
    'habilidad real (r de 0,32 a 0,48) y la subestimó. Se concluye que el sistema es viable para un curso y que su '
    'efecto en el aprendizaje debe medirse con un grupo real.'
)
CLAVES = 'sistema tutor inteligente; enseñanza de la programación; inteligencia artificial; repetición espaciada; usabilidad'
ABSTRACT = '[Por traducir al inglés cuando el resumen en español quede aprobado. RIED pide una traducción profesional.]'
KEYWORDS = 'intelligent tutoring system; programming education; artificial intelligence; spaced repetition; usability'

# Cada sección: (clave, título RIED, título docente, bloques). Bloques: (tipo, texto).
# Tipos: p (párrafo), s (subapartado: (título RIED, título docente)), falta, cap, tabla, nota, formula.
SECCIONES = [
    ('intro', 'INTRODUCCIÓN', '1. Introducción', [
        ('p', 'Aprender a programar es una de las barreras más conocidas del primer año de las carreras de informática: '
              'cada concepto se apoya en el anterior y el estudiante necesita practicar, equivocarse y recibir '
              'orientación en el momento justo. En un curso con decenas de estudiantes, el docente no puede acompañar '
              'cada intento, y los ejercicios con calificación automática solo dicen si la respuesta está bien o mal.'),
        ('p', 'Desde hace décadas, los sistemas tutores inteligentes intentan cubrir ese vacío. En su revisión, VanLehn '
              '(2011) encontró que los tutores que guían paso a paso se acercan a la efectividad de un tutor humano. Por '
              'otra parte, la psicología del aprendizaje ha mostrado que distribuir la práctica en el tiempo (Cepeda et '
              'al., 2006) y recuperar lo aprendido mediante pruebas (Roediger y Karpicke, 2006) mejoran la retención a '
              'largo plazo, y que la retroalimentación es más útil cuando le dice al estudiante hacia dónde va, cómo va y '
              'qué sigue (Hattie y Timperley, 2007).'),
        ('p', 'Con los modelos de lenguaje apareció una tercera vía: asistentes que conversan con el estudiante. La '
              'experiencia del curso CS50 de Harvard muestra que pueden usarse con una política pedagógica que guía sin '
              'entregar la solución (Liu et al., 2024). Sin embargo, la mayoría de los trabajos se ocupa de una sola de '
              'estas ideas, y son escasas las evaluaciones de sistemas que las reúnan en cursos de América Latina.'),
        ('falta', 'Ampliar el estado del arte con 10 o más estudios de 2023 a 2026 sobre tutores con modelos de lenguaje '
                  'en programación, repaso espaciado en educación superior y modelos de competencias; contrastarlos, no '
                  'solo citarlos. Verificar antes la afirmación sobre la escasez de evaluaciones en América Latina.'),
        ('p', 'En este contexto, el objetivo del trabajo es describir la implementación de STIRE, un sistema tutor '
              'inteligente que integra calificación automática, un tutor conversacional socrático, repasos espaciados y '
              'un nivel por competencia, y presentar una evaluación exploratoria de su usabilidad, de su comportamiento '
              'bajo carga y de la validez de su modelo de competencias en simulación.'),
    ]),
    ('metodo', 'MÉTODO', '2. Materiales y Métodos', [
        ('s', ('Diseño', '2.1. Diseño de la Investigación y Enfoque Metodológico')),
        ('p', 'Se trata de una investigación aplicada de desarrollo tecnológico con una evaluación formativa de enfoque '
              'mixto. El sistema se construyó entre abril y noviembre de 2026 con la metodología MODESEC de diseño de '
              'software educativo basado en competencias (Caro Piñeres et al., 2009), en iteraciones semanales. La '
              'evaluación es exploratoria: busca problemas y límites antes de llevar el sistema a un aula, no mide el '
              'aprendizaje.'),
        ('s', ('Participantes', '2.2. Población, Muestra o Corpus de Estudio')),
        ('p', 'La evaluación tuvo cuatro niveles de evidencia, cada uno con sus participantes (Tabla 1). La inspección la '
              'hicieron los cinco integrantes del equipo, que también desarrollaron el sistema. La observación incluyó '
              'a 10 personas de 18 a 24 años (media de 20,0), familiares, amigos y conocidos del equipo de distintos '
              'lugares, elegidas por conveniencia; nueve no sabían programar y una sabía un poco. Las pruebas de carga '
              'y la simulación usaron estudiantes virtuales.'),
        ('cap', 'Niveles de evidencia de la evaluación'),
        ('tabla', 'pruebas'),
        ('nota', 'Nota: la inspección heurística la hizo el mismo equipo que desarrolló el sistema; los ítems se repartieron entre sus integrantes.'),
        ('s', ('Instrumentos', '2.3. Instrumentos, Herramientas o Algoritmos Base')),
        ('p', 'Para la inspección se usaron dos listas de chequeo, una de interfaz basada en Pressman y Maxim (2019) y '
              'otra de tutores inteligentes basada en Caro Piñeres (2015), y el instrumento de evaluación heurística del '
              'curso, de 34 ítems con escala de 1 a 5, en el que cada problema se califica además por frecuencia (0 a 2) '
              'e impacto (0 a 3), cuyo producto es la severidad. En la observación, un integrante del equipo acompañó a '
              'cada persona con una hoja estructurada que registraba lo que hacía en seis momentos (crear la cuenta, '
              'unirse a la clase, la lección, un ejercicio, el tutor y los repasos), si necesitaba una pista y sus '
              'respuestas a tres preguntas finales. Al terminar, la persona podía responder la escala SUS (Brooke, '
              '1996), interpretada con los rangos de Bangor et al. (2008).'),
        ('p', 'La prueba de estrés usó una batería de ocho casos de uso reales por estudiante virtual (entrar, ver el '
              'perfil y las clases, el contenido, el avance, el siguiente ejercicio, las competencias, responder una '
              'opción múltiple y programar), con pausas de 1 a 3 segundos entre pasos. La simulación usó estudiantes '
              'virtuales con una habilidad oculta por competencia, lo que permite comparar el nivel que calcula el '
              'sistema con la habilidad real, algo imposible con personas.'),
        ('s', ('Procedimiento', '2.4. Procedimiento y Fases Experimentales')),
        ('p', 'Primero, entre el 4 y el 17 de octubre, el equipo aplicó las listas de chequeo antes y después de corregir '
              'lo encontrado. Después, hasta el 5 de noviembre, hizo la evaluación heurística. Luego, del 13 al 20 de '
              'noviembre, observó a las 10 personas, cada una en una sesión individual con la versión desplegada. '
              'Finalmente, el 18 y el 20 de noviembre se corrieron la prueba de estrés y las simulaciones, en un '
              'computador portátil con 8 GB de memoria y una base de datos de prueba.'),
    ]),
    ('sistema', 'EL SISTEMA STIRE', '3. Diseño del Modelo, Sistema o Propuesta Metodológica', [
        ('p', 'STIRE es una aplicación web con un cliente en Nuxt 3 y un servidor en NestJS con base de datos MariaDB. El '
              'docente organiza su clase en lecciones con contenido y ejercicios de cuatro tipos (opción múltiple, '
              'completar, ordenar pasos y programar). El estudiante entra con el código de la clase y recorre las '
              'lecciones a su ritmo.'),
        ('falta', 'Figura 1: arquitectura. Figura 2: el tutor y un ejercicio en el celular.'),
        ('s', ('Calificación y tutor', '3.1. Calificación automática y tutor socrático')),
        ('p', 'Los ejercicios de programación se ejecutan en un juez aislado que compara la salida con casos de prueba y, '
              'cuando falla, explica la diferencia en lenguaje sencillo. El tutor usa un modelo de lenguaje con una '
              'política pedagógica explícita: explica primero el concepto, hace una pregunta de comprobación y nunca '
              'entrega la solución del ejercicio. Cada estudiante lo activa con su propia clave de acceso al modelo, lo '
              'que evita costos a la institución.'),
        ('s', ('Repasos espaciados', '3.2. Repasos espaciados')),
        ('p', 'Lo aprendido vuelve en repasos programados con una adaptación del algoritmo SM-2 (Woźniak, 1990), que '
              'alarga el intervalo cuando el estudiante acierta y lo reinicia cuando falla (Tabla 2).'),
        ('cap', 'Intervalos de repaso de STIRE'),
        ('tabla', 'intervalos'),
        ('s', ('Nivel por competencia', '3.3. Nivel por competencia y recomendación del siguiente ejercicio')),
        ('p', 'Cada ejercicio está asociado a una o más competencias y tiene un peso según su dificultad: 1 punto si es '
              'básico, 2 si es intermedio y 3 si es avanzado. El nivel de una competencia se calcula como'),
        ('formula', 'Nivel = (puntos logrados + 1) / (puntos posibles + 2)'),
        ('p', 'de modo que un estudiante sin intentos empieza en 0,5 y el nivel se mueve hacia lo que muestran sus '
              'respuestas. El docente decide si las competencias se apagan, solo se informan o, además, se usan para '
              'recomendar el siguiente ejercicio, que en ese caso trabaja la competencia más baja sin saltar niveles. '
              'Tras dos intentos sin lograrlo, el sistema remite al concepto y a un ejercicio más sencillo, en lugar de '
              'dar la respuesta. Este componente se incorporó el 18 de noviembre y está apagado por defecto.'),
    ]),
    ('casos', None, '4. Casos de Estudio o Instanciación de la Propuesta', [
        ('p', 'El sistema se instanció con el curso Fundamentos de Algoritmia: 12 lecciones con su contenido, ejercicios '
              'y competencias, cargadas como datos y calificadas por el motor real. Ese mismo curso se usó en la '
              'observación, en la prueba de estrés (una clase con 100 estudiantes virtuales) y en la simulación, en la '
              'que un docente virtual creó dos clases, una con las competencias en «recomendar» y otra en «informar», '
              'con los mismos 15 perfiles de estudiante en cada una.'),
    ]),
    ('resultados', 'RESULTADOS', '5. Resultados', [
        ('s', ('Inspección del equipo', '5.1. Inspección del equipo: listas de chequeo y evaluación heurística')),
        ('p', 'Las listas de chequeo mostraron el efecto de las correcciones: la de interfaz pasó de 20 de 32 puntos '
              '(62,5 %) a 32 (100 %) y la de tutores de 14 de 24 (58,3 %) a 23 (95,8 %). En la evaluación heurística se '
              'calificaron 33 de los 34 ítems, con un promedio de 4,21 sobre 5: 13 ítems obtuvieron 5, 15 obtuvieron 4, '
              '4 obtuvieron 3 y uno obtuvo 2. Dos problemas tuvieron severidad de 4 o más: que los números del avance no '
              'coincidían entre pantallas (4) y que el registro solo admite mayores de 18 años (6), una restricción del '
              'proveedor del modelo de lenguaje. Los problemas más repetidos fueron mensajes de error todavía técnicos y '
              'ayudas que se abrían fuera de la pantalla.'),
        ('s', ('Usuarios principiantes', '5.2. Observación de usuarios principiantes')),
        ('p', 'Siete personas usaron un computador y tres un celular. Las diez completaron el recorrido y ocho '
              'necesitaron al menos una pista del observador. Lo más valorado fueron las lecciones con ejemplos de la '
              'vida diaria, poder escuchar la lección, los ejercicios de arrastrar y soltar y el tutor cuando estaba '
              'activo. La Tabla 3 reúne las dificultades que se repitieron.'),
        ('cap', 'Dificultades que se repitieron en la observación'),
        ('tabla', 'usuarios'),
        ('nota', 'Nota: n = 10. Una persona puede tener varias dificultades.'),
        ('p', 'La barrera del tutor fue concreta: una persona escribió la clave del modelo en el campo del código de la '
              'clase, y otra dijo que sin ayuda no habría podido activarlo. Con el tutor activo, una persona lo encontró '
              'útil pero demasiado técnico y extenso para quien empieza. En programación, la comparación exacta de la '
              'salida frustró a dos personas, que fallaron por un espacio o una mayúscula. Cuatro personas respondieron '
              'la escala SUS, con 47,5, 62,5, 70 y 72,5 puntos (media de 63,1), por debajo de los 81,5 del equipo.'),
        ('s', ('Prueba de estrés', '5.3. Prueba de estrés')),
        ('p', 'El servidor no tuvo ninguna falla en las cuatro etapas (Tabla 4). Navegar, consultar las competencias y '
              'entregar respondieron en menos de medio segundo en el 95 % de los pedidos, incluso con 100 estudiantes. '
              'El cuello de botella fue probar el código: por seguridad y memoria, el juez ejecuta como máximo tres '
              'programas a la vez, y con 100 estudiantes la espera llegó a 9,9 segundos en el percentil 95.'),
        ('cap', 'Tiempo de respuesta según los estudiantes simultáneos'),
        ('tabla', 'estres'),
        ('nota', 'Nota: p95, tiempo por debajo del cual respondió el 95 % de los pedidos. Etapas de 45 segundos, en un portátil de 8 GB.'),
        ('s', ('Simulación', '5.4. Simulación del modelo de competencias')),
        ('p', 'La simulación con 30 estudiantes que entregaban sin pausas encontró un fallo que la batería no cubría: '
              'con diez entregas simultáneas, el servidor agotaba sus conexiones a la base de datos y dejaba de '
              'responder. Se corrigió liberando la conexión antes de procesar las consecuencias de cada entrega, y la '
              'misma simulación terminó sin fallas. Para medir el error del modelo se usó la correlación entre el nivel '
              'calculado y la habilidad oculta, y el sesgo medio:'),
        ('formula', 'Sesgo = Σ (nivel calculado − habilidad real) / N'),
        ('p', 'Con seis lecciones, la correlación fue de 0,46 y el sesgo de −0,15; el estado del sistema coincidió con el '
              'real en el 43 % de las competencias. Con doce lecciones y tres semillas distintas, la correlación fue de '
              '0,32, 0,48 y 0,39, con un error medio de 0,17 a 0,20. El sesgo creció a −0,24 en los estudiantes con '
              'más de diez intentos. Las clases con «recomendar» y con «informar» terminaron casi las mismas lecciones '
              '(por ejemplo, 9,7 frente a 9,5) con tasas de acierto parecidas.'),
    ]),
    ('discusion', 'DISCUSIÓN', '6. Discusión', [
        ('s', (None, '6.1. Discusión y Contraste Epistemológico')),
        ('p', 'Los resultados muestran un sistema estable y comprensible para el equipo, pero con barreras de entrada '
              'para quien llega por primera vez. La distancia entre el SUS del equipo (81,5) y el de los usuarios (63,1) '
              'es esperable: quien construye un sistema conoce sus caminos. Según los rangos de Bangor et al. (2008), '
              '63,1 queda por debajo del promedio aceptable, y las dificultades observadas explican por qué: la mayoría '
              'se concentra en la entrada (registrarse, activar el tutor) y no en el aprendizaje.'),
        ('p', 'En cuanto a la clave personal, el diseño evita costos, pero traslada al estudiante un paso técnico que '
              'seis de cada diez personas no pudieron hacer solas. Experiencias como la de CS50 (Liu et al., 2024), en '
              'las que la institución provee el asistente, no tienen esa barrera; esto sugiere que la vía institucional '
              'es necesaria para un uso en clase.'),
        ('p', 'Respecto a la carga, probar el sistema antes del aula encontró dos problemas que ninguna persona habría '
              'visto en una sesión individual: el límite del juez y el agotamiento de conexiones. Finalmente, el modelo '
              'de competencias ordena razonablemente a los estudiantes, pero los subestima y su sesgo crece con los '
              'intentos, porque todos los intentos pesan igual: un error antiguo sigue bajando el nivel de quien ya '
              'aprendió. Que recomendar y solo informar no se diferencien puede deberse a que los estudiantes '
              'simulados aprenden igual con cualquier ejercicio, una simplificación del propio modelo de simulación.'),
        ('falta', 'Contrastar cada resultado con estudios de 2023 a 2026 (usabilidad de tutores con IA, modelos de '
                  'competencias o de conocimiento como el rastreo bayesiano).'),
        ('p', 'Este estudio tiene límites importantes. La muestra de observación es pequeña y por conveniencia, y solo '
              'cuatro personas respondieron la escala SUS. La inspección la hizo el mismo equipo que desarrolló el '
              'sistema, con los ítems repartidos y sin medir el acuerdo entre evaluadores. Ninguna persona evaluó el '
              'componente de competencias, que se incorporó al final y solo se probó en simulación. La prueba de estrés '
              'se hizo una vez, en un portátil y no en el servidor de producción. Y no se midió el aprendizaje.'),
    ]),
    ('conclusiones', 'CONCLUSIONES', '7. Conclusiones y Trabajo Futuro', [
        ('p', 'STIRE muestra que es viable reunir en un solo sistema la calificación automática, un tutor conversacional '
              'que no entrega soluciones, los repasos espaciados y un modelo de competencias configurable por el docente, '
              'y mantenerlo estable con un curso completo. Las barreras que aparecieron son de entrada y tienen arreglos '
              'concretos, varios ya aplicados. El aporte metodológico es combinar inspección, observación, carga y '
              'simulación: cada nivel encontró problemas que los demás no veían.'),
        ('p', 'Como trabajo futuro, se propone evaluar STIRE con un grupo real del curso durante 2027-1, con la escala '
              'SUS y un cuestionario de aceptación para todos y una prueba corta del docente para validar el nivel por '
              'competencia; dar más peso a los intentos recientes en la ecuación; repetir la prueba de estrés en el '
              'servidor de producción, y ofrecer el tutor por una vía institucional.'),
    ]),
]

CIERRE_DOCENTE = [
    ('Agradecimientos', 'A las diez personas que participaron en la observación. [Por completar.]'),
    ('Financiamiento', 'Este trabajo no recibió financiamiento externo.'),
    ('Conflictos de Interés', 'Los autores desarrollaron el sistema evaluado e hicieron la inspección heurística; no '
                              'tienen relaciones económicas con los proveedores mencionados.'),
]
CIERRE_RIED = [
    ('CONFLICTO DE INTERESES', 'Los autores desarrollaron el sistema evaluado e hicieron la inspección heurística.'),
    ('FINANCIACIÓN', 'Este trabajo no recibió financiación externa.'),
    ('USO DE INTELIGENCIA ARTIFICIAL', '[Por escribir: declarar el uso de IA en la redacción, como pide RIED.]'),
]

REFERENCIAS = [
    'Bangor, A., Kortum, P. T., y Miller, J. T. (2008). An empirical evaluation of the System Usability Scale. International Journal of Human-Computer Interaction, 24(6), 574-594. https://doi.org/10.1080/10447310802205776',
    'Brooke, J. (1996). SUS: A «quick and dirty» usability scale. En P. W. Jordan, B. Thomas, B. A. Weerdmeester y I. L. McClelland (Eds.), Usability evaluation in industry (pp. 189-194). Taylor & Francis.',
    'Caro Piñeres, M. F. (2015). Metamodel for personalized adaptation of pedagogical strategies using metacognition in intelligent tutoring systems [Tesis doctoral, Universidad Nacional de Colombia]. https://repositorio.unal.edu.co/handle/unal/55505',
    'Caro Piñeres, M. F., Toscano Miranda, R. E., Hernández Rozo, F. M., y David Lobo, M. E. (2009). Diseño de software educativo basado en competencias. Ciencia e Ingeniería Neogranadina, 19(1), 71-98. https://doi.org/10.18359/rcin.311',
    'Cepeda, N. J., Pashler, H., Vul, E., Wixted, J. T., y Rohrer, D. (2006). Distributed practice in verbal recall tasks: A review and quantitative synthesis. Psychological Bulletin, 132(3), 354-380. https://doi.org/10.1037/0033-2909.132.3.354',
    'Hattie, J., y Timperley, H. (2007). The power of feedback. Review of Educational Research, 77(1), 81-112. https://doi.org/10.3102/003465430298487',
    'Liu, R., Zenke, C., Liu, C., Holmes, A., Thornton, P., y Malan, D. J. (2024). Teaching CS50 with AI: Leveraging generative artificial intelligence in computer science education. En Proceedings of the 55th ACM Technical Symposium on Computer Science Education V. 1 (pp. 750-756). ACM. https://doi.org/10.1145/3626252.3630938',
    "Pressman, R. S., y Maxim, B. R. (2019). Software engineering: A practitioner's approach (9.ª ed.). McGraw-Hill Education.",
    'Roediger, H. L., y Karpicke, J. D. (2006). Test-enhanced learning: Taking memory tests improves long-term retention. Psychological Science, 17(3), 249-255. https://doi.org/10.1111/j.1467-9280.2006.01693.x',
    'VanLehn, K. (2011). The relative effectiveness of human tutoring, intelligent tutoring systems, and other tutoring systems. Educational Psychologist, 46(4), 197-221. https://doi.org/10.1080/00461520.2011.611369',
    'Woźniak, P. A. (1990). Optimization of learning [Tesis de maestría, Universidad Tecnológica de Poznań]. https://www-v1.supermemo.com/archives1990-2015/english/ol/sm2',
]

TABLAS = {
    'pruebas': [
        ['Nivel', 'Pregunta', 'Participantes', 'Instrumento'],
        ['Inspección', '¿Qué problemas ve quien conoce el sistema?', '5 integrantes del equipo', 'Dos listas de chequeo y evaluación heurística de 34 ítems'],
        ['Observación', '¿Qué hace una persona nueva?', '10 personas de 18 a 24 años (familiares y conocidos)', 'Hoja de observación y escala SUS'],
        ['Carga', '¿Aguanta un curso completo?', '10, 30, 60 y 100 estudiantes virtuales', 'Batería de 8 casos de uso'],
        ['Simulación', '¿El nivel por competencia refleja la habilidad?', '30 estudiantes virtuales con habilidad oculta', 'Correlación y sesgo frente a la habilidad real'],
    ],
    'intervalos': [
        ['Resultado en cada repaso', 'Días hasta los repasos 1 a 6'],
        ['Acierta al primer intento', '1 · 3 · 8 · 20 · 50 · 60'],
        ['Acierta tras varios intentos', '1 · 3 · 6 · 12 · 22 · 37'],
        ['Falla', 'Vuelve a 1 día'],
    ],
    'usuarios': [
        ['Dificultad', 'Personas'],
        ['Activar el tutor con la clave de acceso al modelo', '6 de 10'],
        ['Entender o encontrar los repasos', '6 de 10'],
        ['Registrarse (no lo encuentran o error de conexión)', '5 de 10'],
        ['Completar pseudocódigo o programar sin saber', '5 de 10'],
        ['Ordenar los pasos de un algoritmo', '4 de 10'],
    ],
    'estres': [
        ['Estudiantes a la vez', 'Pedidos por segundo', 'p95 general', 'p95 al probar código'],
        ['10', '7,7', '0,2 s', '0,3 s'],
        ['30', '22,0', '0,4 s', '0,7 s'],
        ['60', '31,9', '3,7 s', '4,2 s'],
        ['100', '34,8', '9,1 s', '9,9 s'],
    ],
}


class Escritor:
    def __init__(self, doc, fuente, interlineado=None):
        self.doc, self.fuente, self.interlineado = doc, fuente, interlineado
        self.n_tabla = 0

    def p(self, texto, tam=12, negrita=False, cursiva=False, centro=False, sangria=False, rojo=False, estilo=None):
        par = self.doc.add_paragraph(style=estilo) if estilo else self.doc.add_paragraph()
        r = par.add_run(texto)
        r.font.name, r.font.size, r.bold, r.italic = self.fuente, Pt(tam), negrita, cursiva
        r.font.color.rgb = RGBColor(0xB0, 0x30, 0x30) if rojo else RGBColor(0, 0, 0)
        par.alignment = WD_ALIGN_PARAGRAPH.CENTER if centro else WD_ALIGN_PARAGRAPH.JUSTIFY
        if sangria:
            par.paragraph_format.first_line_indent = Cm(1)
        if self.interlineado:
            par.paragraph_format.line_spacing = self.interlineado
        return par

    def tabla(self, filas):
        t = self.doc.add_table(rows=len(filas), cols=len(filas[0]))
        # Ninguna de las dos plantillas trae el estilo «Table Grid»: los bordes se ponen a mano.
        bordes = OxmlElement('w:tblBorders')
        for lado in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
            b = OxmlElement(f'w:{lado}')
            b.set(qn('w:val'), 'single'); b.set(qn('w:sz'), '4'); b.set(qn('w:color'), '000000')
            bordes.append(b)
        t._tbl.tblPr.append(bordes)
        for i, fila in enumerate(filas):
            for j, valor in enumerate(fila):
                celda = t.cell(i, j)
                celda.text = ''
                r = celda.paragraphs[0].add_run(valor)
                r.font.name, r.font.size, r.bold = self.fuente, Pt(10), i == 0

    def bloques(self, bloques, ried):
        for tipo, contenido in bloques:
            if tipo == 'p':
                self.p(contenido, sangria=ried)
            elif tipo == 's':
                titulo = contenido[0] if ried else contenido[1]
                if titulo:
                    self.p(titulo, 12, negrita=True, estilo=None if ried else 'Heading 3')
            elif tipo == 'falta':
                self.p(f'[Por escribir: {contenido}]', cursiva=True, rojo=True)
            elif tipo == 'cap':
                self.n_tabla += 1
                self.p(f'Tabla {self.n_tabla}', negrita=True)
                self.p(contenido, cursiva=True)
            elif tipo == 'tabla':
                self.tabla(TABLAS[contenido])
            elif tipo == 'nota':
                self.p(contenido, 9)
            elif tipo == 'formula':
                self.p(contenido, cursiva=True, centro=True)

    def referencias(self):
        for ref in sorted(REFERENCIAS):
            par = self.p(ref)
            par.alignment = WD_ALIGN_PARAGRAPH.LEFT
            par.paragraph_format.left_indent = Cm(1.27)
            par.paragraph_format.first_line_indent = Cm(-1.27)
        self.p(f'[Por escribir: hay {len(REFERENCIAS)} referencias verificadas; RIED pide 25 o más, el 40 % de 2023 a 2026.]',
               cursiva=True, rojo=True)


def vaciar(doc):
    for el in list(doc.element.body):
        if not el.tag.endswith('sectPr'):
            doc.element.body.remove(el)


def ried():
    doc = docx.Document(PLANTILLA)
    vaciar(doc)
    e = Escritor(doc, 'Times New Roman')
    e.p(TITULO, 17, negrita=True, centro=True)
    e.p(TITULO_EN, 14, negrita=True, centro=True)
    e.p('[Autores, ORCID e institución: se suprimen en el primer envío (revisión ciega).]', cursiva=True, centro=True)
    e.p('Resumen', 10, negrita=True)
    e.p(RESUMEN, 10, sangria=True)
    e.p(f'Palabras clave: {CLAVES}', 10, cursiva=True)
    e.p('Abstract', 10, negrita=True)
    e.p(ABSTRACT, 10, cursiva=True, rojo=True)
    e.p(f'Keywords: {KEYWORDS}', 10, cursiva=True)
    for clave, titulo_ried, _, bloques in SECCIONES:
        if titulo_ried:
            e.p(titulo_ried, 12, negrita=True)
        e.bloques(bloques, ried=True)  # La sección de casos no tiene título en RIED: queda al final del método.
    for titulo, texto in CIERRE_RIED:
        e.p(titulo, 12, negrita=True)
        e.p(texto, rojo=texto.startswith('[Por'))
    e.p('REFERENCIAS / REFERENCES', 12, negrita=True)
    e.referencias()
    doc.save(SALIDA_RIED)


def docente():
    doc = docx.Document()
    for sec in doc.sections:
        sec.left_margin = sec.right_margin = sec.top_margin = sec.bottom_margin = Cm(2.5)
    estilo = doc.styles['Normal']
    estilo.font.name, estilo.font.size = 'Times New Roman', Pt(12)
    for h in ('Title', 'Heading 2', 'Heading 3'):
        doc.styles[h].font.name = 'Times New Roman'
        doc.styles[h].font.color.rgb = RGBColor(0, 0, 0)
    e = Escritor(doc, 'Times New Roman', interlineado=1.15)

    e.p(TITULO, 16, negrita=True, centro=True, estilo='Title')
    e.p('[Autores y afiliaciones: nombres completos según su contribución, programa, facultad, institución, ciudad, '
        'país y correo institucional.]', cursiva=True, centro=True, rojo=True)
    e.p('Resumen', 13, negrita=True, estilo='Heading 2')
    e.p(RESUMEN)
    e.p(f'Palabras clave: {CLAVES}.', cursiva=True)
    e.p('Abstract', 13, negrita=True, estilo='Heading 2')
    e.p(ABSTRACT, cursiva=True, rojo=True)
    e.p(f'Keywords: {KEYWORDS}.', cursiva=True)
    for _, _, titulo_doc, bloques in SECCIONES:
        e.p(titulo_doc, 13, negrita=True, estilo='Heading 2')
        e.bloques(bloques, ried=False)
    for titulo, texto in CIERRE_DOCENTE:
        e.p(titulo, 13, negrita=True, estilo='Heading 2')
        e.p(texto)
    e.p('Referencias Bibliográficas', 13, negrita=True, estilo='Heading 2')
    e.referencias()
    doc.save(SALIDA_DOCENTE)


def palabras_cuerpo():
    return sum(len(c.split()) for _, _, _, bloques in SECCIONES for t, c in bloques if t == 'p')


if __name__ == '__main__':
    ried()
    docente()
    print(f'Listo:\n  {SALIDA_RIED}\n  {SALIDA_DOCENTE}')
    print(f'Título: {len(TITULO.split())} palabras (máx. 16) · Resumen: {len(RESUMEN.split())} (200 a 250) · '
          f'Cuerpo escrito: {palabras_cuerpo()} palabras (RIED pide 5.000 a 7.000)')
