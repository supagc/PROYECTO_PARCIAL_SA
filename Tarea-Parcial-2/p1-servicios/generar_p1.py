"""P1 (Roberto) — Catálogo de servicios, dependencias y vista integrada de 4 capas.

Uso (desde Tarea-Parcial-2/):  python p1-servicios/generar_p1.py
- Llena las hojas «Servicios» y «Dependencias servicios» del libro maestro.
- Congela los ID SER-001…SER-018 y reemplaza los marcadores [SER-…] que dejó P4.
- Genera p1-servicios/vista-4-capas.dot (+ .png/.svg si existe Graphviz `dot`).
Es idempotente: se puede volver a correr cuando otros llenen sus hojas.
"""
import copy, re, shutil, subprocess, sys
from pathlib import Path
import openpyxl
from openpyxl.styles import Alignment
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(__file__).resolve().parent.parent
XLSX = ROOT / "SKMS_CMS_Holding_SRM.xlsx"
OUT = Path(__file__).resolve().parent

PT, DA, AP, NE = ("Plataforma tecnológica", "Arquitectura de datos",
                  "Arquitectura de aplicaciones", "Arquitectura de negocio")
ET, EN = "Empresa Tecnológica, S.A.", "Empresa de Negocio, S.A."
H24 = "24x7 (RNF-08); soporte L-V 08:00–17:00 UTC-6 [Supuesto] y guardia 24x7 en ventanas de eventos/subastas"
HLAB = "Plataforma 24x7; atención de solicitudes L-V 08:00–17:00 UTC-6 [Supuesto]"
CAN_T = "Herramienta ITSM de Empresa Tecnológica (mesa de servicio) · alertas de monitoreo [Supuesto]"
CAN_N = "Portal SRM › Ayuda · correo de la mesa de servicio · teléfono de guardia en eventos [Supuesto]"

