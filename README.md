# Proyecto Software Asistido por IA — Fase 1: Plataforma SRM

**Organización:** La Organización, S.A. (e-commerce tipo Amazon)  
**Entrega interna:** Viernes 11/12/2026, 23:00 (hora de Guatemala)  
**Entrega oficial:** Sábado 12/12/2026, 6:00 a.m. (hora de Guatemala)

---

## Integrantes y Roles

| Persona | Integrante | Rol / Responsabilidad | Carpeta principal |
|---|---|---|---|
| **P1** | Roberto | Arquitecto empresarial — Actividad 1 (ArchiMate: Negocio, Aplicación, Datos, Tecnología, Integrada + Memoria) | `actividad-1-archimate/` |
| **P2** | Susana | Coordinación, Estrategia y Cadena de Valor — Fase 0, Actividad 1 (Motivación y Migración), Actividad 2 (Cadena de valor), Fase 6 (Informe + Anexo IA + `.zip`) | `actividad-2-cadena-valor/`, `actividad-1-archimate/`, `informe/` |
| **P3** | Pakal | Procesos BPMN I + DMN — Actividad 3 (Plantilla, P1, P2, P3, tabla DMN) | `actividad-3-bpmn-camunda/` |
| **P4** | Francisco | Procesos BPMN II + Ejecución — Actividad 3 (Camunda, P4, P5, P6, despliegue e instancia completada) | `actividad-3-bpmn-camunda/` |
| **P5** | Kimberly | Arquitecto de software 4+1 — Actividad 4 (5 vistas + trazabilidad + textos) | `actividad-4-arquitectura-4mas1/` |
| **P6** | Velveth | Estilos arquitectónicos — Actividad 5 (5 estilos + tabla comparativa + recomendación) | `actividad-5-estilos-arquitectonicos/` |

---

## Estructura del Repositorio

```text
PROYECTO_PARCIAL_SA/
├── README.md                              # Guía del repositorio y flujo de trabajo
├── glosario.md                            # Vocabulario canónico obligatorio para todo el grupo
├── common.puml                            # Estilos y colores compartidos para diagramas PlantUML
├── actividad-1-archimate/                 # .archimate, .exchange.xml, 7 PNGs, memoria (3-5 pp.)
├── actividad-2-cadena-valor/              # .puml, PNG/PDF, explicación (1 pág.) + tablas
├── actividad-3-bpmn-camunda/              # 6 .bpmn, >=1 .dmn, 6 PNGs, capturas de ejecución, textos
├── actividad-4-arquitectura-4mas1/        # 5+ .puml, PNGs, tabla de trazabilidad, ~5 pp.
├── actividad-5-estilos-arquitectonicos/   # 5 componentes + 5 secuencias .puml, PNGs, 5-10 pp., tabla
├── anexo-ia/                              # Registro de prompts y correcciones por integrante
│   ├── plantilla-prompts.md
│   └── <nombre>-p<N>.md
└── informe/                               # Documento ensamblado, portada y PDF final
```

---

## Reglas

1. **Usar siempre `glosario.md`:** Todo módulo, proceso, rol, entidad e integración debe llevar exactamente el mismo nombre en las 5 actividades.
2. **Estilos PlantUML:** En cualquier archivo `.puml` dentro de una subcarpeta, incluir al inicio:
   ```plantuml
   !include ../common.puml
   ```

3. **Anexo de IA desde el minuto 1:** Copiar `anexo-ia/plantilla-prompts.md` a `anexo-ia/<tu-nombre>-p<N>.md` y registrar cada prompt junto con **qué se corrigió y por qué**.
