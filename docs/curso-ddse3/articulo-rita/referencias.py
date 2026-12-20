# Referencias del artículo. Las que tienen DOI se arman con los datos de Crossref (generar.py);
# las demás se escriben a mano porque no tienen DOI. Todas se comprobaron contra su registro.
F, T = False, True
REFS = {
    'bloom84': {'doi': '10.3102/0013189X013006004'},
    'vanlehn11': {'doi': '10.1080/00461520.2011.611369'},
    'koedinger07': {'doi': '10.1007/s10648-007-9049-0'},
    'cepeda06': {'doi': '10.1037/0033-2909.132.3.354'},
    'roediger06': {'doi': '10.1111/j.1467-9280.2006.01693.x'},
    'latimier21': {'doi': '10.1007/s10648-020-09572-8'},
    'kang16': {'doi': '10.1177/2372732215624708'},
    'hattie07': {'doi': '10.3102/003465430298487'},
    'wozniak94': {'doi': '10.55782/ane-1994-1003'},
    'liu24': {'doi': '10.1145/3626252.3630938'},
    'kazemitabaar24': {'doi': '10.1145/3613904.3642773'},
    'becker23': {'doi': '10.1145/3545945.3569759'},
    'prather24': {'doi': '10.1145/3632620.3671116'},
    'denny24': {'doi': '10.1145/3624720'},
    'lyu24': {'doi': '10.1145/3657604.3662036'},
    'kestin25': {'doi': '10.1038/s41598-025-97652-6'},
    'paiva22': {'doi': '10.1145/3513140'},
    'ihantola10': {'doi': '10.1145/1930464.1930480'},
    'malan13': {'doi': '10.1145/2445196.2445242'},
    'corbett95': {'doi': '10.1007/BF01099821'},
    'nielsen94': {'doi': '10.1145/191666.191729'},
    'bangor08': {'doi': '10.1080/10447310802205776'},
    'caro09': {'doi': '10.18359/rcin.311'},
    'brooke96': {'manual': [
        ('J. Brooke, “SUS: A ‘quick and dirty’ usability scale,” in ', F),
        ('Usability Evaluation in Industry', T),
        (', P. W. Jordan, B. Thomas, B. A. Weerdmeester, and I. L. McClelland, Eds. London, U.K.: Taylor & Francis, 1996, pp. 189–194.', F)]},
    'pressman20': {'manual': [
        ('R. S. Pressman and B. R. Maxim, ', F),
        ('Software Engineering: A Practitioner’s Approach', T),
        (', 9th ed. New York, NY, USA: McGraw-Hill, 2020.', F)]},
    'caro15': {'manual': [
        ('M. F. Caro Piñeres, “Metamodel for personalized adaptation of pedagogical strategies using metacognition in intelligent tutoring systems,” Ph.D. dissertation, Universidad Nacional de Colombia, 2015. [Online]. Available: https://repositorio.unal.edu.co/handle/unal/55505', F)]},
    'wozniak90': {'manual': [
        ('P. A. Woźniak, “Optimization of learning,” M.S. thesis, Univ. Technol. Poznań, Poznań, Poland, 1990. [Online]. Available: https://www-v1.supermemo.com/archives1990-2015/english/ol/sm2', F)]},
}