# Marcador que usó P4 → ID congelado. Una fila por servicio (15 columnas de TablaSRM01).
SERVICIOS = [
 ("SER-DISP-SRM", "SER-001", PT, "Disponibilidad de la Plataforma SRM",
  "Portal SRM accesible y operativo en producción para usuarios internos y proveedores externos.",
  ET, f"{EN} y proveedores comerciales", "Dueño de servicio de plataforma — Operación Cloud/SRE (ET)", H24, "Crítica", CAN_T,
  "% de disponibilidad del portal (sondeo sintético)", "≥ 99,5 % mensual; ≥ 99,9 % durante ventanas de eventos y subastas",
  "Mensual 24x7; excluye mantenimientos programados fuera de eventos (RNF-20)", "Activo", "RNF-08, RNF-12, RNF-17, RNF-20"),
 ("SER-RESP-REST", "SER-002", PT, "Respaldo y restauración",
  "Datos y documentos del SRM recuperables ante falla o desastre dentro de RTO/RPO.",
  ET, EN, "Dueño de servicio de plataforma — Operación Cloud/SRE (ET)", "Respaldos automáticos 24x7; pruebas en ventana planificada", "Crítica", CAN_T,
  "RTO y RPO logrados en prueba de restauración; % de respaldos exitosos", "RTO ≤ 4 h · RPO ≤ 1 h · [100 %] respaldos diarios exitosos",
  "Diaria (respaldos) y semestral (prueba de restauración, RNF-10); DRP anual", "Activo", "RNF-09, RNF-10, RNF-02"),
 ("SER-NTP", "SER-003", PT, "Sincronización horaria (NTP)",
  "Reloj único del servidor en UTC-6 Guatemala para apertura y cierre estricto de eventos.",
  ET, f"{EN} (eventos y subastas)", "Dueño de servicio de plataforma — Infraestructura Cloud (ET)", "24x7", "Crítica", CAN_T,
  "Deriva del reloj de los nodos respecto de la fuente NTP", "[≤ 1 s] de deriva; 0 cierres fuera de hora T",
  "Continua, muestreo cada [5 min]", "Activo", "RNF-13, RF-04"),
 ("SER-SEG-SIEM", "SER-004", PT, "Monitoreo y bitácora de seguridad",
  "Bitácora de auditoría inalterable exportada al SIEM y alertas de seguridad atendidas.",
  ET, f"{EN} (auditoría, cumplimiento)", "Oficial de seguridad de TI (ET)", "24x7", "Alta", CAN_T,
  "% de eventos de auditoría exportados al SIEM y tiempo de exportación", "[100 %] de eventos exportados en ≤ [15 min]; retención ≥ 5 años",
  "Mensual", "Activo", "RNF-06, RNF-01, INT-07, RF-01.11"),
 ("SER-DAT-PROV", "SER-005", DA, "Datos maestros de proveedores",
  "Expediente único por proveedor con ID interno inmutable, NIT y estado de homologación confiables.",
  ET, f"{EN} (Compras)", "Gestor de datos maestros (ET) con custodio funcional de Compras (EN)", HLAB, "Alta", CAN_N,
  "% de proveedores activos con NIT validado y sin duplicados", "[≥ 99 %] validados; 0 duplicados por NIT",
  "Mensual", "Activo", "RF-02, INT-04, INT-08"),
 ("SER-DAT-CAT", "SER-006", DA, "Catálogo de categorías",
  "Jerarquía Familia > Subfamilia > Producto vigente para invitar proveedores y clasificar compras.",
  ET, f"{EN} (Compras, Bodega)", "Gestor de datos maestros (ET) con custodio funcional de Compras (EN)", HLAB, "Media", CAN_N,
  "% de productos en categoría hoja válida; tiempo de atención de nueva categoría", "100 % clasificados; ≤ [2 días hábiles] por solicitud",
  "Mensual", "Activo", "RF-03"),
 ("SER-DAT-DOC", "SER-007", DA, "Custodia documental e hilo documental",
  "Documentos versionados, cifrados e inmutables con hilo Producto→Cotización→OC→Contrato→Entrega→Factura.",
  ET, f"{EN} y proveedores comerciales", "Gestor de datos (ET)", "24x7 (RNF-08)", "Alta", CAN_N,
  "% de documentos con versión, hash e hilo completo; tiempo de recuperación", "100 % con hilo completo; recuperación P95 < 3 s (RNF-11)",
  "Mensual", "Activo", "RF-07, RF-02.5, RNF-02, RNF-06"),
 ("SER-DAT-BI", "SER-008", DA, "Reportería y exportación de datos a BI",
  "Reportes y datos del SRM disponibles en el almacén de datos sin afectar la operación transaccional.",
  ET, f"{EN} (Gerencia, Finanzas)", "Gestor de datos / BI (ET)", HLAB, "Media", CAN_N,
  "Frescura de la carga incremental y % de cargas exitosas", "Carga completada ≤ [1 h] tras el corte; [≥ 99 %] exitosas",
  "Diaria", "Activo", "RF-08, INT-06, RNF-15"),
 ("SER-APP-AUTH", "SER-009", AP, "Autenticación y acceso (SSO/MFA)",
  "Ingreso seguro con SSO (Entra ID/Google), MFA y roles RBAC para internos y proveedores.",
  ET, f"{EN} y proveedores comerciales", "Dueño de servicio de aplicaciones SRM (ET)", H24, "Crítica", CAN_N,
  "% de inicios de sesión exitosos y tiempo de autenticación", "Disponibilidad = SER-001; inicio de sesión P95 < 3 s (RNF-11)",
  "Mensual", "Activo", "RF-01, INT-01, INT-02, INT-03, RNF-05"),
 ("SER-REC-OFERTAS", "SER-010", AP, "Recepción de ofertas y subastas",
  "Ofertas y pujas recibidas con acuse y versión inmutable hasta la hora T de cierre. Agrupa RF-04 y RF-05: comparten servicio de eventos, broker y reloj NTP.",
  ET, f"{EN} (Compras) y proveedores comerciales", "Dueño de servicio de aplicaciones SRM (ET)", H24, "Crítica", CAN_N,
  "% de ofertas con acuse antes del cierre; ofertas aceptadas después de hora T; latencia de puja",
  "≥ 99,9 % disponible en ventana; 0 ofertas tras hora T; P95 < 3 s",
  "Por evento/subasta (ventana de cierre) y mensual", "Activo", "RF-04, RF-05, RNF-08, RNF-11, RNF-12, RNF-13"),
 ("SER-INT-ERP", "SER-011", AP, "Intercambio con el ERP",
  "Proveedores aprobados, OC, recepciones y facturas conciliadas enviadas al ERP; estado de pago de regreso.",
  ET, f"{EN} (Finanzas, Compras)", "Dueño de servicio de integraciones (ET)", "24x7; cambios fuera de ventanas de eventos (RNF-20)", "Alta", CAN_T,
  "% de mensajes entregados sin error y tiempo de entrega", "[≥ 99,5 %] entregados en ≤ [15 min] con reintento automático",
  "Mensual", "Activo", "INT-04, RF-04.15, RF-07.3–07.5"),
 ("SER-VAL-FEL", "SER-012", AP, "Validación fiscal NIT/FEL",
  "NIT de proveedores y autenticidad de facturas FEL validados contra la SAT.",
  ET, f"{EN} (Finanzas)", "Dueño de servicio de integraciones (ET)", "24x7 sujeto a disponibilidad de la SAT", "Media", CAN_T,
  "% de validaciones respondidas y tiempo de respuesta", "[≥ 98 %] respondidas en ≤ [10 s]; validación manual si la SAT no responde",
  "Mensual", "Propuesto (INT-08 Deseable)", "INT-08, RF-02.2, RF-07.5"),
 ("SER-NOTIF", "SER-013", AP, "Notificaciones (correo y SMS)",
  "Invitaciones, acuses, alertas de vencimiento y códigos MFA entregados a tiempo.",
  ET, f"{EN} y proveedores comerciales", "Dueño de servicio de integraciones (ET)", "24x7", "Media", CAN_T,
  "% de notificaciones entregadas y tiempo de entrega", "[≥ 99 %] entregadas en ≤ [5 min]",
  "Mensual", "Activo", "INT-03, RF-01.5, RF-02.12"),
 ("SER-NEG-PROV", "SER-014", NE, "Habilitación de proveedores (P1)",
  "Proveedor invitado o autorregistrado, revisado y aprobado para participar en eventos.",
  ET, f"{EN} (Compras)", "Gerente de Compras (EN) como dueño funcional; dueño de servicio SRM (ET)", HLAB, "Alta", CAN_N,
  "Tiempo de ciclo invitación → Aprobado con documentación completa", "[≤ 5 días hábiles] en [≥ 90 %] de los casos",
  "Mensual", "Activo", "RF-02.1–RF-02.10, P1"),
 ("SER-ADJ-EVENTOS", "SER-015", NE, "Abastecimiento por eventos y adjudicación (P2+P3)",
  "Evento RFI/RFQ/RFP o subasta publicado, cerrado en hora exacta y adjudicado con acta.",
  ET, f"{EN} (Compras)", "Gerente de Compras (EN) como dueño funcional; dueño de servicio SRM (ET)", H24, "Crítica", CAN_N,
  "% de eventos cerrados en la hora programada; tiempo cierre → acta", "100 % de cierres en hora T (RNF-13); acta ≤ [2 días hábiles]",
  "Por evento y mensual", "Activo", "RF-04.1–RF-04.14, RF-05, P2, P3"),
 ("SER-NEG-OC", "SER-016", NE, "Emisión de órdenes de compra (P4)",
  "OC generada desde la adjudicación, aprobada por monto, firmada y enviada al proveedor y al ERP.",
  ET, f"{EN} (Compras, Finanzas)", "Gerente de Compras (EN) como dueño funcional; dueño de servicio SRM (ET)", HLAB, "Alta", CAN_N,
  "Tiempo adjudicación → OC enviada; % de OC registradas en el ERP", "[≤ 1 día hábil]; 100 % registradas en el ERP",
  "Mensual", "Activo", "RF-04.15, RF-07.6, INT-04, INT-05, INT-09, P4"),
 ("SER-NEG-BOD", "SER-017", NE, "Recepción en bodega (P5)",
  "Entrega recibida contra OC, diferencias registradas y producto ubicado según su clase de tamaño.",
  ET, f"{EN} (Bodega)", "Jefe de Bodega (EN) como dueño funcional; dueño de servicio SRM (ET)", HLAB, "Media", CAN_N,
  "% de recepciones registradas contra OC el mismo día", "[≥ 98 %] el mismo día",
  "Mensual", "Activo", "RF-06.4–RF-06.6, P5"),
 ("SER-CONC-FACT", "SER-018", NE, "Conciliación de facturas (P6)",
  "Factura FEL conciliada a tres vías (OC–Entrega–Factura) y enviada al ERP para pago.",
  ET, f"{EN} (Finanzas)", "Jefe de Cuentas por Pagar (EN) como dueño funcional; dueño de servicio SRM (ET)", HLAB, "Alta", CAN_N,
  "% de facturas conciliadas automáticamente; tiempo recepción → envío al ERP", "[≥ 95 %] sin diferencias; ≤ [3 días hábiles]",
  "Mensual", "Activo", "RF-07.3–RF-07.5, INT-04, INT-08, P6"),
]
ID = {s[0]: s[1] for s in SERVICIOS}

