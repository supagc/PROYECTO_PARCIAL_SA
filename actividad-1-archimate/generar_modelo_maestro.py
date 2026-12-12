#!/usr/bin/env python3
"""Genera el modelo maestro ArchiMate (Open Exchange XML) de la Actividad 1.

Une el modelo de P2 (motivación, estrategia y migración) con las capas de P1
(negocio, aplicación, datos y tecnología) y las vistas 02-06.

Uso:  python3 generar_modelo_maestro.py
Sale: srm-modelo-maestro.exchange.xml  ->  Archi: File > Import > Open Exchange XML Model
Nombres según glosario.md; tecnología según la vista física 4+1 de P5.
"""
import re
from pathlib import Path
from xml.sax.saxutils import escape

AQUI = Path(__file__).parent
P2 = AQUI / "srm-motivacion-migracion.exchange.xml"
SALIDA = AQUI / "srm-modelo-maestro.exchange.xml"

# ---------------------------------------------------------------- elementos
# (id, tipo ArchiMate, nombre, documentación)
E = []
def el(i, t, n, d=""):
    E.append((i, t, n, d))

# Negocio: actores y roles (glosario §4)
el("b-org", "BusinessActor", "La Organización, S.A.", "E-commerce tipo marketplace con catálogo, logística y bodegas.")
el("b-emp", "BusinessActor", "Empresa proveedora", "Persona jurídica externa identificada por NIT o Registro Internacional.")
ROLES = [("r-prov", "Proveedor"), ("r-apr", "Aprobador"), ("r-comp", "Comprador"), ("r-bod", "Bodega"),
         ("r-sol", "Área solicitante"), ("r-adm", "Administrador de la plataforma"),
         ("r-aud", "Auditoría y consulta"), ("r-ana", "Analista de datos")]
for i, n in ROLES:
    el(i, "BusinessRole", n)

# Negocio: funciones = actividades de la cadena de valor (Actividad 2)
el("f-abast", "BusinessFunction", "Abastecimiento y relación con proveedores", "Actividad de soporte de la cadena de valor (P1-P4).")
el("f-log", "BusinessFunction", "Logística de entrada", "Actividad primaria de la cadena de valor (P5).")
el("f-infra", "BusinessFunction", "Infraestructura de la empresa", "Actividad de soporte: cierre documental y conciliación (P6).")

# Negocio: los 6 procesos BPMN (glosario §3)
PROC = [("p1", "P1 Inscripción de proveedores", "RF-02.1 – RF-02.10. BPMN: P1-inscripcion-proveedores.bpmn"),
        ("p2", "P2 Publicación de eventos", "RF-04.1 – RF-04.4, RF-04.14. Aprobación por monto (DMN aprobacion_por_monto_srm)."),
        ("p3", "P3 Adjudicación de eventos", "RF-04.5 – RF-04.13. Cierre estricto por reloj NTP."),
        ("p4", "P4 Emisión de órdenes de compra", "RF-04.15, RF-07.6. Reutiliza DMN de aprobación por monto."),
        ("p5", "P5 Recepción de productos en bodega", "RF-06.4 – RF-06.6. Entregas parciales y ubicación por tamaño."),
        ("p6", "P6 Recepción de facturas", "RF-07.3 – RF-07.5. Carga FEL, duplicados y conciliación a tres vías.")]
for i, n, d in PROC:
    el(i, "BusinessProcess", n, d)
el("ev-nec", "BusinessEvent", "Necesidad de abastecimiento registrada")
el("ev-cie", "BusinessEvent", "Cierre del evento (reloj NTP)", "RNF-13: reloj único del servidor, UTC-6.")
el("ev-fac", "BusinessEvent", "Factura FEL recibida")

el("s-hom", "BusinessService", "Homologación de proveedores")
el("s-abc", "BusinessService", "Abastecimiento competitivo (RFI/RFQ/RFP y subastas)")
el("s-com", "BusinessService", "Formalización de compras")
el("s-rec", "BusinessService", "Recepción y almacenamiento")
el("s-con", "BusinessService", "Conciliación de facturas")

