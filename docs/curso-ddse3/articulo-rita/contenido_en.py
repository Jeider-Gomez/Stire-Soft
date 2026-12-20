# English version of the article. Every figure comes from docs/calidad/ and the repository (same as contenido_es.py).
TITULO = 'STIRE: An Intelligent Tutor with Spaced Repetition and Competencies for Learning to Program'
AUTORES = 'Jeider Jair Gómez Oviedo, José Esteban López Hoyos, Julio César Galvis Vásquez, Jorge Iván Cervantes García, Pedro Gabriel Romero Mendivil, and Raúl Emiro Toscano Miranda'
AFILIACION = ('Licenciatura en Informática (Bachelor’s Program in Computer Science Education), Faculty of Education and Human Sciences, Universidad de Córdoba, Montería, Colombia\n'
              'jgomezoviedo15@correo.unicordoba.edu.co · jlopezhoyos03@correo.unicordoba.edu.co · jgalvisvasquez72@correo.unicordoba.edu.co\n'
              'jcervantesgarcia23@correo.unicordoba.edu.co · promeromendivil65@correo.unicordoba.edu.co · rtoscano@correo.unicordoba.edu.co')
ET_RESUMEN = 'Abstract—'
ET_CLAVES = 'Index Terms—'
ET_FIG, ET_TAB = 'Fig.', 'TABLE'
NOTA_PIE = 'Manuscript in preparation. R. E. Toscano Miranda is a professor at Universidad de Córdoba, Montería, Colombia.'
ET_ACK, ET_REFS = 'Acknowledgment', 'References'
EQ_NIVEL, EQ_SESGO = 'Level', 'Bias'

RESUMEN = (
    'Learning to program requires constant practice and timely help when students make mistakes. '
    'This article presents STIRE, a web-based intelligent tutoring system for introductory university programming '
    'courses, and the results of its evaluation. STIRE integrates exercises graded automatically by an isolated judge, '
    'a conversational tutor based on a language model with a Socratic policy that guides with questions and hints '
    'without giving the solution, spaced reviews using an adaptation of the SM-2 algorithm, and a competency level '
    'configurable by the teacher. The system was developed between April and November 2026 and evaluated at four '
    'levels: checklists and a heuristic evaluation by the team, observation of 10 novice users, a stress test with up '
    'to 100 simultaneous students, and a simulation with virtual students. The checklists improved from 62.5% to 100% '
    '(interface) and from 58.3% to 95.8% (tutors), and the heuristic evaluation averaged 4.21 out of 5. The 10 users, '
    'nine of them with no programming experience, completed the path of registration, lesson, exercise, tutor, and '
    'reviews, and valued the everyday examples and the audio lessons. The server responded without internal errors '
    'with 100 simultaneous students, and the simulation allowed fixing a connection exhaustion before classroom use. '
    'The competency level correlated moderately with simulated skill (r from 0.32 to 0.48). The results show that the '
    'system is viable for a course and lay the groundwork for evaluating learning with a real group.')
CLAVES = ('competency-based learning, computer science education, intelligent tutoring systems, large language models, '
          'spaced repetition, usability')

