# Contenido del artículo en español. Cada cifra sale de docs/calidad/ y del repositorio (ver NOTAS_DEL_ARTICULO.md).
TITULO = 'STIRE: un tutor inteligente con repaso espaciado y competencias para aprender a programar'
AUTORES = 'Jeider Jair Gómez Oviedo, José Esteban López Hoyos, Julio César Galvis Vásquez, Jorge Iván Cervantes García, Pedro Gabriel Romero Mendivil y Raúl Emiro Toscano Miranda'
AFILIACION = ('Licenciatura en Informática, Facultad de Educación y Ciencias Humanas, Universidad de Córdoba, Montería, Colombia\n'
              'jgomezoviedo15@correo.unicordoba.edu.co · jlopezhoyos03@correo.unicordoba.edu.co · jgalvisvasquez72@correo.unicordoba.edu.co\n'
              'jcervantesgarcia23@correo.unicordoba.edu.co · promeromendivil65@correo.unicordoba.edu.co · rtoscano@correo.unicordoba.edu.co')
ET_RESUMEN = 'Resumen—'
ET_CLAVES = 'Términos del índice—'
ET_FIG, ET_TAB = 'Fig.', 'TABLA'
NOTA_PIE = 'Manuscrito en preparación. R. E. Toscano Miranda es docente de la Universidad de Córdoba, Montería, Colombia.'
ET_ACK, ET_REFS = 'Agradecimientos', 'Referencias'

RESUMEN = (
    'Aprender a programar exige práctica constante y ayuda oportuna cuando el estudiante se equivoca. '
    'Este artículo presenta STIRE, un sistema tutor inteligente web para cursos universitarios '
    'de introducción a la programación, y los resultados de su evaluación. STIRE integra ejercicios calificados '
    'automáticamente por un juez aislado, un tutor conversacional basado en un modelo de lenguaje con una política '
    'socrática que guía con preguntas y pistas sin entregar la solución, repasos espaciados con una adaptación del '
    'algoritmo SM-2 y un nivel por competencia, configurable por el docente. El sistema '
    'se desarrolló entre abril y noviembre de 2026 y se evaluó en cuatro niveles: listas de chequeo y evaluación '
    'heurística del equipo, observación de 10 usuarios principiantes, prueba de estrés con hasta 100 estudiantes '
    'simultáneos y simulación con estudiantes virtuales. Las listas de chequeo mejoraron de 62,5 % a 100 % (interfaz) y '
    'de 58,3 % a 95,8 % (tutores), y la evaluación heurística promedió 4,21 sobre 5. Los 10 usuarios, nueve de ellos sin '
    'experiencia en programación, completaron el recorrido de registro, lección, ejercicio, tutor y repasos, y valoraron '
    'los ejemplos cotidianos y la lección en audio. El servidor respondió sin '
    'errores internos con 100 estudiantes simultáneos, y la simulación permitió corregir un agotamiento de conexiones '
    'antes de su uso en clase. El nivel por competencia se correlacionó moderadamente con la habilidad simulada '
    '(r de 0,32 a 0,48). Los resultados muestran que el sistema es viable para un curso y sientan la base para evaluar '
    'el aprendizaje con un grupo real.')
CLAVES = ('aprendizaje de la programación, competencias, modelos de lenguaje, repetición espaciada, '
          'sistemas tutores inteligentes, usabilidad')