el("o-exp", "BusinessObject", "Expediente de proveedor")
el("o-evt", "BusinessObject", "Solicitud de evento (RFI/RFQ/RFP)")
el("o-ofe", "BusinessObject", "Oferta del proveedor")
el("o-acta", "BusinessObject", "Acta de adjudicación")
el("o-oc", "BusinessObject", "Orden de compra")
el("o-ctr", "BusinessObject", "Contrato")
el("o-ent", "BusinessObject", "Documento de entrega a bodega")
el("o-fac", "BusinessObject", "Factura FEL")

# Aplicación: SRM y sus 8 módulos (glosario §2)
el("a-srm", "ApplicationComponent", "Plataforma SRM", "Gestión de Relaciones con Proveedores. Contabilización y pago quedan en el ERP (INT-04).")
MOD = [("m1", "RF-01 Autenticación y acceso"), ("m2", "RF-02 Portal de proveedores"),
       ("m3", "RF-03 Gestión de categorías"), ("m4", "RF-04 Gestión de eventos"),
       ("m5", "RF-05 Gestión de subastas"), ("m6", "RF-06 Gestión de operaciones y bodegas"),
       ("m7", "RF-07 Gestión de documentos"), ("m8", "RF-08 Reportería e información")]
for i, n in MOD:
    el(i, "ApplicationComponent", n)
el("i-portal", "ApplicationInterface", "Portal web SRM", "Web responsiva (RNF-19).")
el("i-api", "ApplicationInterface", "API REST SRM (OpenAPI, OAuth 2.0, webhooks)", "RNF-18.")
el("i-ws", "ApplicationInterface", "Canal de subastas en tiempo real (WebSocket)", "RF-05.")
SRV = [("as1", "Servicio de autenticación y acceso"), ("as2", "Servicio de gestión de proveedores"),
       ("as3", "Servicio de categorías"), ("as4", "Servicio de eventos y adjudicación"),
       ("as5", "Servicio de subastas en tiempo real"), ("as6", "Servicio de recepción y existencias"),
       ("as7", "Servicio de documentos y conciliación"), ("as8", "Servicio de reportería")]
for i, n in SRV:
    el(i, "ApplicationService", n)

# Aplicación: ecosistema e-commerce e integraciones (glosario §6)
EXT = [("x-tienda", "Tienda en línea (Marketplace)"), ("x-pagos", "Pasarela de pagos"),
       ("x-erp", "Sistema Financiero (ERP)"), ("x-wms", "WMS (Gestión de almacenes)"),
       ("x-bi", "Almacén de datos y BI"), ("x-siem", "SIEM de la organización"),
       ("x-ad", "Active Directory / Microsoft Entra ID"), ("x-google", "Google (SSO de proveedores)"),
       ("x-mail", "Correo y SMS"), ("x-sat", "SAT (NIT y DTE/FEL)"),
       ("x-firma", "Proveedor de firma electrónica"), ("x-bpm", "BPM de la organización")]
for i, n in EXT:
    el(i, "ApplicationComponent", n)

# Datos: entidades del modelo conceptual (glosario §5)
DAT = [("d-prov", "Proveedor"), ("d-cat", "Familia / Subfamilia / Producto"), ("d-evt", "Evento"),
       ("d-ofe", "Oferta"), ("d-sub", "Subasta"), ("d-oc", "Orden de compra"), ("d-ctr", "Contrato"),
       ("d-fac", "Factura"), ("d-ent", "Entrega a bodega"), ("d-ubi", "Ubicación"),
       ("d-exi", "Existencias y kardex"), ("d-bit", "Bitácora de auditoría")]
for i, n in DAT:
    el(i, "DataObject", n)

