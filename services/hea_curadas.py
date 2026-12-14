"""HEA revisadas a mano (25 versiones cada una) para los diagnósticos que se enlazan solos por edad y sexo
(services/pediatria.py). Reemplazan las del banco generado, que tenía frases rotas al pegarse después de
«…de edad, que presenta » («que presenta Motivo de consulta: …», «que presenta se trata de …») y, en Adolescencia,
solo historias de acné.

Cada versión empieza como frase nominal o con «acude/refiere» (entonces la cabecera dice «…de edad, que acude …»).
Sin concordancia de género: el banco es el mismo para hombres y mujeres.
Revisadas el 14/12/2026; sin revisión clínica formal.
"""

# 288 · Examen de salud de rutina del niño [QA00.1] — control de niño sano, sin síntomas
NINO_SANO = [
    "acude con su madre a control de niño sano. La madre refiere que no presenta ningún síntoma.",
    "acude a control de niño sano en compañía de su madre; se encuentra sin síntomas y con buen apetito.",
    "acude a control de crecimiento y desarrollo. La madre niega síntomas o problemas de salud actuales.",
    "acude con su madre a valoración de salud de rutina, sin molestias. Niega fiebre, tos o diarrea.",
    "acude a control de niño sano. La madre refiere que come bien, duerme bien y no ha enfermado recientemente.",
    "acude a control de salud con su madre, sin síntomas. Niega fiebre, vómitos o rechazo de alimentos.",
    "acude a control de niño sano. La madre refiere buen estado general y actividad normal para su edad.",
    "acude con su madre para control de peso y talla. La madre no refiere síntomas ni molestias.",
    "acude a valoración de rutina de niño sano; la madre refiere que se encuentra bien, sin problemas de salud.",
    "acude a control de crecimiento y desarrollo con su madre. Sin síntomas referidos. Niega fiebre o diarrea.",
    "acude a control de niño sano. La madre refiere buena alimentación y niega síntomas.",
    "acude con su madre a control de salud de rutina. Niega fiebre, tos, diarrea o vómitos.",
    "acude a control de niño sano sin molestias. La madre refiere desarrollo acorde a su edad.",
    "acude a revisión de rutina con su madre, quien refiere que no tiene ningún problema de salud.",
    "acude a control de niño sano. La madre refiere que no ha presentado fiebre ni otros síntomas.",
    "acude con su madre a control de crecimiento y desarrollo; se encuentra sin síntomas y con buen estado general.",
    "acude a control de salud de rutina. La madre niega fiebre, tos, diarrea o rechazo de alimentos.",
    "acude a control de niño sano en compañía de su madre. No refiere síntomas ni molestias actuales.",
    "acude a valoración de salud con su madre. La madre refiere que juega, come y duerme bien.",
    "acude a control de niño sano. Sin síntomas; la madre refiere que no ha enfermado recientemente.",
    "acude a control de crecimiento y desarrollo. La madre refiere buen apetito y niega molestias.",
    "acude con su madre a control de rutina, sin síntomas. Niega vómitos, diarrea o fiebre.",
    "acude a control de niño sano. La madre refiere que se encuentra bien y no presenta ningún problema.",
    "acude a revisión de niño sano con su madre; niega síntomas respiratorios o digestivos.",
    "acude a control de salud de rutina con su madre. Buen estado general referido, sin síntomas.",
]