CUERPO = [
    ('h1', 'I. INTRODUCTION'),
    ('p', 'Learning to program is one of the best-known barriers of the first year of computing degrees: each '
          'concept builds on the previous one, and students need to practice, make mistakes, and receive guidance at the '
          'right moment. In a course with dozens of students, the teacher cannot accompany every attempt, and exercises '
          'with automatic grading usually limit themselves to saying whether the answer is correct [@paiva22; @ihantola10].'),
    ('p', 'The literature offers three complementary ideas. The first is one-to-one tutoring: Bloom estimated that '
          'tutored students outperform those taught in groups by two standard deviations [@bloom84], and VanLehn '
          'found that tutoring systems that guide step by step approach the effectiveness of human tutoring [@vanlehn11]. '
          'A tutor must also balance help: giving all of it reduces deep learning, and giving none leads to abandonment '
          '[@koedinger07]. The second is distributed practice and active retrieval, which improve long-term '
          'retention [@cepeda06; @roediger06; @latimier21; @kang16]. The third is feedback that tells the student '
          'where they are going, how they are doing, and what comes next [@hattie07].'),
    ('p', 'Language models opened a fourth path: assistants that converse with the student. Experiences in real '
          'courses, such as CS50 [@liu24] and CodeAid [@kazemitabaar24], use them with pedagogical restrictions so that they do not '
          'hand out the solution, and a randomized trial of an artificial intelligence tutor designed with pedagogical '
          'principles reported greater learning than an active-learning class [@kestin25]. At the same time, '
          'it is recognized that these tools require careful design, especially for beginners [@becker23; @prather24; @denny24].'),
    ('p', 'However, most studies address only one of these ideas. This article presents STIRE '
          '(Sistema Tutor Inteligente con Repetición Espaciada, in English, Intelligent Tutoring System with Spaced Repetition), '
          'a web system that brings them together in a single application, and describes how it was evaluated before taking '
          'it to a classroom. Its contributions are:'),
    ('lista', [
        'the design and implementation of a system that integrates automatic grading, a Socratic conversational tutor, '
        'spaced reviews, and a competency level, with control in the hands of the teacher;',
        'a competency model with a single equation, transparent and configurable, designed so that the teacher can understand it;',
        'an evaluation at four complementary levels (inspection, user observation, load, and simulation) that can '
        'be repeated in other educational systems; and',
        'evidence of viability and usability with novice users, and of stability with a complete course.']),

    ('h1', 'II. RELATED WORK'),
    ('h2', 'A. Intelligent tutoring and student models'),
    ('p', 'Intelligent tutoring systems model what the student knows in order to decide what help to offer. The classic '
          'approach is knowledge tracing, which estimates with a probabilistic model whether the student has mastered each '
          'skill [@corbett95]. STIRE deliberately adopts a simpler alternative, an equation with weights by difficulty, '
          'so that the teacher can read, explain, and configure it.'),
    ('h2', 'B. Spaced repetition'),
    ('p', 'Reviewing at increasing intervals improves retention [@cepeda06; @latimier21; @kang16]. The SM-2 (SuperMemo 2) algorithm '
          '[@wozniak90], derived from work on the optimization of spacing [@wozniak94], adjusts the interval according to the '
          'performance in each review, and is the basis of STIRE.'),
    ('h2', 'C. Language-model assistants in programming'),
    ('p', 'Deployments in programming courses have been reported [@liu24; @kazemitabaar24], as well as semester-long studies in '
          'introductory courses [@lyu24] and analyses of their opportunities and risks for beginners '
          '[@becker23; @prather24; @denny24]. STIRE follows this line with an explicit policy: explain the '
          'concept first, check understanding with a question, and never give the solution.'),
    ('h2', 'D. Automatic code assessment'),
    ('p', 'Reviews of automatic assessment [@ihantola10; @paiva22] show that the systems rely on test cases and on isolated '
          'execution of the code, a practice already described for course environments [@malan13]. STIRE '
          'follows that approach and adds a plain-language explanation of the difference between the output obtained and the expected one.'),

    ('h1', 'III. THE STIRE SYSTEM'),
    ('h2', 'A. Development process'),
    ('p', 'STIRE was built between April and November 2026 with the MODESEC methodology for the design of educational software '
          'based on competencies [@caro09], in weekly iterations. The repository records 1,064 commits '
          'between April 27 and November 20, and versions 1.0.0 (October 2), 2.0.0 (October 17), and 2.4.0 '
          '(October 27); the interface was then redesigned for version 3. The system is deployed and running.'),
    ('h2', 'B. Architecture'),
    ('p', 'STIRE is a web application with a single-page client in Nuxt 3 and a NestJS server with a MariaDB '
          'database (Fig. 1). It has three roles: the student enters with the code of their class and goes through the lessons at their '
          'own pace; the teacher organizes the class into lessons with content and exercises; and the administrator manages the '
          'platform. Exercises are of four types: multiple choice, fill in, order the steps, and programming.'),
    ('fig', 'fig1_arquitectura_en.png', 'Architecture of STIRE: web client, server with its pedagogical modules, database, isolated judge, and language model.', 3.3),
    ('h2', 'C. Grading and isolated judge'),
    ('p', 'Programming exercises run in an isolated judge that compares the output with test cases and, when '
          'it does not match, explains the difference in plain language. For security and memory reasons, the judge runs at most '
          'three programs at a time; the others wait in a queue.'),
    ('h2', 'D. Socratic tutor'),
    ('p', 'The tutor uses a language model with an explicit pedagogical policy: it explains the concept first, asks a '
          'checking question, and does not give the solution of the exercise (Fig. 2). Help grows by levels only if the '
          'student keeps failing. Each student activates the tutor with their own access key to the model, which '
          'keeps the cost for the institution at zero.'),
    ('fig', 'fig2_celular.png', 'STIRE on a mobile phone (version 2.0, interface in Spanish): programming exercise (left) and Tutor that guides with a question without giving the solution (right).', 3.3),
    ('h2', 'E. Spaced reviews'),
    ('p', 'What has been learned returns in scheduled reviews using an adaptation of SM-2: the interval grows when the student '
          'answers correctly and resets when they fail (Table I).'),
    ('tabla', 'Review intervals in STIRE', ['Review result', 'Days until reviews 1 to 6'], [
        ['Correct on the first attempt', '1 · 3 · 8 · 20 · 50 · 60'],
        ['Correct after several attempts', '1 · 3 · 6 · 12 · 22 · 37'],
        ['Incorrect', 'Returns to 1 day']], [1.75, 1.7], None, True),
    ('h2', 'F. Competency level'),
    ('p', 'Each exercise is associated with one or more competencies and weighs according to its difficulty: 1 point if it is basic, 2 if it is '
          'intermediate, and 3 if it is advanced. The level of a competency is'),
    ('eqm', 'nivel', 1),
    ('p', 'where *L* is the number of points achieved and *P* the number of possible points. A student with no attempts starts at 0.5 and the level moves '
          'toward what their answers show. The teacher decides whether competencies are turned off, only reported, or also '
          'used to recommend the next exercise, which in that case works on the lowest competency without skipping '
          'levels. After two unsuccessful attempts, the system refers the student to the concept and to a simpler exercise instead of '
          'giving the answer. All teacher functions are optional.'),
    ('h2', 'G. Application course'),
    ('p', 'The system was instantiated with the course Fundamentos de Algoritmia (Fundamentals of Algorithmics): 12 lessons with their content, exercises, and '
          'competencies, loaded as data and graded by the real engine. That course was used in the observation, in the '
          'stress test, and in the simulation.'),

    ('h1', 'IV. EVALUATION METHOD'),
    ('h2', 'A. Design'),
    ('p', 'This is applied research in technological development with a formative evaluation of mixed approach: '
          'quantitative (tasks achieved, scores, and response times) and qualitative (what people say and '
          'do while using the system). The evaluation aims to assess the viability and usability of STIRE before '
          'taking it to a classroom; it does not measure learning. It was organized at four levels, each with a different question (Table II).'),
    ('tabla', 'Levels of evidence of the evaluation', ['Level', 'Question', 'Participants', 'Instrument'], [
        ['Inspection', 'What does someone who knows the system see?', '5 team members', 'Checklists; 34-item heuristic'],
        ['Observation', 'What does a new person do?', '10 users aged 18 to 24', 'Observation sheet with 8 tasks'],
        ['Load', 'Does it withstand a complete course?', '10 to 100 virtual students', 'Battery of 8 use cases'],
        ['Simulation', 'Does the level reflect skill?', '30 virtual students', 'Correlation and bias']],
     [0.78, 0.95, 0.8, 0.92], 'Note: the inspection was done by the same team that developed the system.', True),
    ('h2', 'B. Participants'),
    ('p', 'The inspection was carried out by the five team members, who also developed the system and acted as '
          'evaluators. For the observation, 10 people aged 18 to 24 (mean of 20.0) were selected, all adults '
          'because the STIRE registration requires it; the characteristic of interest was their previous programming experience: '
          'nine did not know how to program and one knew a little. The load tests and the simulation used virtual students.'),
    ('h2', 'C. Team inspection'),
    ('p', 'Two checklists were applied, one for the interface based on Pressman and Maxim [@pressman20] and another for intelligent '
          'tutors based on Caro Piñeres [@caro15], before and after incorporating improvements. In addition, the five team members '
          'rated the system with the course’s heuristic evaluation instrument, adapted to STIRE: 34 items grouped '
          'into 14 heuristics (visibility of system status, match with the real world, user control and freedom, consistency, '
          'error prevention and recovery, learning and autonomy, images and animation, attention, efficiency, help '
          'at the right moment, aesthetics, help and documentation, and data protection), plus five rows of general evaluation.'),
    ('p', 'Each evaluator worked independently, without seeing the ratings of the others, and took the place of '
          'a student who does not know how to program and, in the teacher tasks, of a teacher who does not know STIRE. Before rating, '
          'each completed two walkthroughs of about 20 minutes: as a student (joining a class, completing a full lesson, solving '
          'a programming exercise failing once on purpose, asking the Tutor, and reviewing their progress) and as a teacher '
          '(creating a topic, a lesson and exercises, asking the Assistant for exercises, and publishing an announcement). The review was done on '
          'a computer, with one pass on a mobile phone. Each item was rated from 1 to 5, with the rule of assigning the lowest score when in '
          'doubt; when there was a problem, its frequency (0 to 2) and impact (0 to 3) were recorded, and severity is their product.'),
    ('h2', 'D. User observation'),
    ('p', 'The observation was direct, non-participant, and think-aloud: a team member accompanied '
          'each person, watched their screen, and took notes without teaching or pointing. Each session lasted about 40 minutes and began with '
          'the explanation that the system, not the person, was being tested, that their identity would not appear (only a code), and '
          'that they could stop whenever they wished, and informed consent was obtained. The person then solved eight tasks (Table III) and answered three '
          'final questions: what was most confusing, what they liked, and whether they would use it to learn to program.'),
    ('tabla', 'Observation tasks', ['Task', 'Counted as achieved when…'], [
        ['T1. Create an account', 'Reaches their home page with the new account'],
        ['T2. Join the class', 'Sees the class on their home page'],
        ['T3. Read the first lesson', 'Reaches the end of the lesson'],
        ['T4. First exercise', 'Submits and the system accepts it'],
        ['T5. Programming exercise', 'Submits a solution that passes the cases'],
        ['T6. Ask the Tutor for help', 'Receives a Tutor response'],
        ['T7. Open “My progress”', 'Finds it and explains how they are doing'],
        ['T8. Find their reviews', 'Finds their reviews']],
     [1.35, 2.1], 'Note: tasks are read as written, without explaining how to solve them.', True),
    ('p', 'A help rule was applied: if the person went two minutes without progress, the observer asked “what are you '
          'looking for?”; if one more minute passed, the observer gave a single hint and the task was recorded as “with help.” Notes used seven '
          'codes (doubt, error, recovery, question, observer help, positive comment, and comment of frustration), '
          'and each problem was classified by severity from 1 to 3.'),
    ('h2', 'E. Stress test and simulation'),
    ('p', 'The stress test used a battery of eight real use cases per virtual student: logging in, viewing the profile and '
          'classes, the content, the progress, the next exercise, the competencies, answering a multiple-choice question, and '
          'programming (running the code twice and submitting). Each of the 100 test students, enrolled in the class of '
          'Fundamentos de Algoritmia, arrived with its own IP address, as in production, so that the per-person request '
          'limit would apply. There were four stages of 45 seconds with 10, 30, 60, and 100 students who entered '
          'staggered over the first 5 seconds, with pauses of 1 to 3 seconds between steps. Stages were measured with the '
          '95th percentile (p95) of response time. The test did not include the Tutor or the Assistant, which depend on the key '
          'of each person, and the scripts and raw data were left in the repository so the test can be repeated.'),
    ('p', 'The simulation used virtual students with a hidden skill per competency, which makes it possible to compare the level '
          'calculated by the system with the real skill, something impossible with people. A virtual teacher created two classes, one with '
          'competencies set to “recommend” and another to “inform,” with the same 15 student profiles in each. The '
          'correlation between the calculated level and the skill was measured, along with the mean bias:'),
    ('eqm', 'sesgo', 2),
    ('p', 'where *n*~i~ is the calculated level and *h*~i~ the real skill of student *i*, and *N* is the number of simulated students.'),
    ('h2', 'F. Procedure'),
    ('p', 'Between October 4 and 17, the team applied the checklists before and after incorporating improvements. '
          'Then, in early November, it carried out the heuristic evaluation. From November 13 to 20 it observed the 10 '
          'people, each in an individual session with the deployed version. On November 18 and 20, the '
          'stress test and the simulation were run with a test database.'),

    ('h1', 'V. RESULTS'),
    ('h2', 'A. Implementation'),
    ('p', 'The system was deployed and running with the functions in Table IV, organized by role. All '
          'teacher functions are optional and configurable, and no Assistant action is published without the teacher’s decision: '
          'the teacher can apply, review the changes, edit, or discard each draft. The platform is offered at no cost '
          'to the institution.'),
    ('tabla', 'Functions implemented by role', ['Role', 'Functions'], [
        ['Student', 'Lessons with text, video, and console; four exercise types; Socratic Tutor; spaced reviews; competency level; audio lessons; configurable theme, contrast, font, motion, and sound'],
        ['Teacher', 'Class summary; course content (topics and lessons, view as student); exercise creation; Assistant with drafts; class announcements; attendance; competencies off, informative, or recommending'],
        ['Administrator', 'Platform administration panel'],
        ['Platform', 'Automatic grading with an isolated judge; accessibility; registration for users aged 18 or older; help manual and guided tours']],
     [0.8, 2.65], None, True),
    ('h2', 'B. Team inspection'),
    ('p', 'The checklists showed the effect of the improvements: the interface checklist went from 20 of 32 points (62.5%) to 32 '
          '(100%) and the tutors checklist from 14 of 24 (58.3%) to 23 (95.8%). In the heuristic evaluation, 33 of the '
          '34 items were rated, with an average of 4.21 out of 5: 13 items scored 5, 15 scored 4, four scored 3, and one '
          'scored 2. General usability and educational potential scored 4.25 each, with the answers of four evaluators.'),
    ('p', 'Table V summarizes the average per heuristic. Consistency and standards, images and animation, help at the right '
          'moment, and aesthetics scored 5.00: evaluators found the same graphic line in both roles, predictable navigation, '
          'a helpful simulator and diagrams, and tours, glossary, help menu, and Tutor with context. Evaluators '
          'measured that screens respond in under 1.8 s and that the Tutor takes between 1.8 and 3.5 s, with '
          'a waiting notice. Two new people achieved the basics on their own in about eight minutes.'),
    ('tabla', 'Average rating per heuristic (1 to 5)', ['Heuristic', 'Items', 'Average'], [
        ['Consistency and standards', '3', '5.00'],
        ['Images and animation', '1', '5.00'],
        ['Help at the right moment', '1', '5.00'],
        ['Aesthetics and minimalist design', '3', '5.00'],
        ['Error prevention', '2', '4.50'],
        ['Efficiency', '3', '4.33'],
        ['Error recovery', '3', '4.33'],
        ['Visibility of system status', '3', '4.00'],
        ['User control and freedom', '2', '4.00'],
        ['Student attention', '1', '4.00'],
        ['Help and documentation', '3', '4.00'],
        ['Data protection', '2', '3.50'],
        ['Match with the real world', '3', '3.67'],
        ['Learning and autonomy', '3', '3.33']],
     [2.0, 0.6, 0.85], 'Note: 33 items rated; one item on user control and freedom was left unrated.', False),
    ('p', 'Findings were recorded with their severity (frequency times impact). Only two reached 4 or more: the consistency of '
          'the progress numbers across screens (4), which was recorded for correction, and the restriction of registration to '
          'users aged 18 or older (6), which corresponds to a design decision tied to the terms of the language-model '
          'provider.'),
    ('h2', 'C. End users'),
    ('p', 'Seven people used a computer and three a mobile phone. All ten completed the full path of registration, '
          'lesson, exercise, tutor, and reviews, eight of them with some specific hint from the observer. The most valued were '
          'the lessons with everyday examples, being able to listen to the lesson, the drag-and-drop exercises, and the '
          'tutor when it was active, which one person found useful. These results come from people with little or no '
          'previous programming experience: nine of the ten did not know how to program.'),
    ('h2', 'D. Stress test'),
    ('p', 'Across the four stages, 5,812 requests were made (402, 1,184, 1,834, and 2,392) at a rate of 7.7 to 34.8 per second. '
          'The server had no internal errors and no unanswered requests (Table VI and Fig. 3). The tool also counted as '
          'errors 34, 90, and 128 responses with status 400 to “start multiple choice,” produced by the limit of attempts per exercise '
          'when the same students repeated the exercise from one stage to the next; these are expected system responses and not failures.'),
    ('tabla', 'Response time by number of simultaneous students', ['Students', 'Requests/s', 'p95 overall (s)', 'p95 run code (s)', 'Server errors'], [
        ['10', '7.7', '0.2', '0.3', '0'],
        ['30', '22.0', '0.4', '0.7', '0'],
        ['60', '31.9', '3.7', '4.2', '0'],
        ['100', '34.8', '9.1', '9.9', '0']],
     [0.78, 0.58, 0.66, 0.74, 0.69], 'Note: p95 is the time under which 95% of requests responded. Stages of 45 s.', False),
    ('fig', 'fig3_estres_en.png', 'The p95 response time versus the number of simultaneous students.', 3.2),
    ('p', 'With 100 simultaneous students, half of the browsing requests responded in under 0.14 s and 95% in under '
          '0.37 s, including the next activity (Table VII). Submitting a programming exercise took 0.12 s at p95. Code '
          'execution was the point of highest demand: the judge runs at most three programs at a time, for security and '
          'memory reasons, and the others wait in a queue; with 100 students its p95 was 9.9 s, with no student left without '
          'a response. This limit can be adjusted according to the server memory.'),
    ('tabla', 'Response times per use case with 100 students (ms)', ['Use case', 'Requests', 'p50', 'p95'], [
        ['Log in', '100', '99', '124'],
        ['My classes', '208', '10', '46'],
        ['Class content', '208', '69', '134'],
        ['Progress board', '208', '41', '115'],
        ['Next exercise', '208', '131', '370'],
        ['Competencies', '208', '66', '213'],
        ['Submit multiple choice', '80', '136', '452'],
        ['Start programming exercise', '189', '73', '263'],
        ['Submit programming exercise', '189', '30', '120'],
        ['Run code', '378', '8,505', '9,947']],
     [1.55, 0.6, 0.6, 0.7], 'Note: p50 is the median; p95, the 95th percentile.', False),
    ('h2', 'E. Simulation'),
    ('p', 'The simulation with 30 students who submitted without pauses found a failure that the stress battery did not cover: with '
          'ten simultaneous submissions, the server exhausted its connections to the database. It was fixed by releasing the connection '
          'before processing the consequences of each submission, and the same simulation finished with no failures.'),
    ('p', 'With six lessons, the correlation between the calculated level and the hidden skill was 0.46 and the bias −0.15. '
          'With twelve lessons and three different seeds, the correlation was 0.32, 0.48, and 0.39, with a mean error of 0.17 '
          'to 0.20. That is, the level ranks students moderately well and tends to be conservative: it does not overestimate what '
          'they know. Classes with “recommend” and with “inform” advanced almost the same lessons (9.7 versus 9.5 on average).'),

    ('h1', 'VI. DISCUSSION'),
    ('p', 'The results indicate that STIRE is stable and understandable: all ten people completed the path, nine of them '
          'with no programming experience, and the server withstood a course of 100 students with no internal errors. The improvements '
          'guided by the checklists raised their compliance from 62.5% to 100% in the interface and from 58.3% to 95.8% in the tutors.'),
    ('p', 'Each evaluation level found things that the others did not see: observation with new people showed how '
          'they go through the system; the simulation found the exhaustion of '
          'connections that the stress battery did not cover, and the stress test located the limit of the judge. This '
          'complementarity is the main methodological contribution.'),
    ('p', 'Regarding the competency model, a simple and transparent equation achieves a moderate correlation with '
          'simulated skill and a conservative bias. Giving more weight to recent attempts is a natural improvement, because today '
          'all attempts weigh the same.'),
    ('p', 'These results should be read as exploratory evidence of viability and usability. The observation sample is '
          'small; the inspection was done by the team that developed the system; the competency component '
          'was tested in simulation; the stress test was run on a single laptop; and learning was not measured.'),

    ('h1', 'VII. CONCLUSIONS AND FUTURE WORK'),
    ('p', 'STIRE shows that it is viable to bring together in a single system automatic grading, a conversational tutor that does not '
          'give solutions, spaced reviews, and a competency model configurable by the teacher, and to keep it '
          'stable with a complete course. Novice users completed the path and valued its everyday '
          'examples, its audio lessons, and its interactive exercises.'),
    ('p', 'As future work, we propose: (1) a pilot with real students of a course during the first semester of 2027, with '
          'a usability questionnaire for all and a short teacher test to validate the competency level and measure '
          'learning; (2) repeating the stress test on a machine like the real server; and (3) giving more weight to recent attempts '
          'in the competency equation.'),
]