# Tecnología: igual a la vista física 4+1 de P5 (Fase1/diagramas/Fisica)
el("t-dev", "Device", "Equipo del usuario")
el("t-nav", "SystemSoftware", "Navegador web")
el("t-net", "CommunicationNetwork", "Internet (HTTPS, TLS 1.2+)", "RNF-02.")
el("t-loc", "Location", "AWS Cloud / VPC (multi-AZ)", "País de alojamiento declarado (RNF-14).")
el("t-alb", "Node", "Application Load Balancer")
el("t-eks", "Node", "Clúster Kubernetes (EKS)")
el("t-nsf", "Node", "Namespace srm-frontend")
el("t-nsb", "Node", "Namespace srm-backend")
el("t-ing", "SystemSoftware", "Ingress Controller (Nginx)")
POD = [("t-fe", "Pod: React Frontend (Nginx)"), ("t-gw", "Pod: API Gateway (NestJS)"),
       ("t-auth", "Pod: Auth Service (JWT)"), ("t-sprov", "Pod: Svc Proveedores (NestJS)"),
       ("t-scat", "Pod: Svc Catálogo (NestJS)"),
       ("t-sevt", "Pod: Svc Eventos (NestJS)"), ("t-ssub", "Pod: Svc Subastas (NestJS + WS)"),
       ("t-sinv", "Pod: Svc Inventario (NestJS)"),
       ("t-sdoc", "Pod: Svc Documentos (NestJS)"), ("t-srep", "Pod: Svc Reportería (NestJS)")]
for i, n in POD:  # Catálogo, Documentos y Reportería: listados en actividad-4-arquitectura-4mas1/README.md
    el(i, "SystemSoftware", n)
el("t-rds", "Node", "RDS PostgreSQL (Multi-AZ)")
el("t-rdsr", "Node", "RDS PostgreSQL (réplica de lectura)", "RF-08.4/RF-08.5: Svc Reportería solo lee de aquí (trazabilidad 4+1).")
el("t-redis", "Node", "ElastiCache Redis (Pub/Sub subastas)")
el("t-s3", "Node", "Amazon S3 (Documentos PDF)")
el("ts-lb", "TechnologyService", "Balanceo de carga y terminación TLS")
el("ts-k8s", "TechnologyService", "Orquestación de contenedores con autoescalado", "Picos de carga al cierre de eventos (RNF-12).")
el("ts-db", "TechnologyService", "BD relacional Multi-AZ con respaldos (RPO <= 1 h)", "RNF-09, RNF-10.")
el("ts-cache", "TechnologyService", "Caché y pub/sub en tiempo real")
el("ts-obj", "TechnologyService", "Almacenamiento de objetos cifrado (AES-256)", "RNF-02.")
el("ts-ntp", "TechnologyService", "Sincronización de tiempo NTP (UTC-6)", "RNF-13.")
el("ts-rr", "TechnologyService", "Réplica de lectura para analítica", "RF-08.5: consultas de BI sin cargar la BD transaccional.")
ART = [("art-fe", "srm-frontend (imagen)", "t-fe", ["a-srm"]),
       ("art-gw", "srm-api-gateway (imagen)", "t-gw", ["a-srm"]),
       ("art-auth", "srm-auth (imagen)", "t-auth", ["m1"]),
       ("art-prov", "srm-proveedores (imagen)", "t-sprov", ["m2"]),
       ("art-cat", "srm-catalogo (imagen)", "t-scat", ["m3"]),
       ("art-evt", "srm-eventos (imagen)", "t-sevt", ["m4"]),
       ("art-sub", "srm-subastas (imagen)", "t-ssub", ["m5"]),
       ("art-inv", "srm-inventario (imagen)", "t-sinv", ["m6"]),
       ("art-doc", "srm-documentos (imagen)", "t-sdoc", ["m7"]),
       ("art-rep", "srm-reporteria (imagen)", "t-srep", ["m8"])]
for i, n, _, _ in ART:
    el(i, "Artifact", n)
el("art-db", "Artifact", "Esquema srm_db (PostgreSQL)")
el("art-s3", "Artifact", "Bucket srm-documentos")

ids = lambda pares: [p[0] for p in pares]

# ---------------------------------------------------------------- relaciones
R = []  # (tipo, origen, destino, nombre, accessType)
def rel(t, s, d, n="", acc=None):
    R.append((t, s, d, n, acc))

rel("Assignment", "b-emp", "r-prov")
for r in ("r-apr", "r-comp", "r-bod", "r-sol", "r-adm", "r-aud", "r-ana"):
    rel("Assignment", "b-org", r)
for f, ps in (("f-abast", "p1 p2 p3 p4"), ("f-log", "p5"), ("f-infra", "p6")):
    for p in ps.split():
        rel("Composition", f, p)