# 305 · Adolescencia [XT7M] — revisión general, sin síntomas
ADOLESCENCIA = [
    "acude a revisión general. Refiere que no presenta ningún síntoma.",
    "acude a consulta para revisión general; se encuentra sin síntomas y sin molestias referidas.",
    "acude a revisión general de salud. Niega síntomas o problemas de salud actuales.",
    "acude a control de salud general. Refiere sentirse bien y niega molestias.",
    "acude a revisión general sin síntomas. Niega fiebre, dolor u otras molestias.",
    "acude en compañía de su madre a revisión general. Niega síntomas.",
    "acude para chequeo general de salud. No refiere síntomas ni molestias.",
    "acude a revisión médica general; niega síntomas al momento de la consulta.",
    "acude a revisión general por prevención. Refiere encontrarse bien, sin síntomas.",
    "acude a consulta de control general. Sin síntomas ni quejas de salud.",
    "acude a revisión general. Niega fiebre, tos, dolor u otros síntomas.",
    "acude para evaluación general de salud. No presenta molestias actuales.",
    "acude a chequeo general; refiere sentirse bien y sin síntomas.",
    "acude a revisión general de rutina. Niega problemas de salud recientes.",
    "acude en compañía de su madre para revisión general. La madre refiere que no presenta síntomas.",
    "acude a consulta para control de salud general; niega síntomas.",
    "acude a revisión general. Refiere buen estado de salud y niega molestias.",
    "acude a control general de salud, sin síntomas referidos.",
    "acude a chequeo médico general. No refiere ningún problema de salud.",
    "acude a revisión general; se encuentra sin molestias ni quejas.",
    "acude a consulta para revisión general. Niega fiebre, cefalea, dolor abdominal u otras molestias.",
    "acude a evaluación general de rutina. Refiere sentirse bien.",
    "acude a revisión general por control; niega síntomas o molestias actuales.",
    "acude a revisión general de salud. Sin síntomas ni problemas referidos.",
    "acude a control general. Refiere encontrarse bien de salud, sin síntomas.",
]

