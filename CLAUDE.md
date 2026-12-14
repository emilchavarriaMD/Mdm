# Expedientes MdM — notas para Claude Code

Programa de escritorio (Windows) de Emil, médico en Honduras (Médicos del Mundo): carga hojas ATA (Excel ATA-2023 o escritas
a mano en la tabla), guarda los pacientes en SQLite y, por paciente, abre una ventana de revisión («Añadir registro») y
**llena (sin guardar)** el formulario de ActivityInfo con Chrome/Selenium. Emil crea la ficha a mano después de revisar.
Habla con Emil en español, sin rodeos; prefiere que se verifique antes de entregar.

Repositorio: https://github.com/emilchavarriaMD/Mdm (público, rama `main`). La carpeta `Desktop\MDM espedientes\Mdm-main`
es una copia descargada en ZIP: **no es un repo git**. Para hacer commits hay que clonar o `git init` + enlazar el remoto
(preguntar a Emil antes).

## Reglas que no se rompen
- **Nunca guardar nada en ActivityInfo**: ni «Guardar registro» ni «Guardar como borrador». `ai_fill.js` tiene
  `FORBIDDEN = /guardar|save|est[aá] hecho|cancelar/i`; no debilitarlo.
  Único clic permitido: «Está hecho» del subformulario APS (texto exacto), y solo si también se pide SSR
  (`PERMITIR_ESTA_HECHO_EN_APS` en `services/activityinfo.py`).
- Mantener el orden del formulario `https://www.activityinfo.org/app#form/cgagdtzm4cnphz5kmo/newRecord`
  (la ventana `ui/dialog_activityinfo.py` sigue ese mismo orden).
- Nunca escribir contraseñas ni credenciales; el usuario inicia sesión a mano en el Chrome que abre el programa.
- Nunca borrar de forma definitiva sin copia previa (borrar pacientes va a la «Papelera»; «Eliminar hoja» hace respaldo antes).
- **No subir a GitHub** `*.db`, `respaldos/`, `exportaciones/`, `ATA_*.xlsx`, `chrome_activityinfo/` ni exportaciones de
  ActivityInfo (datos de pacientes). El repo es público.
- Push solo cuando Emil lo pida. Commits con el trailer `Co-Authored-By` que indique la sesión.
- No reiniciar la app mientras haya un diálogo «Añadir registro» abierto, salvo que Emil lo pida.
- Nada clínico se inventa como «confirmado»: lo no medido queda vacío o *Pendiente*. Los textos (HEA, plan, examen, medicamentos)
  los generó Claude y **no tienen revisión clínica**; decirlo al tocar esos bancos.

## Arquitectura
Python 3.10+ · Tkinter · SQLite · openpyxl · reportlab · selenium. Sin servidor; todo local salvo ActivityInfo.

- `main.py`: comprueba Python/Tkinter, abre `Database(config.db_path())`, lanza `ui.app.App`.
- `config.py`: rutas. Datos en `%LOCALAPPDATA%\BrigadasMedicas` (Linux `~/.local/share/BrigadasMedicas`);
  la variable `BRIGADAS_DATA_DIR` lo cambia (las pruebas la usan con una carpeta temporal). Versión = archivo `VERSION`.
- `database.py`: esquema + migraciones. Tablas en uso: `ata_sheets`, `ata_rows` (pacientes del ATA, con `ai_datos` = registro
  revisado), `dx_map`, `settings`, `audit_log`. Tablas heredadas de la v1 (`patients`, `aps_visits`, `ssr_visits`…) siguen ahí.
- `backup.py` (respaldo al salir, cada 30 min y segunda carpeta opcional), `security.py` (contraseña PBKDF2).
- `ui/app.py`: barra lateral con 4 pantallas — `page_ata.py` (Cargar ATA), `page_pacientes.py` (lista, estados
  Pendiente/Llenado/Registrado, filtros, papelera, «Añadir registro»), `page_backup.py`, `page_settings.py`.
  `dialog_activityinfo.py` (~1200 líneas): la ventana de revisión; `med_picker.py`, `buscador.py`, `widgets.py`, `theme.py`.
- `services/ata.py`: importar/exportar Excel ATA, normalización (sexo H/M, estado civil S/C/UL/D/V, profesión AM/O, edad en
  una columna, comillas de ídem, fechas de 2 cifras, G/P/C/A/HV/HM).
- `services/activityinfo.py`: listas del formulario, `build_defaults(db, rec)` (valores propuestos), `defectos_ficha/ssr`,
  `vitales_defecto`, `payload`, y Selenium: Chrome con depuración en `127.0.0.1:9223` y perfil propio en
  `%LOCALAPPDATA%\BrigadasMedicas\chrome_activityinfo`. `fill_form` inyecta `services/ai_fill.js` (`window.__mdm.run`) y
  devuelve los campos que no pudo llenar. Corre en un hilo (`PacientesPage._worker` + `_poll`), uno a la vez.
- Generadores de texto: `hea.py` (+ `hea_banco.py`, `hea_pf.py`, `hea_pf_cache.py`), `plan_banco.py`, `examen_fisico.py`,
  `medicamentos.py`, catálogos `cie11_catalog.py` (APS, 260) y `cie11_ssr.py` (SSR, 105). `coherencia.py`: alertas
  sexo/edad/diagnóstico. `fill_log.py`: bitácora `bitacora_llenado.log`.
- **Archivos de datos generados (enormes, no editar a mano)**: `hea_data*.py`, `plan_data.py`, `plan_extra_data.py`,
  `plan_ssr_data.py`, `examen_variantes*.py`, `hea_pf_cache.py`. Se regeneran con `tools/`:
  `hea_gen.py` (fichas en `tools/hea_specs_*.py`), `plan_extra_build.py`, `plan_ssr_build.py`, `hea_pf_cache.py`.
  Si se cambia `hea_pf.py` sin regenerar la caché, el arranque tarda ~25 s.