# roles = carriles/piscinas de los BPMN de P3 (P1-P3); P4-P6 según glosario hasta que P4 los suba
for r, ps in (("r-prov", "p1 p2 p3 p6"), ("r-apr", "p1 p2 p3 p4"), ("r-comp", "p1 p2 p3 p4"), ("r-bod", "p5")):
    for p in ps.split():
        rel("Assignment", r, p)
rel("Association", "r-sol", "ev-nec", "origina")
rel("Flow", "p1", "p2", "proveedores aprobados")
rel("Triggering", "ev-nec", "p2")
rel("Triggering", "p2", "p3")
rel("Triggering", "ev-cie", "p3")
rel("Triggering", "p3", "p4")
rel("Triggering", "p4", "p5")
rel("Triggering", "ev-fac", "p6")
rel("Flow", "p5", "p6", "entregas registradas")
for p, s in (("p1", "s-hom"), ("p2", "s-abc"), ("p3", "s-abc"), ("p4", "s-com"), ("p5", "s-rec"), ("p6", "s-con")):
    rel("Realization", p, s)
rel("Serving", "s-abc", "r-sol")
rel("Serving", "s-com", "r-sol")
for p, o, a in (("p1", "o-exp", "Write"), ("p2", "o-evt", "Write"), ("p3", "o-evt", "Read"),
                ("p3", "o-ofe", "Read"), ("p3", "o-acta", "Write"), ("p4", "o-acta", "Read"),
                ("p4", "o-oc", "Write"), ("p4", "o-ctr", "Write"), ("p5", "o-oc", "Read"),
                ("p5", "o-ent", "Write"), ("p6", "o-fac", "ReadWrite"), ("p6", "o-oc", "Read"),
                ("p6", "o-ent", "Read")):
    rel("Access", p, o, acc=a)

# Aplicación
for m, _ in MOD:
    rel("Composition", "a-srm", m)
for i in ("i-portal", "i-api", "i-ws"):
    rel("Composition", "a-srm", i)
for (m, _), (s, _) in zip(MOD, SRV):
    rel("Realization", m, s)
for s, ps in (("as1", "p1"), ("as2", "p1"), ("as3", "p1 p2"), ("as4", "p2 p3 p4"), ("as5", "p3"),
              ("as6", "p5"), ("as7", "p4 p5 p6")):
    for p in ps.split():
        rel("Serving", s, p)
rel("Serving", "as8", "r-ana")
rel("Serving", "as8", "r-aud")
for r in ("r-prov", "r-apr", "r-comp", "r-bod", "r-sol", "r-adm", "r-aud"):
    rel("Serving", "i-portal", r)
rel("Serving", "i-api", "r-ana")
rel("Serving", "i-ws", "r-prov")
rel("Serving", "x-ad", "m1", "INT-01 SSO usuarios internos")
rel("Serving", "x-google", "m1", "INT-02 SSO proveedores")
rel("Serving", "x-mail", "a-srm", "INT-03 notificaciones y MFA")
rel("Flow", "m2", "x-erp", "INT-04 proveedores aprobados")
rel("Flow", "m7", "x-erp", "INT-04 OC, recepciones y facturas conciliadas")
rel("Flow", "x-erp", "m7", "INT-04 estado de pago")
rel("Serving", "x-bpm", "m4", "INT-05 aprobación por monto")
rel("Flow", "m8", "x-bi", "INT-06 carga incremental")
rel("Flow", "a-srm", "x-siem", "INT-07 bitácoras")
rel("Serving", "x-sat", "m2", "INT-08 validación NIT")
rel("Serving", "x-sat", "m7", "INT-08 autenticidad FEL")
rel("Serving", "x-firma", "m7", "INT-09 firma de OC y contratos")
# ponytail: supuestos del ecosistema, no vienen del RFP; validar con el equipo.
rel("Flow", "m6", "x-tienda", "disponibilidad de existencias")
rel("Flow", "m6", "x-wms", "entregas y ubicaciones")
rel("Serving", "x-pagos", "x-tienda")

# Datos
for d, o in (("d-prov", "o-exp"), ("d-evt", "o-evt"), ("d-evt", "o-acta"), ("d-ofe", "o-ofe"),
             ("d-oc", "o-oc"), ("d-ctr", "o-ctr"), ("d-ent", "o-ent"), ("d-fac", "o-fac")):
    rel("Realization", d, o)
