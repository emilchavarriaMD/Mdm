"""HEA (y plan) fijos para pacientes pediátricos, sin importar el diagnóstico.

- Menores de 1 año («lactante»): HEA de control de niño sano, sin síntomas. El plan sale de los diagnósticos.
- De 1 a 9 años (niñas y niños) y niños varones de 1 a 13 años («desparasitar»): HEA y plan de desparasitante y
  multivitaminas. La primera redacción es la frase original de Emil.
  Ambos grupos llevan en APS el diagnóstico «Examen de salud de rutina del niño» [QA00.1].
- Adolescentes (mujeres de 11 a 18 años, varones de 14 a 18): diagnóstico APS «Adolescencia» [XT7M]; las mujeres además
  llevan SSR (marcada sola) con «Dismenorrea» [GA34.3] y «Menstruación excesiva con ciclo irregular» [GA22].
  La HEA sale del banco con esos diagnósticos (Adolescencia = revisión general sin síntomas; services/hea_curadas.py).
Hay varias redacciones de cada texto; «Otra versión» elige otra. Diagnósticos verificados contra la lista de
ActivityInfo (activos, APS 260 / SSR 105) el 14/12/2026.
"""
import random

from services.hea_banco import _edad_anios

EDAD_LACTANTE = 1      # menores de 1 año: control de niño sano
EDAD_TODOS = 10        # niñas y niños: menores de 10 años
EDAD_VARONES = 14      # niños (sexo H): menores de 14 años (desde los 14 son adolescentes)
ADOL_MUJER = (11, 19)  # adolescencia: mujeres de 11 a 18 años
ADOL_VARON = (14, 19)  # adolescencia: varones de 14 a 18 años

LACTANTE = "lactante"
DESPARASITAR = "desparasitar"


def tipo(sexo, edad, unidad="años"):
    """LACTANTE, DESPARASITAR o None (sexo: H hombre, M mujer, como en el ATA)."""
    anios = _edad_anios(edad, unidad)
    if anios is None:
        return None
    if anios < EDAD_LACTANTE:
        return LACTANTE
    if anios < EDAD_TODOS or ((sexo or "").upper() == "H" and anios < EDAD_VARONES):
        return DESPARASITAR
    return None


def adolescente(sexo, edad, unidad="años") -> bool:
    anios = _edad_anios(edad, unidad)
    s = (sexo or "").upper()
    rango = {"M": ADOL_MUJER, "H": ADOL_VARON}.get(s)
    return bool(rango) and anios is not None and rango[0] <= anios < rango[1]


DX_NINO_SANO = {"abrev": "Niño sano", "descripcion": "Examen de salud de rutina del niño", "cie11": "QA00.1"}
DX_ADOLESCENCIA = {"abrev": "Adolescencia", "descripcion": "Adolescencia", "cie11": "XT7M"}
DX_SSR_ADOLESCENTE = [{"abrev": "", "descripcion": "Dismenorrea", "cie11": "GA34.3"},
                      {"abrev": "", "descripcion": "Menstruación excesiva con ciclo irregular", "cie11": "GA22"}]
_SSR_VACIO = {"abrev": "", "descripcion": "", "cie11": ""}


def diagnosticos(sexo, edad, unidad="años"):
    """(dx de APS, dx de SSR, marcar SSR) que reemplazan a los del ATA, o None si el paciente no entra en ninguna regla."""
    if tipo(sexo, edad, unidad) in (LACTANTE, DESPARASITAR):
        return [dict(DX_NINO_SANO)], [dict(_SSR_VACIO)], False
    if adolescente(sexo, edad, unidad):
        if (sexo or "").upper() == "M":
            return [dict(DX_ADOLESCENCIA)], [dict(d) for d in DX_SSR_ADOLESCENTE], True
        return [dict(DX_ADOLESCENCIA)], [dict(_SSR_VACIO)], False
    return None


def aplica(sexo, edad, unidad="años") -> bool:
    """True si lleva HEA y plan de desparasitante y multivitaminas (no incluye a los menores de 1 año)."""
    return tipo(sexo, edad, unidad) == DESPARASITAR


def _o(sexo, masc, fem, ambos=None):
    """Concordancia según el sexo; sin sexo, «ambos» (por defecto «masc/a»: «acompañado/a»)."""
    s = (sexo or "").upper()
    return masc if s == "H" else fem if s == "M" else (ambos or f"{masc}/{fem[-1]}")