TIPOS = {
 "Depende de": "A no puede entregar su resultado si B no está disponible (impacto de B se propaga a A).",
 "Recibe entrada de": "A inicia con el resultado que entrega B en el ciclo alta de proveedor → conciliación de factura.",
 "Es protegido por": "B resguarda o vigila a A (respaldo, bitácora); la falla de B no detiene a A, pero lo deja sin protección.",
}
DEPENDENCIAS = [  # (origen, tipo, destino, justificación)
 ("SER-014", "Depende de", "SER-005", "La habilitación crea y actualiza el expediente maestro del proveedor (RF-02)."),
 ("SER-014", "Depende de", "SER-009", "El proveedor ingresa por SSO Google o credenciales propias con MFA (RF-01, INT-02)."),
 ("SER-014", "Depende de", "SER-013", "Invitaciones y avisos de observación o aprobación (INT-03, RF-02.12)."),
 ("SER-014", "Depende de", "SER-007", "Carga y versionado de documentos del expediente (RF-02.5)."),
 ("SER-014", "Depende de", "SER-012", "Validación de NIT contra la SAT (INT-08, RF-02.2) [Deseable]."),
 ("SER-014", "Depende de", "SER-011", "El proveedor aprobado se envía al ERP (INT-04)."),
 ("SER-015", "Recibe entrada de", "SER-014", "Solo se invita a proveedores aprobados (P1 → P2)."),
 ("SER-015", "Depende de", "SER-010", "Recepción de ofertas, versiones y pujas hasta el cierre (RF-04, RF-05)."),
 ("SER-015", "Depende de", "SER-006", "La invitación se arma por categoría (RF-03)."),
 ("SER-015", "Depende de", "SER-013", "Invitaciones, acuses de oferta y notificación de adjudicación (INT-03)."),
 ("SER-016", "Recibe entrada de", "SER-015", "La OC se genera desde la adjudicación (RF-04.15, P3 → P4)."),
 ("SER-016", "Depende de", "SER-011", "La OC se registra en el ERP (INT-04)."),
 ("SER-016", "Depende de", "SER-007", "La OC forma parte del hilo documental (RF-07)."),
 ("SER-017", "Recibe entrada de", "SER-016", "Bodega recibe contra la OC emitida (RF-06.4, P4 → P5)."),
 ("SER-017", "Depende de", "SER-007", "La entrega se registra en el hilo documental (RF-07)."),
 ("SER-018", "Recibe entrada de", "SER-017", "La conciliación a tres vías usa la entrega registrada (P5 → P6)."),
 ("SER-018", "Depende de", "SER-012", "Autenticidad de la factura FEL (INT-08, RF-07.5)."),
 ("SER-018", "Depende de", "SER-011", "La factura conciliada se envía al ERP y regresa el estado de pago (INT-04)."),
 ("SER-018", "Depende de", "SER-007", "Factura XML/PDF custodiada en el hilo documental (RF-07.3)."),
 ("SER-010", "Depende de", "SER-001", "Necesita la plataforma al 99,9 % en la ventana de cierre (RNF-08, RNF-12)."),
 ("SER-010", "Depende de", "SER-003", "Apertura y cierre estricto por reloj único (RNF-13)."),
 ("SER-010", "Depende de", "SER-009", "Solo proveedores autenticados envían ofertas (RF-01)."),
 ("SER-010", "Depende de", "SER-007", "Cada versión de oferta se guarda con hash (RF-04.6)."),
 ("SER-009", "Depende de", "SER-001", "Se ejecuta sobre la plataforma SRM."),
 ("SER-009", "Es protegido por", "SER-004", "Accesos e intentos fallidos van a la bitácora y al SIEM (RF-01.11)."),
 ("SER-011", "Depende de", "SER-001", "El adaptador INT-04 se ejecuta en la plataforma SRM."),
 ("SER-012", "Depende de", "SER-001", "El conector INT-08 se ejecuta en la plataforma SRM."),
 ("SER-013", "Depende de", "SER-001", "El conector INT-03 se ejecuta en la plataforma SRM."),
 ("SER-005", "Depende de", "SER-001", "Base PostgreSQL transaccional de la plataforma."),
 ("SER-005", "Es protegido por", "SER-002", "El expediente maestro se respalda (RNF-09)."),
 ("SER-006", "Depende de", "SER-001", "Base PostgreSQL transaccional de la plataforma."),
 ("SER-007", "Depende de", "SER-001", "Almacenamiento de objetos de la plataforma."),
 ("SER-007", "Es protegido por", "SER-002", "Documentos respaldados y versionados (RNF-09, RNF-10)."),
 ("SER-008", "Depende de", "SER-001", "Usa la réplica de solo lectura de la base (RF-08.4)."),
 ("SER-008", "Depende de", "SER-005", "Los reportes consumen el maestro de proveedores."),
 ("SER-004", "Depende de", "SER-003", "Las marcas de tiempo de auditoría usan el reloj único (RNF-13)."),
 ("SER-001", "Es protegido por", "SER-002", "La plataforma se recupera dentro de RTO/RPO (RNF-09)."),
 ("SER-001", "Es protegido por", "SER-004", "Monitoreo y alertas de seguridad de la plataforma (RNF-06)."),
]