for m, ds in (("m1", "d-bit"), ("m2", "d-prov"), ("m3", "d-cat"), ("m4", "d-evt d-ofe"),
              ("m5", "d-sub d-ofe"), ("m6", "d-ent d-ubi d-exi"), ("m7", "d-oc d-ctr d-fac")):
    for d in ds.split():
        rel("Access", m, d, acc="Write")
for d in ("d-evt", "d-oc", "d-fac", "d-exi"):
    rel("Access", "m8", d, acc="Read")
rel("Aggregation", "d-evt", "d-ofe")
rel("Aggregation", "d-sub", "d-ofe")
for a, b, n in (("d-prov", "d-cat", "N:M"), ("d-prov", "d-ofe", ""), ("d-ctr", "d-oc", ""),
                ("d-oc", "d-ent", ""), ("d-oc", "d-fac", ""), ("d-ent", "d-ubi", ""),
                ("d-ubi", "d-exi", ""), ("d-cat", "d-exi", "")):
    rel("Association", a, b, n)

# Tecnología
rel("Composition", "t-dev", "t-nav")
rel("Association", "t-net", "t-dev")
rel("Association", "t-net", "t-alb")
for n in ("t-alb", "t-eks", "t-rds", "t-rdsr", "t-redis", "t-s3"):
    rel("Aggregation", "t-loc", n)
rel("Composition", "t-eks", "t-nsf")
rel("Composition", "t-eks", "t-nsb")
rel("Composition", "t-nsf", "t-ing")
rel("Composition", "t-nsf", "t-fe")
for p, _ in POD[1:]:
    rel("Composition", "t-nsb", p)
rel("Flow", "t-alb", "t-ing", "TCP:80")
rel("Flow", "t-ing", "t-fe", "HTTP")
rel("Flow", "t-fe", "t-gw", "API REST")
for p in ("t-auth", "t-sprov", "t-scat", "t-sevt", "t-sinv", "t-sdoc", "t-srep"):
    rel("Flow", "t-gw", p, "gRPC/REST")
rel("Flow", "t-gw", "t-ssub", "WebSocket")
for p in ("t-auth", "t-sprov", "t-scat", "t-sevt", "t-sinv", "t-sdoc"):
    rel("Flow", p, "t-rds", "TCP:5432")
rel("Flow", "t-srep", "t-rdsr", "TCP:5432 (solo lectura)")
rel("Flow", "t-rds", "t-rdsr", "replicación asíncrona")
rel("Flow", "t-ssub", "t-redis", "TCP:6379")
rel("Flow", "t-sprov", "t-s3", "HTTPS:443")
rel("Flow", "t-sdoc", "t-s3", "HTTPS:443")
for n, s in (("t-alb", "ts-lb"), ("t-eks", "ts-k8s"), ("t-rds", "ts-db"), ("t-redis", "ts-cache"),
             ("t-s3", "ts-obj"), ("t-eks", "ts-ntp"), ("t-rdsr", "ts-rr")):
    rel("Realization", n, s)
for i, _, pod, comps in ART:
    rel("Assignment", pod, i)
    for c in comps:
        rel("Realization", i, c)
for a in ids(ART) + ["art-db", "art-s3"]:
    rel("Aggregation", "t-loc", a)  # los artefactos viven en la nube de AWS
rel("Assignment", "t-rds", "art-db")
rel("Assignment", "t-s3", "art-s3")
for d, _ in DAT:
    rel("Realization", "art-db", d)
rel("Realization", "art-s3", "d-fac")
rel("Realization", "art-s3", "d-ctr")
for s, c in (("ts-lb", "a-srm"), ("ts-k8s", "a-srm"), ("ts-db", "a-srm"), ("ts-cache", "m5"),
             ("ts-obj", "m7"), ("ts-ntp", "m4"), ("ts-ntp", "m5"), ("ts-rr", "m8")):
    rel("Serving", s, c)