def versiones_hea_lactante(sexo):
    llevado = _o(sexo, "llevado", "llevada")
    traido = _o(sexo, "traído", "traída")
    lact = _o(sexo, "Lactante masculino", "Lactante femenina", "Lactante")
    asint = _o(sexo, "asintomático", "asintomática")
    hijo = _o(sexo, "su hijo", "su hija")
    return [
        f"Lactante {llevado} por su madre a control de niño sano. Madre refiere que no presenta ningún síntoma.",
        f"{lact} {llevado} por su madre a control de niño sano; se encuentra {asint}, sin problemas referidos.",
        f"Lactante {traido} por su madre a control de niño sano. Madre niega síntomas o problemas de salud actuales.",
        f"Madre lleva a {hijo} a control de niño sano. Refiere que se encuentra bien, sin síntomas.",
        f"Lactante {llevado} por su madre a control de niño sano. Madre no refiere síntomas ni molestias.",
        f"Lactante acude con su madre a control de niño sano; madre refiere que se encuentra {asint} y sin problemas.",
        f"{lact} {traido} por su madre a control de niño sano. Sin síntomas referidos por la madre.",
        f"Lactante {llevado} por su madre a control de niño sano. Madre refiere que se alimenta bien y no presenta síntomas.",
        f"Madre acude con {hijo} a control de niño sano; niega fiebre, tos, diarrea, vómitos u otros síntomas.",
        f"Lactante {llevado} por su madre a control de niño sano. Madre refiere que no tiene ningún problema de salud.",
        f"Lactante {traido} a control de niño sano por su madre, quien refiere que se encuentra {asint}.",
        f"Lactante {llevado} por su madre a control de niño sano. Madre niega síntomas; refiere buen estado general.",
    ]


def versiones_hea(sexo, cual=DESPARASITAR):
    if cual == LACTANTE:
        return versiones_hea_lactante(sexo)
    acomp = _o(sexo, "acompañado", "acompañada")
    el = _o(sexo, "el menor", "la menor", "el/la menor")
    hijo = _o(sexo, "su hijo", "su hija")
    return [
        "Menor se presenta con su madre ya que desea desparasitante y multivitaminas.",
        f"Menor se presenta {acomp} de su madre, quien desea desparasitante y multivitaminas.",
        f"Menor acude a consulta con su madre, quien solicita desparasitante y multivitaminas para {el}.",
        f"Menor se presenta con su madre, quien refiere que desea desparasitante y multivitaminas para {hijo}.",
        "Menor acude con su madre a consulta ya que desea desparasitante y multivitaminas.",
        f"Menor es {_o(sexo, 'traído', 'traída')} a consulta por su madre, quien desea desparasitante y multivitaminas.",
        "Menor se presenta con su madre a la brigada ya que desea recibir desparasitante y multivitaminas.",
        f"Madre acude con {hijo} a consulta ya que desea desparasitante y multivitaminas para {el}.",
        "Menor se presenta con su madre, quien solicita desparasitante y multivitaminas.",
        f"Menor acude {acomp} de su madre, quien desea que se le brinde desparasitante y multivitaminas.",
        "Menor se presenta con su madre a consulta con el deseo de recibir desparasitante y multivitaminas.",
        f"Madre trae a {hijo} a consulta ya que desea desparasitante y multivitaminas.",
    ]


def versiones_plan(sexo):
    el = _o(sexo, "al menor", "a la menor", "al/a la menor")
    return [
        "Se entrega desparasitante y multivitaminas.",
        f"Se entrega desparasitante y multivitaminas {el}.",
        "Se brinda desparasitante y multivitaminas según lo solicitado por la madre.",
        f"Se administra desparasitante y se entregan multivitaminas {el}.",
        "Se entrega desparasitante y multivitaminas a la madre, con indicaciones de uso.",
        "Se indica desparasitante y multivitaminas.",
        f"Se brinda desparasitante y multivitaminas {el}; se explica a la madre cómo darlos.",
        "Se entregan desparasitante y multivitaminas; se orienta a la madre sobre su administración.",
    ]


def _elegir(opciones, actual, rng):
    """Una redacción al azar distinta de la que ya está (si hay otra)."""
    actual = (actual or "").strip()
    otras = [o for o in opciones if o != actual] or opciones
    return (rng or random).choice(otras)


def hea(sexo, actual="", rng=None, primera=False, cual=DESPARASITAR):
    ops = versiones_hea(sexo, cual)
    return ops[0] if primera else _elegir(ops, actual, rng)


def plan(sexo, actual="", rng=None):
    return _elegir(versiones_plan(sexo), actual, rng)


AVISOS = {
    DESPARASITAR: "HEA y plan de desparasitación y multivitaminas (niñas y niños de 1 a 9 años; "
                  "niños varones de 1 a 13). Se pueden editar a mano.",
    LACTANTE: "HEA de control de niño sano (menor de 1 año). Se puede editar a mano.",
}