AMBAR = "00FFF4D6"


def set_rows(ws, rows, ncols):
    t = next(iter(ws.tables.values()))
    plantilla = [copy.copy(ws.cell(2, c)._style) for c in range(1, ncols + 1)]
    for r in range(2, max(ws.max_row, len(rows) + 1) + 1):  # limpiar
        for c in range(1, ncols + 1):
            ws.cell(r, c).value = None
    for r, row in enumerate(rows, start=2):
        for c, v in enumerate(row, start=1):
            cell = ws.cell(r, c, v)
            cell._style = copy.copy(plantilla[c - 1])
            cell.alignment = Alignment(wrap_text=True, vertical="top")
    last = openpyxl.utils.get_column_letter(ncols)
    t.ref = f"A1:{last}{len(rows) + 1}"
    if t.autoFilter is not None:
        t.autoFilter.ref = t.ref
    return len(rows) + 1


def llenar(wb):
    ws = wb["Servicios"]
    n = set_rows(ws, [s[1:] for s in SERVICIOS], 15)
    for col, w in zip("ABCDEFGHIJKLMNO", (11, 22, 30, 45, 22, 28, 32, 30, 10, 32, 36, 36, 30, 14, 28)):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "B2"
    ws.data_validations.dataValidation = []
    for rng, lista in (("B2:B101", f'"{PT},{DA},{AP},{NE}"'), ("I2:I101", '"Crítica,Alta,Media,Baja"')):
        dv = DataValidation(type="list", formula1=lista, allow_blank=True); dv.add(rng); ws.add_data_validation(dv)
    ws.cell(n + 2, 1, "Notas P1: valores entre [corchetes] son propuestos por el equipo; «Supuesto» = no especificado en el RFP. "
            "ET = Empresa Tecnológica, S.A. (proveedor de TI); EN = Empresa de Negocio, S.A. (consumidor). "
            "SER-010 agrupa RF-04 y RF-05 porque comparten el servicio de eventos, el broker y el reloj NTP. "
            "Cobertura RF: RF-01 SER-009 · RF-02 SER-005/014 · RF-03 SER-006 · RF-04 SER-010/015/016 · RF-05 SER-010/015 · "
            "RF-06 SER-017 · RF-07 SER-007/018 · RF-08 SER-008.")

    wb["Instrucciones"]["A15"] = ("• Avance Persona 1 (Roberto): «Servicios» (SER-001…SER-018, 4 capas, ≥3 por capa) y «Dependencias servicios» "
        "completas; IDs SER congelados y marcadores [SER-…] reemplazados en todo el libro. Vista de 4 capas en p1-servicios/vista-4-capas.png.")

    ws = wb["Dependencias servicios"]
    n = set_rows(ws, DEPENDENCIAS, 4)
    for col, w in zip("ABCD", (16, 20, 16, 80)):
        ws.column_dimensions[col].width = w
    ws.data_validations.dataValidation = []
    dv = DataValidation(type="list", formula1='"' + ",".join(TIPOS) + '"', allow_blank=True); dv.add("B2:B200"); ws.add_data_validation(dv)
    ws.cell(n + 2, 1, "Sentido de cada tipo de relación (A = Servicio origen, B = Servicio destino):")
    for i, (k, v) in enumerate(TIPOS.items(), start=n + 3):
        ws.cell(i, 1, k); ws.cell(i, 2, v)