# Enlaces con el modelo de P2 (motivación, estrategia, migración)
for p, c in (("p1", "id-cap-prov"), ("p2", "id-cap-abast"), ("p3", "id-cap-abast"), ("p4", "id-cap-abast"),
             ("p5", "id-cap-bod"), ("p6", "id-cap-bod")):
    rel("Realization", p, c)
for m, c in (("m1", "id-cap-bi"), ("m8", "id-cap-bi")):
    rel("Realization", m, c)
for n in ("t-rds", "t-eks", "ts-ntp"):
    rel("Realization", n, "id-req-ha")
for n in ("m1", "ts-obj"):
    rel("Realization", n, "id-req-sec")
rel("Realization", "a-srm", "id-coa-srm")
rel("Association", "id-res-cloud", "t-loc")
rel("Composition", "id-pl-3", "a-srm")

# ---------------------------------------------------------------- vistas
# nodo = (elemento | None, x, y, w, h, etiqueta, hijos); coordenadas absolutas
def N(e, x, y, w=170, h=55, hijos=()):
    return (e, x, y, w, h, None, list(hijos))
def G(label, x, y, w, h, hijos=()):
    return (None, x, y, w, h, label, list(hijos))
def fila(ids, x, y, w=170, h=55, gap=15):
    return [N(e, x + k * (w + gap), y, w, h) for k, e in enumerate(ids)]

V = {}

V["02 - Vista de Capa de Negocio"] = (
    fila(["b-emp", "b-org"], 560, 20, 200) +
    fila(ids(ROLES), 20, 110, 160, 50, 12) +
    [N("f-abast", 20, 210, 780, 120, fila(["p1", "p2", "p3", "p4"], 35, 250, 175, 60, 15)),
     N("f-log", 820, 210, 220, 120, [N("p5", 840, 250, 180, 60)]),
     N("f-infra", 1060, 210, 220, 120, [N("p6", 1080, 250, 180, 60)]),
     N("ev-nec", 1300, 210, 180, 50), N("ev-cie", 1300, 280, 180, 50), N("ev-fac", 1300, 350, 180, 50)] +
    fila(["s-hom", "s-abc", "s-com", "s-rec", "s-con"], 20, 380, 220, 55, 25) +
    fila(["o-exp", "o-evt", "o-ofe", "o-acta", "o-oc", "o-ctr", "o-ent", "o-fac"], 20, 480, 150, 55, 12))

V["03 - Vista de Capa de Aplicación"] = (
    fila(["i-portal", "i-api", "i-ws"], 330, 20, 230, 50, 30) +
    [N("a-srm", 230, 110, 900, 230,
       fila(ids(MOD)[:4], 250, 150, 205, 70, 15) + fila(ids(MOD)[4:], 250, 245, 205, 70, 15))] +
    fila(ids(SRV), 20, 380, 155, 60, 12) +
    [N(e, 20, 20 + k * 65, 190, 50) for k, e in enumerate(["x-ad", "x-google", "x-mail", "x-sat", "x-firma"])] +
    [N(e, 1150, 20 + k * 65, 200, 50) for k, e in enumerate(["x-erp", "x-bpm", "x-bi", "x-siem", "x-wms"])] +
    [N("x-tienda", 1150, 470, 200, 50), N("x-pagos", 1150, 540, 200, 50)])

V["04 - Vista de Capa de Datos"] = (
    fila(["o-exp", "o-evt", "o-acta", "o-ofe", "o-oc", "o-ctr", "o-ent", "o-fac"], 20, 20, 160, 55, 15) +
    fila(["d-prov", "d-cat", "d-evt", "d-sub", "d-ofe", "d-oc"], 20, 160, 190, 55, 25) +
    fila(["d-ctr", "d-fac", "d-ent", "d-ubi", "d-exi", "d-bit"], 20, 260, 190, 55, 25) +
    fila(ids(MOD), 20, 400, 160, 60, 15))