# 1007 · Dismenorrea [GA34.3]
DISMENORREA = [
    "dolor en hipogastrio tipo cólico al inicio de la menstruación, de 2 meses de evolución, acompañado de mareo. Niega flujo vaginal anormal o fiebre.",
    "cuadro de 1 mes de evolución caracterizado por dolor pélvico intenso durante los primeros días de la regla, con náuseas. Refiere que ha faltado a sus actividades por el dolor. Niega fiebre o sangrado entre menstruaciones.",
    "cólicos menstruales que le impiden realizar sus actividades, desde hace 1 año y de inicio progresivo, asociados a fatiga. Refiere antecedente familiar de dismenorrea. Niega flujo vaginal anormal o fiebre.",
    "dolor hipogástrico irradiado a región lumbar y muslos durante la menstruación, de 3 meses de evolución. Tomó acetaminofén sin mejoría. Niega flujo vaginal anormal o fiebre.",
    "dolor en hipogastrio tipo cólico al inicio de la menstruación, de 1 mes de evolución, con lumbalgia. Refiere que el dolor se repite en cada ciclo. Niega flujo vaginal anormal.",
    "historia de dolor pélvico intenso durante los primeros días de la regla, que inició hace 6 meses, con diarrea. Tomó acetaminofén sin mejoría. Niega fiebre o retraso menstrual.",
    "cólicos menstruales que le impiden realizar sus actividades, desde hace 1 año; refiere además vómitos y mareo. Niega fiebre o flujo vaginal anormal.",
    "cuadro clínico de 2 meses de evolución con dolor hipogástrico irradiado a región lumbar durante la menstruación, con náuseas. Niega fiebre o flujo vaginal anormal.",
    "dolor en hipogastrio tipo cólico al inicio de la menstruación, de inicio progresivo hace 1 mes, que se acompaña de cefalea. Refiere que el dolor se repite en cada ciclo. Niega fiebre.",
    "dolor pélvico intenso durante los primeros días de la regla, de 6 meses de evolución, acompañado de lumbalgia. Refiere menarquía temprana. Niega fiebre o sangrado entre menstruaciones.",
    "cuadro de 3 meses de evolución caracterizado por cólicos menstruales que le impiden realizar sus actividades, con náuseas y fatiga. Refiere que ha faltado a sus actividades por el dolor. Niega fiebre.",
    "dolor en hipogastrio tipo cólico al inicio de la menstruación, de 1 año de evolución, sin cambios desde su inicio. Tomó hierbas medicinales sin alivio. Niega fiebre.",
    "cólicos menstruales que le impiden realizar sus actividades, desde hace 1 mes, asociados a cefalea. Se automedicó con ibuprofeno con alivio parcial. Niega fiebre o flujo vaginal anormal.",
    "dolor hipogástrico irradiado a región lumbar y muslos durante la menstruación, de 1 año de evolución, de curso intermitente. Utiliza compresas calientes con alivio leve. Niega flujo vaginal anormal o fiebre.",
    "historia de dolor pélvico intenso durante los primeros días de la regla, que inició hace 2 meses, con mareo. Utiliza compresas calientes con alivio leve. Niega sangrado entre menstruaciones o retraso menstrual.",
    "dolor en hipogastrio tipo cólico al inicio de la menstruación, de inicio súbito hace 1 mes, que se acompaña de fatiga. Niega flujo vaginal anormal o fiebre.",
    "dolor pélvico intenso durante los primeros días de la regla, que lleva 6 meses de evolución y se acompaña de distensión abdominal. Niega retraso menstrual o fiebre.",
    "dolor en hipogastrio tipo cólico al inicio de la menstruación, de 2 meses de evolución, asociado a lumbalgia y náuseas. Refiere ciclos menstruales regulares. Niega flujo vaginal anormal o fiebre.",
    "refiere que desde hace 3 meses tiene dolor pélvico intenso durante los primeros días de la regla, con náuseas. Refiere que ha faltado a sus actividades por el dolor. Niega retraso menstrual o fiebre.",
    "cuadro de 6 meses de evolución caracterizado por dolor pélvico intenso durante los primeros días de la regla, con cefalea. Se automedicó con ibuprofeno con alivio parcial. Niega fiebre o sangrado entre menstruaciones.",
    "cólicos menstruales que le impiden realizar sus actividades, desde hace 6 meses, asociados a fatiga y cefalea. Niega flujo vaginal anormal o fiebre.",
    "dolor hipogástrico irradiado a región lumbar durante la menstruación, de 1 mes de evolución, con náuseas. Refiere que ha faltado a sus actividades por el dolor. Niega fiebre.",
    "historia de 1 año de dolor en hipogastrio tipo cólico al inicio de la menstruación. Tomó acetaminofén sin mejoría. Niega fiebre o flujo vaginal anormal.",
    "acude por cólicos menstruales que le impiden realizar sus actividades, desde hace 2 meses; también presenta vómitos. Niega fiebre.",
    "dolor en hipogastrio tipo cólico al inicio de la menstruación, de inicio gradual hace 1 año, que se acompaña de diarrea. Refiere ciclos menstruales regulares. Niega fiebre o flujo vaginal anormal.",
]