def reemplazar_marcadores(wb):
    """[SER-XXX] de P4 → SER-0NN. Solo celdas de texto (las fórmulas no usan marcadores)."""
    pat = re.compile(r"\[(SER-[A-Z0-9-]+)\]")
    cambios, huerfanos = 0, set()
    for ws in wb:
        if ws.title in ("Servicios", "Dependencias servicios"):
            continue
        for row in ws.iter_rows():
            for c in row:
                if not isinstance(c.value, str) or c.value.startswith("=") or "[SER-" not in c.value:
                    continue
                nuevo = pat.sub(lambda m: ID.get(m.group(1), m.group(0)), c.value)
                huerfanos |= set(pat.findall(nuevo))
                if nuevo != c.value:
                    c.value, cambios = nuevo, cambios + 1
                    # ya no es marcador: quitar el ámbar si no quedan otros marcadores en la celda
                    if c.fill.fgColor.rgb == AMBAR and not re.search(r"\[(APP|CI|KB|SER)-", nuevo):
                        vecino = ws.cell(c.row, 4)
                        c.fill, c.font = copy.copy(vecino.fill), copy.copy(vecino.font)
    return cambios, huerfanos


def verificar(wb):
    ids = [r[0] for r in wb["Servicios"].iter_rows(min_row=2, max_col=1, values_only=True) if r[0] and r[0].startswith("SER-")]
    assert len(ids) == len(set(ids)) >= 12, "IDs duplicados o < 12 servicios"
    capas = [r[1] for r in wb["Servicios"].iter_rows(min_row=2, max_row=len(ids) + 1, max_col=2, values_only=True)]
    assert all(capas.count(c) >= 3 for c in (PT, DA, AP, NE)), "Menos de 3 servicios en alguna capa"
    for o, t, d, _ in DEPENDENCIAS:
        assert o in ids and d in ids and t in TIPOS and o != d, (o, t, d)
    refs = set()
    for ws in wb:
        for row in ws.iter_rows(values_only=True):
            for v in row:
                if isinstance(v, str) and not v.startswith("="):
                    refs |= set(re.findall(r"\bSER-\d{3}\b", v))
    rotas = refs - set(ids)
    assert not rotas, f"Referencias SER inexistentes: {rotas}"
    return ids