- Código heredado sin uso en la interfaz actual: `services/visits.py`, `patients.py`, `brigades.py`, `clinical.py`, `stats.py`,
  `reports/` (solo los usan las pruebas de `test_all`). Tiene errores latentes conocidos; no extenderlo sin preguntar.

## Ejecutar y probar (Windows, este PC)
Python del PC: `py -3` (3.14.x). `python` apunta al alias de Microsoft Store y no sirve.
```
py -3 -m pip install -r requirements.txt          # falta reportlab en el Python global (test_all no carga sin él)
py -3 main.py                                     # usa la base real de %LOCALAPPDATA%: cuidado
py -3 -m unittest tests.test_ui tests.test_extras tests.test_ssr_catalogo tests.test_all    # ~25 s
py -3 -m unittest tests.test_hea                  # ~10 min, en segundo plano
py -3 -m unittest tests.test_ai_fill              # necesita Playwright; usa tests/mock_activityinfo.html
```
Las pruebas usan una carpeta temporal (`BRIGADAS_DATA_DIR`), nunca la base real. Las de interfaz se saltan sin pantalla.
El llenado real del formulario solo está probado contra la réplica `mock_activityinfo.html`.
`build.bat` crea `.venv`, corre pruebas y genera el .exe con PyInstaller (`BrigadasMedicas.spec`); `iniciar_MDm.bat` es el
arranque normal del usuario (crea `.venv` la primera vez; marca `.venv\listo.txt`).

## Detalles que muerden
- `widget.focus_get()` lanza `KeyError: 'popdown'` con un combo abierto: usar `str(w.tk.call("focus"))`.
- `VERSION` dice **2.6** pero el README documenta cambios 2.7–3.0: al subir versión, actualizar `VERSION` (lo muestra la barra
  lateral e `INSTALACION.md` lo usa para comprobar la actualización).
- Sexo en el ATA: siempre H/M; una «M» sola es mujer; solo en hojas con «F» y sin «H» se interpreta M/F (con aviso).
- Menores de 18: estado civil «No aplica», escolaridad «Ninguno», ocupación «No aplica», aunque el ATA diga otra cosa.
- HEA y plan de APS usan solo diagnósticos de APS; los de SSR solo los de SSR. El examen físico es común.
- Reglas por edad y sexo (`services/pediatria.py`); reemplazan los diagnósticos del ATA:
  - < 1 año: dx APS «Examen de salud de rutina del niño» [QA00.1]; HEA de control de niño sano (12 versiones);
    plan del banco.
  - Niñas y niños de 1 a 9 años y varones de 1 a 13: dx QA00.1; HEA y plan fijos («Menor se presenta con su madre ya
    que desea desparasitante y multivitaminas»).
  - Adolescentes (mujeres 11–18, varones 14–18): dx APS «Adolescencia» [XT7M]. Mujeres: SSR marcada sola con
    «Dismenorrea» [GA34.3] y «Menstruación excesiva con ciclo irregular» [GA22]. HEA y planes del banco.
  - Las HEA del banco de esos 4 diagnósticos (niño sano, Adolescencia = revisión general sin síntomas, Dismenorrea,
    GA22) son 25 versiones revisadas a mano en `services/hea_curadas.py`; reemplazan a las generadas al cargar.
  - Sin sexo en el ATA no se aplica la regla de adolescentes. Niña de 10 años: sin regla.
- Lo escrito a mano en la ventana (HEA, plan, vitales) no se pisa al regenerar.
- La copia vieja `Documentos\MDm` se mandó a la Papelera el 14/12/2026 (sus 2 Excel ATA y `CONTEXTO_PARA_CLAUDE.md`
  están en `Desktop\MDM espedientes\de_Documents_MDm`). El programa se corre desde esta carpeta.

## Formulario de ActivityInfo (leído el 14/12/2026)
- Esquema (solo lectura, con la sesión de Chrome): `GET /resources/form/<id>/schema`. Ficha `cgagdtzm4cnphz5kmo`,
  APS `cbm9un8m4cnphz5kmv`, SSR `ca3m4j9m4cnphz5kmr`.
- La lista de diagnósticos de APS y de SSR es el mismo formulario de referencia, filtrado por «Activo = Sí» y la columna
  APS/SSR: 260 activos en APS y 105 en SSR, iguales a `cie11_catalog.py` y `cie11_ssr.py`.
- SSR: «Número de diagnósticos» [1/2] es obligatorio; si el diagnóstico SSR es «Adolescencia» aparece además
  «Especificación Diagnostico SSR» (por eso a las adolescentes no se les pone Adolescencia en SSR).

## Pendientes conocidos (ver `docs/HISTORIAL_CONVERSACION.md`)
- Subir dos veces el mismo Excel duplica hoja y pacientes sin aviso.
- Restaurar una copia también restaura ajustes/contraseña y no rota `previa_restauracion_*`.
- Valores propuestos al azar o por defecto aparecen como «listo» aunque nadie los confirmó.
- Rendimiento: `list_records` trae `ai_datos` de todas las filas; el panel del diálogo se refresca cada 700 ms.
- «Municipio» no viene en el ATA nuevo: el «Lugar de atención» cae al establecimiento o a Configuración.
- Ofrecidos sin hacer: botón «Buscar actualización» (git pull), registro de tiempos de arranque, SSR transfronteriza siempre visible.
- Medicamentos/dosis sin revisión clínica (dudas: medroxiprogesterona 150 mg, clindamicina/clotrimazol 3 días, loperamida, prednisona).