# Vista 05: cada artefacto debajo de su pod; cada nodo gestionado junto a su artefacto
cx = lambda k: 130 + k * 165  # columna de cada pod backend
pods = [N(p, cx(k), 640, 150, 65) for k, p in enumerate(ids(POD)[2:])]
arts = [N(a, cx(k), 790, 150, 50) for k, a in enumerate(ids(ART)[2:])]
V["05 - Vista de Capa de Tecnología"] = (
    [N("t-dev", 560, 20, 230, 90, [N("t-nav", 590, 50, 170, 45)]),
     N("t-net", 560, 140, 230, 50),
     N("t-loc", 20, 220, 1800, 780, [
         N("t-alb", 590, 250, 170, 55),
         N("t-eks", 60, 340, 1440, 420, [
             N("t-nsf", 440, 380, 470, 120, [N("t-ing", 470, 420, 180, 60), N("t-fe", 700, 420, 180, 60)]),
             N("t-nsb", 100, 520, 1380, 220, [N("t-gw", 600, 545, 180, 60)] + pods)]),
         *arts, N("art-gw", 1460, 790, 150, 50), N("art-fe", 1625, 790, 150, 50),
         *fila(["t-s3", "art-s3", "t-redis", "art-db", "t-rds", "t-rdsr"], 130, 880, 200, 60, 50)])] +
    fila(["ts-lb", "ts-k8s", "ts-db", "ts-cache", "ts-obj", "ts-ntp", "ts-rr"], 20, 1030, 230, 55, 20))

# Vista 06: columnas alineadas servicio -> módulo -> artefacto -> pod (trazabilidad vertical)
col = lambda k: 40 + k * 207
en_cols = lambda pares, y, h: [N(e, col(k), y, 195, h) for k, e in pares]
V["06 - Vista de Capas Integradas"] = [
    G("Motivación y estrategia (P2)", 20, 20, 1700, 110,
      fila(["id-cap-prov", "id-cap-abast", "id-cap-bod", "id-cap-bi", "id-req-ha", "id-req-sec"], 40, 50, 260, 60, 20)),
    G("Capa de negocio", 20, 150, 1700, 200,
      fila(["r-prov", "r-apr", "r-comp", "r-bod"], 300, 180, 180, 45, 30) +
      fila(ids(PROC), 40, 260, 260, 60, 20)),
    G("Capa de aplicación", 20, 370, 1700, 240,
      en_cols(enumerate(ids(SRV)), 400, 55) +
      [N("a-srm", 30, 470, 1680, 120, en_cols(enumerate(ids(MOD)), 505, 60))]),
    G("Capa de tecnología", 20, 630, 1700, 380,
      en_cols([(0, "art-auth"), (1, "art-prov"), (2, "art-cat"), (3, "art-evt"), (4, "art-sub"), (5, "art-inv"),
               (6, "art-doc"), (7, "art-rep")], 660, 50) +
      [N("t-eks", 30, 740, 1680, 160, [N("t-nsb", 40, 765, 1660, 125, en_cols(
          [(0, "t-auth"), (1, "t-sprov"), (2, "t-scat"), (3, "t-sevt"), (4, "t-ssub"), (5, "t-sinv"), (6, "t-sdoc"), (7, "t-srep")],
          795, 65))])] +
      en_cols([(0, "ts-ntp"), (1, "art-db"), (2, "t-rds"), (4, "t-redis"), (3, "t-rdsr"), (6, "t-s3")], 930, 60))]

# ---------------------------------------------------------------- serializar
def x(s):
    return escape(s, {'"': "&quot;"})