# ---------- Vista integrada de 4 capas (Graphviz) ----------
CAPA_CI = {  # en qué capa se dibuja cada CI que P4 vinculó (el resto va en Aplicaciones)
    DA: ("CI-RDS", "CI-S3", "CI-JOB-BKP"),
    PT: ("CI-EKS", "CI-ALB", "CI-NTP", "CI-BROKER", "CI-EXP-SIEM"),
}
ESTILO = {NE: ("#FDEDEC", "#922B21"), AP: ("#E8F1FA", "#1B4F72"), DA: ("#FEF9E7", "#B7950B"), PT: ("#EAFAF1", "#1E8449")}


def vista_dot(wb):
    vinc = [r[:3] for r in wb["Vínculos CMS"].iter_rows(min_row=2, max_col=3, values_only=True)
            if r[0] and r[2] and str(r[0]).startswith(("SER", "[SER"))]
    limpia = lambda s: str(s).strip("[]")
    capa_de = lambda ci: next((k for k, v in CAPA_CI.items() if ci.startswith(v)), AP)
    nodos = {c: [] for c in (NE, AP, DA, PT)}
    for s in SERVICIOS:
        nodos[s[2]].append(f'"{s[1]}" [label="{s[1]}\\n{s[3]}", shape=box, style="rounded,filled,bold"];')
    elems = set()
    for _, app, ci in vinc:
        if limpia(app) != "APP-SRM":
            elems.add((AP, limpia(app)))
        elems.add((capa_de(limpia(ci)), limpia(ci)))
    for capa, e in sorted(elems):
        forma = "component" if e.startswith("APP-") else "box3d"
        nodos[capa].append(f'"{e}" [shape={forma}, style=filled, fillcolor=white, fontsize=9];')
    L = ["digraph Vista4Capas {", 'rankdir=TB; newrank=true; compound=true; nodesep=0.25; ranksep=0.6;',
         'labelloc=t; fontsize=18; fontname="Helvetica";',
         'label="SRM · Holding Group — Vista integrada de las 4 capas (servicios SER, aplicaciones APP y CI clave)\\n'
         'Proveedor: Empresa Tecnológica, S.A. · Consumidor: Empresa de Negocio, S.A. · Generado por p1-servicios/generar_p1.py";',
         'node [fontname="Helvetica", fontsize=10]; edge [fontname="Helvetica", fontsize=8];']
    for i, capa in enumerate((NE, AP, DA, PT)):
        bg, bd = ESTILO[capa]
        L += [f'subgraph cluster_{i} {{ label="{capa}"; style="filled,rounded"; fillcolor="{bg}"; color="{bd}"; fontsize=14;',
              f'node [color="{bd}", fillcolor="{bg}"];', *nodos[capa], "}"]
    # Filas fijas (de arriba abajo) para que las capas queden apiladas; las aristas no deciden el rango.
    por_capa = lambda capa, pref: sorted(e for c, e in elems if c == capa and e.startswith(pref))
    filas = [[s[1] for s in SERVICIOS if s[2] == c] for c in (NE, AP)] + [
        por_capa(AP, ("CI-PORTAL", "CI-API", "CI-SVC")), por_capa(AP, "CI-INT"), por_capa(AP, "APP-"),
        [s[1] for s in SERVICIOS if s[2] == DA], por_capa(DA, "CI-"),
        [s[1] for s in SERVICIOS if s[2] == PT], por_capa(PT, "CI-")]
    filas = [f for f in filas if f]
    L.append('node [style=invis, shape=point, width=0]; ' + " -> ".join(f"r{i}" for i in range(len(filas))) + " [style=invis];")
    L += ["{rank=same; r%d; %s}" % (i, "; ".join(f'"{n}"' for n in f)) for i, f in enumerate(filas)]
    L.append('node [style=filled, shape=box]; edge [constraint=false];')
    estilo_rel = {"Depende de": 'color="#1C2833"', "Recibe entrada de": 'color="#922B21", penwidth=2',
                  "Es protegido por": 'color="#1E8449", style=dashed'}
    for o, t, d, _ in DEPENDENCIAS:
        L.append(f'"{o}" -> "{d}" [{estilo_rel[t]}];')
    for ser, app, ci in sorted({tuple(map(limpia, v)) for v in vinc}):
        s = ID.get(ser, ser)
        L.append(f'"{s}" -> "{ci}" [color="#7F8C8D", style=dotted, arrowhead=none];')
        if app != "APP-SRM":
            L.append(f'"{ci}" -> "{app}" [color="#7F8C8D", style=dotted, arrowhead=open];')
    L += ['subgraph cluster_ley { label="Leyenda"; fontsize=11; style=rounded; color="#7F8C8D";',
          'ley [shape=plaintext, style="", fontsize=9, label=<<TABLE BORDER="0" CELLSPACING="2">'
          '<TR><TD ALIGN="LEFT">━━ negro: A depende de B</TD></TR>'
          '<TR><TD ALIGN="LEFT"><FONT COLOR="#922B21">━━ rojo: A recibe entrada de B (ciclo P1→P6)</FONT></TD></TR>'
          '<TR><TD ALIGN="LEFT"><FONT COLOR="#1E8449">- - verde: A es protegido por B</FONT></TD></TR>'
          '<TR><TD ALIGN="LEFT"><FONT COLOR="#7F8C8D">···· gris: servicio soportado por CI / CI integra APP (Vínculos CMS)</FONT></TD></TR>'
          '<TR><TD ALIGN="LEFT">Caja redondeada = servicio · cubo = CI · componente = aplicación externa</TD></TR>'
          '</TABLE>>]; }', "}"]
    return "\n".join(L)


def main():
    wb = openpyxl.load_workbook(XLSX)
    llenar(wb)
    cambios, huerfanos = reemplazar_marcadores(wb)
    ids = verificar(wb)
    wb.save(XLSX)
    dot = OUT / "vista-4-capas.dot"
    dot.write_text(vista_dot(wb), encoding="utf-8")
    print(f"OK: {len(ids)} servicios, {len(DEPENDENCIAS)} dependencias, {cambios} celdas con marcador [SER-…] reemplazadas")
    if huerfanos:
        print("Marcadores SER sin ID (revisar):", huerfanos)
    if shutil.which("dot"):
        for fmt in ("png", "svg"):
            subprocess.run(["dot", f"-T{fmt}", "-Gdpi=130" if fmt == "png" else "-Gdpi=72",
                            str(dot), "-o", str(dot.with_suffix("." + fmt))], check=True)
        print("Vista exportada:", dot.with_suffix(".png").name, dot.with_suffix(".svg").name)
    else:
        print("Graphviz no instalado: exporte con  dot -Tpng vista-4-capas.dot -o vista-4-capas.png", file=sys.stderr)


if __name__ == "__main__":
    main()