CUERPO = [
    ('h1', 'I. INTRODUCCIÓN'),
    ('p', 'Aprender a programar es una de las barreras más conocidas del primer año de las carreras de informática: cada '
          'concepto se apoya en el anterior y el estudiante necesita practicar, equivocarse y recibir orientación en el '
          'momento justo. En un curso con decenas de estudiantes, el docente no puede acompañar cada intento, y los '
          'ejercicios con calificación automática suelen limitarse a decir si la respuesta es correcta [@paiva22; @ihantola10].'),
    ('p', 'La literatura ofrece tres ideas complementarias. La primera es la tutoría individual: Bloom estimó que los '
          'estudiantes con tutor superan en dos desviaciones estándar a quienes aprenden en grupo [@bloom84], y VanLehn '
          'halló que los sistemas tutores que guían paso a paso se acercan a la efectividad de la tutoría humana [@vanlehn11]. '
          'Un tutor, además, debe equilibrar la ayuda: darla toda reduce el aprendizaje profundo y no darla lleva al abandono '
          '[@koedinger07]. La segunda es la práctica distribuida y la recuperación activa, que mejoran la retención a largo '
          'plazo [@cepeda06; @roediger06; @latimier21; @kang16]. La tercera es la retroalimentación que le dice al estudiante '
          'hacia dónde va, cómo va y qué sigue [@hattie07].'),
    ('p', 'Los modelos de lenguaje abrieron una cuarta vía: asistentes que conversan con el estudiante. Experiencias en '
          'cursos reales, como CS50 [@liu24] y CodeAid [@kazemitabaar24], los usan con restricciones pedagógicas para que no '
          'entreguen la solución, y un ensayo aleatorizado con un tutor de inteligencia artificial diseñado con principios '
          'pedagógicos reportó un aprendizaje mayor que el de una clase de aprendizaje activo [@kestin25]. Al mismo tiempo, '
          'se reconoce que estas herramientas exigen un diseño cuidadoso, sobre todo para quienes empiezan [@becker23; @prather24; @denny24].'),
    ('p', 'Sin embargo, la mayoría de los trabajos se ocupa de una sola de estas ideas. Este artículo presenta STIRE '
          '(Sistema Tutor Inteligente con Repetición Espaciada), un sistema web que las reúne en una misma aplicación, y '
          'describe cómo se evaluó antes de llevarlo a un aula. Sus contribuciones son:'),
    ('lista', [
        'el diseño e implementación de un sistema que integra calificación automática, un tutor conversacional socrático, '
        'repasos espaciados y un nivel por competencia, con el control en manos del docente;',
        'un modelo de competencias de una sola ecuación, transparente y configurable, pensado para que el docente lo entienda;',
        'una evaluación en cuatro niveles complementarios (inspección, observación de usuarios, carga y simulación) que puede '
        'repetirse en otros sistemas educativos; y',
        'evidencia de viabilidad y de usabilidad con usuarios principiantes, y de estabilidad con un curso completo.']),

    ('h1', 'II. TRABAJOS RELACIONADOS'),
    ('h2', 'A. Tutoría inteligente y modelos del estudiante'),
    ('p', 'Los sistemas tutores inteligentes modelan lo que sabe el estudiante para decidir qué ayuda ofrecerle. El enfoque '
          'clásico es el rastreo del conocimiento, que estima con un modelo probabilístico si el estudiante domina cada '
          'habilidad [@corbett95]. STIRE adopta a propósito una alternativa más simple, una ecuación con pesos por dificultad, '
          'para que el docente pueda leerla, explicarla y configurarla.'),
    ('h2', 'B. Repetición espaciada'),
    ('p', 'Repasar a intervalos crecientes mejora la retención [@cepeda06; @latimier21; @kang16]. El algoritmo SM-2 (SuperMemo 2) '
          '[@wozniak90], derivado del trabajo sobre la optimización del espaciado [@wozniak94], ajusta el intervalo según el '
          'desempeño de cada repaso, y es la base de STIRE.'),
    ('h2', 'C. Asistentes con modelos de lenguaje en programación'),
    ('p', 'Se han reportado despliegues en cursos de programación [@liu24; @kazemitabaar24], estudios de un semestre en '
          'cursos introductorios [@lyu24] y análisis de sus oportunidades y riesgos para quienes empiezan '
          '[@becker23; @prather24; @denny24]. STIRE se inscribe en esta línea con una política explícita: explicar primero el '
          'concepto, comprobar la comprensión con una pregunta y no entregar nunca la solución.'),
    ('h2', 'D. Evaluación automática de código'),
    ('p', 'Las revisiones sobre evaluación automática [@ihantola10; @paiva22] muestran que los sistemas se apoyan en casos de '
          'prueba y en la ejecución aislada del código, una práctica ya descrita para entornos de curso [@malan13]. STIRE '
          'sigue ese enfoque y agrega una explicación en lenguaje sencillo de la diferencia entre la salida obtenida y la esperada.'),

    ('h1', 'III. EL SISTEMA STIRE'),
    ('h2', 'A. Proceso de desarrollo'),
    ('p', 'STIRE se construyó entre abril y noviembre de 2026 con la metodología MODESEC de diseño de software educativo '
          'basado en competencias [@caro09], en iteraciones semanales. El repositorio registra 1.064 confirmaciones (commits) '
          'entre el 27 de abril y el 20 de noviembre y las versiones 1.0.0 (2 de octubre), 2.0.0 (17 de octubre) y 2.4.0 '
          '(27 de octubre); después se rediseñó la interfaz para la versión 3. El sistema está desplegado y en funcionamiento.'),
    ('h2', 'B. Arquitectura'),
    ('p', 'STIRE es una aplicación web con un cliente de página única en Nuxt 3 y un servidor en NestJS con base de datos '
          'MariaDB (Fig. 1). Tiene tres roles: el estudiante entra con el código de su clase y recorre las lecciones a su '
          'ritmo; el docente organiza la clase en lecciones con contenido y ejercicios; y el administrador gestiona la '
          'plataforma. Los ejercicios son de cuatro tipos: opción múltiple, completar, ordenar pasos y programar.'),
    ('fig', 'fig1_arquitectura.png', 'Arquitectura de STIRE: cliente web, servidor con sus módulos pedagógicos, base de datos, juez aislado y modelo de lenguaje.', 3.3),
    ('h2', 'C. Calificación y juez aislado'),
    ('p', 'Los ejercicios de programación se ejecutan en un juez aislado que compara la salida con casos de prueba y, cuando '
          'no coincide, explica la diferencia en lenguaje sencillo. Por seguridad y memoria, el juez ejecuta como máximo '
          'tres programas a la vez; los demás esperan en fila.'),
    ('h2', 'D. Tutor socrático'),
    ('p', 'El tutor usa un modelo de lenguaje con una política pedagógica explícita: explica primero el concepto, hace una '
          'pregunta de comprobación y no entrega la solución del ejercicio (Fig. 2). La ayuda crece por niveles solo si el '
          'estudiante sigue sin lograrlo. Cada estudiante activa el tutor con su propia clave de acceso al modelo, lo que '
          'mantiene en cero el costo para la institución.'),
    ('fig', 'fig2_celular.png', 'STIRE en el celular (versión 2.0): ejercicio de programación (izquierda) y Tutor que guía con una pregunta sin dar la solución (derecha).', 3.3),
    ('h2', 'E. Repasos espaciados'),
    ('p', 'Lo aprendido vuelve en repasos programados con una adaptación de SM-2: el intervalo se alarga cuando el estudiante '
          'acierta y se reinicia cuando falla (Tabla I).'),
    ('tabla', 'Intervalos de repaso de STIRE', ['Resultado del repaso', 'Días hasta los repasos 1 a 6'], [
        ['Acierta al primer intento', '1 · 3 · 8 · 20 · 50 · 60'],
        ['Acierta tras varios intentos', '1 · 3 · 6 · 12 · 22 · 37'],
        ['Falla', 'Vuelve a 1 día']], [1.75, 1.7], None, True),
    ('h2', 'F. Nivel por competencia'),
    ('p', 'Cada ejercicio se asocia a una o más competencias y pesa según su dificultad: 1 punto si es básico, 2 si es '
          'intermedio y 3 si es avanzado. El nivel de una competencia es'),
    ('eqm', 'nivel', 1),
    ('p', 'donde *L* son los puntos logrados y *P* los posibles. Un estudiante sin intentos empieza en 0,5 y el nivel se mueve '
          'hacia lo que muestran sus respuestas. El docente decide si las competencias se apagan, solo se informan o, además, '
          'se usan para recomendar el siguiente ejercicio, que en ese caso trabaja la competencia más baja sin saltar '
          'niveles. Tras dos intentos sin lograrlo, el sistema remite al concepto y a un ejercicio más sencillo en lugar de '
          'dar la respuesta. Todas las funciones del docente son opcionales.'),
    ('h2', 'G. Curso de aplicación'),
    ('p', 'El sistema se instanció con el curso Fundamentos de Algoritmia: 12 lecciones con su contenido, ejercicios y '
          'competencias, cargadas como datos y calificadas por el motor real. Ese curso se usó en la observación, en la '
          'prueba de estrés y en la simulación.'),

    ('h1', 'IV. MÉTODO DE EVALUACIÓN'),
    ('h2', 'A. Diseño'),
    ('p', 'Se trata de una investigación aplicada de desarrollo tecnológico con una evaluación formativa de enfoque mixto: '
          'cuantitativo (tareas logradas, calificaciones y tiempos de respuesta) y cualitativo (lo que las personas dicen y '
          'hacen mientras usan el sistema). La evaluación busca valorar la viabilidad y la usabilidad de STIRE antes de '
          'llevarlo a un aula; no mide el aprendizaje. Se organizó en cuatro niveles, cada uno con una pregunta distinta (Tabla II).'),
    ('tabla', 'Niveles de evidencia de la evaluación', ['Nivel', 'Pregunta', 'Participantes', 'Instrumento'], [
        ['Inspección', '¿Qué ve quien conoce el sistema?', '5 integrantes del equipo', 'Listas de chequeo; heurística de 34 ítems'],
        ['Observación', '¿Qué hace una persona nueva?', '10 usuarios de 18 a 24 años', 'Hoja de observación con 8 tareas'],
        ['Carga', '¿Soporta un curso completo?', '10 a 100 estudiantes virtuales', 'Batería de 8 casos de uso'],
        ['Simulación', '¿El nivel refleja la habilidad?', '30 estudiantes virtuales', 'Correlación y sesgo']],
     [0.78, 0.95, 0.8, 0.92], 'Nota: la inspección la hizo el mismo equipo que desarrolló el sistema.', True),
    ('h2', 'B. Participantes'),
    ('p', 'La inspección la realizaron los cinco integrantes del equipo, que también desarrollaron el sistema y actuaron como '
          'evaluadores. Para la observación se seleccionaron 10 personas de 18 a 24 años (media de 20,0), mayores de edad '
          'porque el registro de STIRE así lo exige; la característica de interés fue su experiencia previa en programación: '
          'nueve no sabían programar y una sabía un poco. Las pruebas de carga y la simulación usaron estudiantes virtuales.'),
    ('h2', 'C. Inspección del equipo'),
    ('p', 'Se aplicaron dos listas de chequeo, una de interfaz basada en Pressman y Maxim [@pressman20] y otra de tutores '
          'inteligentes basada en Caro Piñeres [@caro15], antes y después de incorporar mejoras. Además, los cinco integrantes '
          'calificaron el sistema con el instrumento de evaluación heurística del curso, adaptado a STIRE: 34 ítems agrupados '
          'en 14 heurísticas (visibilidad del estado, correspondencia con el mundo real, control y libertad, coherencia, '
          'prevención y recuperación de errores, aprendizaje y autonomía, imágenes y animación, atención, eficiencia, ayuda '
          'en el momento justo, estética, ayuda y documentación, y protección de datos), más cinco filas de evaluación general.'),
    ('p', 'Cada evaluador trabajó de forma independiente, sin ver las calificaciones de los demás, y se puso en el lugar de '
          'un estudiante que no sabe programar y, en las tareas del docente, de un docente que no conoce STIRE. Antes de calificar '
          'realizó dos recorridos de unos 20 minutos: como estudiante (unirse a una clase, hacer una lección completa, resolver '
          'un ejercicio de programar fallando una vez a propósito, preguntarle al Tutor y revisar su progreso) y como docente '
          '(crear un tema, una lección y ejercicios, pedir ejercicios al Asistente y publicar un aviso). La revisión se hizo en el '
          'computador y con una pasada en el celular. Cada ítem se calificó de 1 a 5, con la regla de asignar la nota más baja ante '
          'la duda; cuando había un problema, se registraba su frecuencia (0 a 2) y su impacto (0 a 3), y la severidad es su producto.'),
    ('h2', 'D. Observación con usuarios'),
    ('p', 'La observación fue directa, no participante y con pensamiento en voz alta: un integrante del equipo acompañaba a '
          'cada persona, miraba su pantalla y anotaba sin enseñar ni señalar. Cada sesión duró unos 40 minutos y comenzó con '
          'la explicación de que se probaba el sistema y no a la persona, de que su identidad no aparecería (solo un código) y '
          'de que podía detenerse cuando quisiera, y se obtuvo su consentimiento informado. Luego la persona resolvió ocho tareas (Tabla III) y respondió tres preguntas '
          'finales: qué fue lo más confuso, qué le gustó y si lo usaría para aprender a programar.'),
    ('tabla', 'Tareas de la observación', ['Tarea', 'Se cuenta como lograda cuando…'], [
        ['T1. Crear su cuenta', 'Entra a su inicio con la cuenta nueva'],
        ['T2. Unirse a la clase', 'Ve la clase en su inicio'],
        ['T3. Leer la primera lección', 'Llega al final de la lección'],
        ['T4. Primer ejercicio', 'Entrega y el sistema lo da por bueno'],
        ['T5. Ejercicio de programar', 'Entrega una solución que pasa los casos'],
        ['T6. Pedir ayuda al Tutor', 'Recibe una respuesta del Tutor'],
        ['T7. Abrir «Mi progreso»', 'Lo encuentra y explica cómo va'],
        ['T8. Buscar sus repasos', 'Encuentra sus repasos']],
     [1.35, 2.1], 'Nota: las tareas se leen tal cual, sin explicar cómo resolverlas.', True),
    ('p', 'Se aplicó una regla de ayuda: si la persona llevaba dos minutos sin avanzar, el observador preguntaba «¿qué estás '
          'buscando?»; si pasaba un minuto más, daba una sola pista y la tarea quedaba «con ayuda». Las anotaciones usaron siete '
          'códigos (duda, error, recuperación, pregunta, ayuda del observador, comentario positivo y comentario de frustración) '
          'y cada problema se clasificó por gravedad de 1 a 3.'),
    ('h2', 'E. Prueba de estrés y simulación'),
    ('p', 'La prueba de estrés usó una batería de ocho casos de uso reales por estudiante virtual: entrar, ver el perfil y las '
          'clases, el contenido, el avance, el siguiente ejercicio, las competencias, responder una opción múltiple y programar '
          '(probar el código dos veces y entregar). Cada uno de los 100 estudiantes de prueba, matriculados en la clase de '
          'Fundamentos de Algoritmia, llegaba con su propia dirección IP, como en producción, para que se aplicara el límite de '
          'pedidos por persona. Hubo cuatro etapas de 45 segundos con 10, 30, 60 y 100 estudiantes que entraban de forma '
          'escalonada en los primeros 5 segundos, con pausas de 1 a 3 segundos entre pasos. Las etapas se midieron con el '
          'percentil 95 (p95) del tiempo de respuesta. La prueba no incluyó al Tutor ni al Asistente, que dependen de la clave '
          'de cada persona, y los scripts y los datos crudos quedaron en el repositorio para repetirla.'),
    ('p', 'La simulación usó estudiantes virtuales con una habilidad oculta por competencia, lo que permite comparar el nivel '
          'que calcula el sistema con la habilidad real, algo imposible con personas. Un docente virtual creó dos clases, una con '
          'las competencias en «recomendar» y otra en «informar», con los mismos 15 perfiles de estudiante en cada una. Se midió '
          'la correlación entre el nivel calculado y la habilidad, y el sesgo medio:'),
    ('eqm', 'sesgo', 2),
    ('p', 'donde *n*~i~ es el nivel calculado y *h*~i~ la habilidad real del estudiante *i*, y *N* es el número de estudiantes simulados.'),
    ('h2', 'F. Procedimiento'),
    ('p', 'Entre el 4 y el 17 de octubre, el equipo aplicó las listas de chequeo antes y después de incorporar mejoras. '
          'Después, a comienzos de noviembre, realizó la evaluación heurística. Del 13 al 20 de noviembre observó a las 10 '
          'personas, cada una en una sesión individual con la versión desplegada. El 18 y el 20 de noviembre se corrieron la '
          'prueba de estrés y la simulación con una base de datos de prueba.'),

    ('h1', 'V. RESULTADOS'),
    ('h2', 'A. Implementación'),
    ('p', 'El sistema quedó desplegado y en funcionamiento con las funciones de la Tabla IV, organizadas por rol. Todas las '
          'funciones del docente son opcionales y configurables, y ninguna acción del Asistente se publica sin su decisión: '
          'el docente puede aplicar, revisar los cambios, editar o descartar cada borrador. La plataforma se ofrece sin costo '
          'para la institución.'),
    ('tabla', 'Funciones implementadas por rol', ['Rol', 'Funciones'], [
        ['Estudiante', 'Lecciones con texto, video y consola; ejercicios de cuatro tipos; Tutor socrático; repasos espaciados; nivel por competencia; lección en audio; tema, contraste, letra, movimiento y sonido configurables'],
        ['Docente', 'Resumen de la clase; contenido del curso (temas y lecciones, vista como estudiante); creación de ejercicios; Asistente con borradores; avisos a la clase; asistencia; competencias apagadas, informadas o recomendadas'],
        ['Administrador', 'Panel de administración de la plataforma'],
        ['Plataforma', 'Calificación automática con juez aislado; accesibilidad; registro para mayores de 18 años; manual de ayuda y recorridos guiados']],
     [0.8, 2.65], None, True),
    ('h2', 'B. Inspección del equipo'),
    ('p', 'Las listas de chequeo mostraron el efecto de las mejoras: la de interfaz pasó de 20 de 32 puntos (62,5 %) a 32 '
          '(100 %) y la de tutores de 14 de 24 (58,3 %) a 23 (95,8 %). En la evaluación heurística se calificaron 33 de los '
          '34 ítems, con un promedio de 4,21 sobre 5: 13 ítems obtuvieron 5, 15 obtuvieron 4, cuatro obtuvieron 3 y uno '
          'obtuvo 2. La usabilidad general y el potencial educativo obtuvieron 4,25 cada uno, con las respuestas de cuatro evaluadores.'),
    ('p', 'La Tabla V resume el promedio por heurística. Coherencia y estándares, imágenes y animación, ayuda en el momento '
          'justo y estética obtuvieron 5,00: los evaluadores encontraron la misma línea gráfica en los dos roles, una navegación '
          'predecible, un simulador y diagramas que ayudan, y recorridos, glosario, menú de ayuda y Tutor con contexto. Los evaluadores '
          'midieron que las pantallas responden en menos de 1,8 s y que el Tutor tarda entre 1,8 y 3,5 s, con '
          'un aviso de espera. Dos personas nuevas lograron lo básico solas en unos ocho minutos.'),
    ('tabla', 'Calificación promedio por heurística (1 a 5)', ['Heurística', 'Ítems', 'Promedio'], [
        ['Coherencia y estándares', '3', '5,00'],
        ['Imágenes y animación', '1', '5,00'],
        ['Ayuda en el momento justo', '1', '5,00'],
        ['Estética y diseño minimalista', '3', '5,00'],
        ['Prevención de errores', '2', '4,50'],
        ['Eficiencia', '3', '4,33'],
        ['Recuperarse de errores', '3', '4,33'],
        ['Visibilidad del estado', '3', '4,00'],
        ['Control y libertad', '2', '4,00'],
        ['Atención del estudiante', '1', '4,00'],
        ['Ayuda y documentación', '3', '4,00'],
        ['Protección de datos', '2', '3,50'],
        ['Mundo real', '3', '3,67'],
        ['Aprendizaje y autonomía', '3', '3,33']],
     [2.0, 0.6, 0.85], 'Nota: 33 ítems calificados; un ítem de control y libertad quedó sin calificar.', False),
    ('p', 'Los hallazgos se registraron con su severidad (frecuencia por impacto). Solo dos alcanzaron 4 o más: la coherencia de '
          'los números del avance entre pantallas (4), que quedó registrada para su corrección, y la restricción del registro a '
          'mayores de 18 años (6), que corresponde a una decisión de diseño ligada a los términos del proveedor del modelo de '
          'lenguaje.'),
    ('h2', 'C. Usuarios finales'),
    ('p', 'Siete personas usaron un computador y tres un celular. Las diez completaron el recorrido completo de registro, '
          'lección, ejercicio, tutor y repasos, ocho de ellas con alguna pista puntual del observador. Lo más valorado fueron '
          'las lecciones con ejemplos de la vida diaria, poder escuchar la lección, los ejercicios de arrastrar y soltar y el '
          'tutor cuando estaba activo, que una persona encontró útil. Estos resultados provienen de personas con poca o ninguna '
          'experiencia previa en programación: nueve de las diez no sabían programar.'),
    ('h2', 'D. Prueba de estrés'),
    ('p', 'En las cuatro etapas se hicieron 5.812 pedidos (402, 1.184, 1.834 y 2.392) a un ritmo de 7,7 a 34,8 por segundo. '
          'El servidor no tuvo ningún error interno ni pedido sin respuesta (Tabla VI y Fig. 3). La herramienta contó además como '
          'error 34, 90 y 128 respuestas 400 de «empezar opción múltiple», producidas por el límite de intentos por ejercicio '
          'cuando los mismos estudiantes repetían el ejercicio de una etapa a otra; son respuestas esperadas del sistema y no fallas.'),
    ('tabla', 'Tiempo de respuesta según los estudiantes simultáneos', ['Estudiantes', 'Pedidos/s', 'p95 total (s)', 'p95 probar código (s)', 'Errores del servidor'], [
        ['10', '7,7', '0,2', '0,3', '0'],
        ['30', '22,0', '0,4', '0,7', '0'],
        ['60', '31,9', '3,7', '4,2', '0'],
        ['100', '34,8', '9,1', '9,9', '0']],
     [0.78, 0.58, 0.66, 0.74, 0.69], 'Nota: p95 es el tiempo bajo el cual respondió el 95 % de los pedidos. Etapas de 45 s.', False),
    ('fig', 'fig3_estres.png', 'Tiempo de respuesta p95 según los estudiantes simultáneos.', 3.2),
    ('p', 'Con 100 estudiantes simultáneos, la mitad de los pedidos de navegación respondió en menos de 0,14 s y el 95 % en menos '
          'de 0,37 s, incluida la siguiente actividad (Tabla VII). Entregar un ejercicio de programar tardó 0,12 s en el p95. La '
          'ejecución de código fue el punto de mayor demanda: el juez ejecuta como máximo tres programas a la vez, por seguridad y '
          'memoria, y los demás esperan en fila; con 100 estudiantes su p95 fue de 9,9 s, sin que ningún estudiante se quedara sin '
          'respuesta. Este límite puede ajustarse según la memoria del servidor.'),
    ('tabla', 'Tiempos de respuesta por caso con 100 estudiantes (ms)', ['Caso de uso', 'Pedidos', 'p50', 'p95'], [
        ['Entrar', '100', '99', '124'],
        ['Mis clases', '208', '10', '46'],
        ['Contenido de la clase', '208', '69', '134'],
        ['Tablero de avance', '208', '41', '115'],
        ['Siguiente ejercicio', '208', '131', '370'],
        ['Competencias', '208', '66', '213'],
        ['Entregar opción múltiple', '80', '136', '452'],
        ['Empezar programar', '189', '73', '263'],
        ['Entregar programar', '189', '30', '120'],
        ['Probar código', '378', '8.505', '9.947']],
     [1.55, 0.6, 0.6, 0.7], 'Nota: p50 es la mediana; p95, el percentil 95.', False),
    ('h2', 'E. Simulación'),
    ('p', 'La simulación con 30 estudiantes que entregaban sin pausas encontró un fallo que la batería de estrés no cubría: con '
          'diez entregas simultáneas, el servidor agotaba sus conexiones a la base de datos. Se corrigió liberando la conexión '
          'antes de procesar las consecuencias de cada entrega, y la misma simulación terminó sin fallas.'),
    ('p', 'Con seis lecciones, la correlación entre el nivel calculado y la habilidad oculta fue de 0,46 y el sesgo de −0,15. '
          'Con doce lecciones y tres semillas distintas, la correlación fue de 0,32, 0,48 y 0,39, con un error medio de 0,17 '
          'a 0,20. Es decir, el nivel ordena de forma moderada a los estudiantes y tiende a ser conservador: no sobrestima lo que '
          'saben. Las clases con «recomendar» y con «informar» avanzaron casi las mismas lecciones (9,7 frente a 9,5, en promedio).'),

    ('h1', 'VI. DISCUSIÓN'),
    ('p', 'Los resultados indican que STIRE es estable y comprensible: las diez personas completaron el recorrido, nueve de ellas '
          'sin experiencia en programación, y el servidor soportó un curso de 100 estudiantes sin errores internos. Las mejoras '
          'guiadas por las listas de chequeo elevaron su cumplimiento de 62,5 % a 100 % en la interfaz y de 58,3 % a 95,8 % en los tutores.'),
    ('p', 'Cada nivel de evaluación encontró cosas que los demás no veían: la observación con personas nuevas mostró cómo '
          'recorren el sistema; la simulación halló el agotamiento de '
          'conexiones que la batería de estrés no cubría, y la prueba de estrés ubicó el límite del juez. Esta '
          'complementariedad es el aporte metodológico principal.'),
    ('p', 'En cuanto al modelo de competencias, una ecuación simple y transparente logra una correlación moderada con '
          'habilidad simulada y un sesgo conservador. Dar más peso a los intentos recientes es una mejora natural, porque hoy '
          'todos los intentos pesan igual.'),
    ('p', 'Estos resultados deben leerse como evidencia exploratoria de viabilidad y usabilidad. La muestra de observación es '
          'pequeña; la inspección la hizo el equipo que desarrolló el sistema; el componente de competencias '
          'se probó en simulación; la prueba de estrés se hizo en un solo equipo portátil; y no se midió el aprendizaje.'),

    ('h1', 'VII. CONCLUSIONES Y TRABAJO FUTURO'),
    ('p', 'STIRE muestra que es viable reunir en un solo sistema la calificación automática, un tutor conversacional que no '
          'entrega soluciones, los repasos espaciados y un modelo de competencias configurable por el docente, y mantenerlo '
          'estable con un curso completo. Los usuarios principiantes completaron el recorrido y valoraron sus ejemplos '
          'cotidianos, su lección en audio y sus ejercicios interactivos.'),
    ('p', 'Como trabajo futuro se propone: (1) una prueba piloto con estudiantes reales de un curso durante 2027-1, con '
          'un cuestionario de usabilidad para todos y una prueba corta del docente que permita validar el nivel por competencia y medir el '
          'aprendizaje; (2) repetir la prueba de estrés en un equipo como el del servidor real; y (3) dar más peso a los intentos '
          'recientes en la ecuación de competencias.'),
]