def main():
    p2 = P2.read_text(encoding="utf-8")
    p2_elems = re.search(r"<elements>(.*?)</elements>", p2, re.S).group(1)
    p2_rels = re.search(r"<relationships>(.*?)</relationships>", p2, re.S).group(1)
    p2_views = re.search(r"<diagrams>(.*?)</diagrams>", p2, re.S).group(1)
    p2_ids = set(re.findall(r'<element identifier="([^"]+)"', p2_elems))

    mis_ids = [e[0] for e in E]
    assert len(set(mis_ids)) == len(mis_ids), "IDs de elementos repetidos"
    conocidos = p2_ids | set(mis_ids)
    for t, s, d, _, _ in R:
        assert s in conocidos and d in conocidos, f"relación {t} con extremo inexistente: {s} -> {d}"

    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<model xmlns="http://www.opengroup.org/xsd/archimate/3.0/"',
           '       xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"',
           '       xsi:schemaLocation="http://www.opengroup.org/xsd/archimate/3.0/ http://www.opengroup.org/xsd/archimate/3.1/archimate3_Diagram.xsd"',
           '       identifier="id-model-srm-maestro">',
           '  <name xml:lang="es">SRM La Organización, S.A. — Modelo maestro (Actividad 1)</name>',
           '  <documentation xml:lang="es">Generado por generar_modelo_maestro.py. Une P1 (capas) y P2 (motivación y migración).</documentation>',
           '  <elements>']
    for i, t, n, d in E:
        out.append(f'    <element identifier="id-{i}" xsi:type="{t}">')
        out.append(f'      <name xml:lang="es">{x(n)}</name>')
        if d:
            out.append(f'      <documentation xml:lang="es">{x(d)}</documentation>')
        out.append('    </element>')
    out.append("    <!-- ===== Modelo de P2 (Susana) ===== -->" + p2_elems.rstrip())
    out.append('  </elements>\n  <relationships>')

    ref = lambda i: i if i in p2_ids else f"id-{i}"
    rels = {}  # (origen, destino) -> [(id, tipo)] para dibujar en vistas
    for k, (t, s, d, n, acc) in enumerate(R, 1):
        rid = f"id-p1-rel-{k}"
        rels.setdefault((ref(s), ref(d)), []).append((rid, t))
        a = f' accessType="{acc}"' if acc else ""
        if n:
            out.append(f'    <relationship identifier="{rid}" source="{ref(s)}" target="{ref(d)}" xsi:type="{t}"{a}>')
            out.append(f'      <name xml:lang="es">{x(n)}</name>\n    </relationship>')
        else:
            out.append(f'    <relationship identifier="{rid}" source="{ref(s)}" target="{ref(d)}" xsi:type="{t}"{a}/>')
    out.append("    <!-- ===== Modelo de P2 (Susana) ===== -->" + p2_rels.rstrip())
    out.append('  </relationships>\n  <views>\n    <diagrams>')

    for v, (nombre, nodos) in enumerate(V.items(), 2):
        vid = f"id-p1-view-{v}"
        en_vista, padre, lineas = {}, {}, []

        def emitir(nodo, sangria, contenedor):
            e, nx, ny, w, h, label, hijos = nodo
            nid = f"{vid}-n{len(lineas)}"
            tipo = "Container" if e is None else "Element"
            eref = "" if e is None else f' elementRef="{ref(e)}"'
            lineas.append(f'{sangria}<node identifier="{nid}"{eref} xsi:type="{tipo}" x="{nx}" y="{ny}" w="{w}" h="{h}">')
            if label:
                lineas.append(f'{sangria}  <label xml:lang="es">{x(label)}</label>')
            if e is not None:
                assert ref(e) not in en_vista, f"{e} repetido en la vista {nombre}"
                en_vista[ref(e)] = nid
                padre[ref(e)] = contenedor
            for hijo in hijos:
                emitir(hijo, sangria + "  ", ref(e) if e else contenedor)
            lineas.append(f"{sangria}</node>")

        for nodo in nodos:
            emitir(nodo, "        ", None)
        conns = []
        for (s, d), lst in rels.items():
            if s in en_vista and d in en_vista:
                for rid, t in lst:
                    # el anidamiento ya expresa composición/agregación/asignación
                    if padre.get(d) == s and t in ("Composition", "Aggregation", "Assignment"):
                        continue
                    conns.append(f'        <connection identifier="{vid}-c{len(conns)}" relationshipRef="{rid}" '
                                 f'xsi:type="Relationship" source="{en_vista[s]}" target="{en_vista[d]}"/>')
        out.append(f'      <view identifier="{vid}" xsi:type="Diagram">')
        out.append(f'        <name xml:lang="es">{x(nombre)}</name>')
        out += lineas + conns
        out.append('      </view>')
    out.append("      <!-- ===== Vistas de P2 (Susana) ===== -->" + p2_views.rstrip())
    out.append('    </diagrams>\n  </views>\n</model>\n')
    SALIDA.write_text("\n".join(out), encoding="utf-8")
    print(f"{SALIDA.name}: {len(E) + len(p2_ids)} elementos, {len(R)} relaciones de P1, {len(V) + 2} vistas")


if __name__ == "__main__":
    main()