# 85 · Menstruación excesiva con ciclo irregular [GA22]
MENSTRUACION_IRREGULAR = [
    "ciclos menstruales irregulares con sangrado abundante, de 3 meses de evolución, acompañados de fatiga. Niega fiebre o dolor abdominal intenso.",
    "cuadro de 2 meses de evolución caracterizado por sangrado menstrual abundante e irregular, con fatiga. Niega fiebre, dolor abdominal intenso o embarazo conocido.",
    "ciclos menstruales irregulares con sangrado profuso, desde hace 3 meses y de inicio insidioso, asociados a palidez. Niega dolor abdominal intenso o fiebre.",
    "menstruaciones irregulares, abundantes y con coágulos, de 6 meses de evolución, con mareo. Niega sangrado entre ciclos o fiebre.",
    "sangrado menstrual abundante e irregular, de 2 meses de evolución, con mareo y fatiga. Refiere uso de más de 6 compresas al día. Niega fiebre o embarazo conocido.",
    "historia de ciclos menstruales irregulares con sangrado abundante, que inició hace 1 mes, con fatiga. No ha recibido tratamiento. Niega embarazo conocido o fiebre.",
    "sangrado menstrual abundante e irregular, desde hace 4 meses; refiere además dismenorrea. Niega embarazo conocido, dolor abdominal intenso o fiebre.",
    "cuadro clínico de 1 mes de evolución con ciclos menstruales irregulares con sangrado profuso y mareo. Refiere ciclos irregulares desde hace meses. Niega dolor abdominal intenso o fiebre.",
    "menstruaciones irregulares de más de 8 días con uso de múltiples compresas, de inicio progresivo hace 6 meses. Niega dolor abdominal intenso o fiebre.",
    "sangrado menstrual abundante e irregular, de 2 meses de evolución, acompañado de cefalea. Niega fiebre, dolor abdominal intenso o pérdida de peso.",
    "cuadro de 1 mes de evolución caracterizado por ciclos irregulares con menstruaciones abundantes y coágulos. Niega sangrado entre ciclos o embarazo conocido.",
    "sangrado menstrual abundante e irregular, desde hace 2 meses y de inicio gradual, asociado a palidez y mareo. Niega fiebre o dolor abdominal intenso.",
    "ciclos menstruales irregulares con sangrado profuso, de 2 meses de evolución, con mejoría parcial. Niega embarazo conocido, fiebre o dolor abdominal intenso.",
    "ciclos menstruales irregulares desde hace 1 año, con sangrado abundante de más de 8 días y dismenorrea. Niega fiebre o dolor abdominal intenso.",
    "sangrado menstrual abundante e irregular, de 3 meses de evolución. Niega pérdida de peso, dolor abdominal intenso o fiebre.",
    "menstruaciones irregulares y abundantes, desde hace 3 meses y de inicio insidioso, con coágulos. Niega embarazo conocido o fiebre.",
    "historia de sangrado menstrual abundante e irregular, que inició hace 2 meses, con mareo y palidez. No ha recibido tratamiento. Niega embarazo conocido o fiebre.",
    "ciclos menstruales irregulares con sangrado profuso, de curso progresivo, desde hace 1 mes. Niega embarazo conocido o fiebre.",
    "cuadro clínico de 6 meses de evolución con ciclos irregulares y menstruaciones abundantes de más de 8 días, con palidez. Niega fiebre o sangrado entre ciclos.",
    "cuadro de 4 meses de evolución que inicia con sangrado menstrual abundante e irregular, con posterior aparición de dismenorrea y mareo. Niega embarazo conocido o dolor abdominal intenso.",
    "refiere que desde hace 1 año tiene ciclos menstruales irregulares con sangrado abundante, con fatiga y cefalea. Niega fiebre o embarazo conocido.",
    "historia de 4 meses de sangrado menstrual abundante e irregular, acompañada de dismenorrea. Refiere uso de más de 6 compresas al día. Niega dolor abdominal intenso.",
    "ciclos menstruales irregulares con sangrado profuso, de 6 meses de evolución, acompañados de dismenorrea. Tomó hierro de forma irregular. Niega embarazo conocido o fiebre.",
    "sangrado menstrual abundante e irregular, de 1 mes de evolución, con dolor pélvico. Refiere ciclos irregulares desde hace meses. Niega fiebre o embarazo conocido.",
    "acude por ciclos menstruales irregulares con sangrado abundante, desde hace 2 meses; también presenta mareo y coágulos. Niega fiebre o dolor abdominal intenso.",
]

CURADAS = {288: NINO_SANO, 305: ADOLESCENCIA, 1007: DISMENORREA, 85: MENSTRUACION_IRREGULAR}
# Adolescencia pasa a ser «motivo de contacto» (como el control de niño sano): con otros diagnósticos se agrega
# como «Además, acude a revisión general.»
CAMBIOS = {305: dict(k="X", t="acude a revisión general")}
