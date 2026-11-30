# Especificación del proyecto: Terremoto del 10 de agosto de 2026

**Estado:** propuesta técnica para revisión
**Versión del proyecto:** 2026.11.30 (`YYYY.MM.DD`); novedades en [CHANGELOG.md](../CHANGELOG.md)
**Alcance:** modernización documental y editorial del sitio, integración metodológica y reproducción de resultados
**Evento analizado:** SGC2026pqqmro, M 7.4
**Advertencia:** el contenido tiene fines técnicos y educativos. No reemplaza la NSR vigente, la microzonificación municipal aprobada ni el juicio de profesionales habilitados.

---

## 1. Propósito

El proyecto debe reunir, explicar y reproducir la información sísmica de la RNAC/SGC sobre el sismo del 10 de agosto de 2026. Cada sección debe permitir al público general comprender el contexto, al estudiante reconocer el método y al profesional identificar datos de entrada, supuestos, limitaciones y rutas de verificación.

### Objetivos

1. Integrar los datos observados, los métodos de procesamiento y los productos derivados.
2. Explicar los conceptos sísmicos sin cambiar su significado técnico.
3. Diferenciar claramente fuente oficial, análisis propio y criterio orientativo.
4. Advertir cuándo un resultado no debe usarse para diseño o toma de decisiones.
5. Mantener trazabilidad entre documentación, datos, scripts y visualizaciones.

---

## 2. Usuarios y necesidades

| Perfil | Necesidad principal | Contenido requerido |
|---|---|---|
| Ciudadano o residente | Entender qué ocurrió y qué significado tienen los datos | Resumen claro, mapas, estaciones y ejemplos |
| Estudiante | Aprender el método y reproducir cálculos | Entradas, ecuaciones, parámetros y comandos |
| Ingeniero o geólogo | Evaluar calidad, alcance y aplicabilidad | Metadatos, incertidumbre, limitaciones y referencias |
| Autoridad municipal | Consultar un punto de partida responsable | Alcance normativo, microzonificación y criterios de revisión |

---

## 3. Fuentes y jerarquía de evidencia

1. **Fuente primaria oficial:** acelerogramas, metadatos y productos distribuidos por el SGC/RNAC.
2. **Fuente normativa:** NSR vigente, microzonificaciones municipales y reglamentos aplicables.
3. **Literatura especializada:** Nigam-Jennings, métodos de procesamiento de movimiento fuerte, dinámica estructural y geotecnia.
4. **Análisis reproducible:** productos generados por `procesar_sismo.py` y `js/espectro-diseno-nsr10.js`.
5. **Interpretación orientativa:** factores de sitio, analogías geológicas y criterios preliminares que requieren confirmación local.

Toda afirmación sobre intensidad, daño o condición del suelo debe indicar su fuente y su nivel de certeza.

---

## 4. Requisitos funcionales

### RF-1. Resumen del evento

- Presentar fecha, hora UTC, magnitud, epicentro, profundidad y región tectónica.
- Indicar qué características son observadas y cuáles provienen de un modelo o interpretación.
- Explicar sin sensacionalismo la relación entre intensidad instrumental y daño observado.

### RF-2. Catálogo de estaciones

- Mostrar código, ubicación, coordenadas, distancias epicentral e hipocentral y PGA por componente.
- Mantener a CBOCA visible como registro fuente, pero marcada como no confiable.
- Excluir CBOCA de todos los resultados estadísticos y modelaciones por defecto.

### RF-3. Señales y espectros

- Conservar las señales depuradas y los espectros derivados como productos separados de los productos oficiales del SGC.
- Identificar unidades, componente EW/NS/VER, periodo, amortiguamiento y versión del procesamiento.
- Permitir comparar componentes y distinguir aproximaciones como la media geométrica EW-NS.

### RF-4. Método de procesamiento

- Documentar lectura, corrección de línea base, filtro, integración y exportación.
- Registrar los parámetros usados:
  - amortiguamiento: ζ = 5 %;
  - banda: 0.10–25 Hz;
  - método: Nigam-Jennings;
  - periodos: 0–4 s;
  - paso espectral: 0.01 s.
- Explicar qué partes del flujo no corrigen el instrumento ni el efecto local del sitio.

### RF-5. Herramienta NSR-10

- Diferenciar cálculo normativo, microzonificación disponible y espectro observado.
- Documentar el espectro elástico A.2.6 y el modo de seguridad limitada A.10.3.4.
- En seguridad limitada, usar `Ae` en lugar de `Aa` y `Av`, desactivar `R` y
  advertir que el modo solo aplica a evaluación e intervención de edificaciones
  existentes cuando A.10.9 lo permite; no aplica a edificaciones nuevas.
- No interpolar ni extrapolar datos geotécnicos fuera de su rango documentado.
- Mostrar unidades y advertencias junto al gráfico, no solamente al pie de página.
- Declarar explícitamente que el perfil F requiere estudio geotécnico.

La verificación funcional debe comprobar que el modo estándar conserva `Aa`/`Av`
y la opción de reducción por `R`, mientras que el modo A.10.3.4 presenta `Ae` y
no ofrece reducción.

### RF-6. Cálculo reproducible

- La ejecución de `python procesar_sismo.py` debe regenerar señales, espectros, metadatos y datos derivados.
- Los registros ANC adicionales se procesan individualmente con `--anc` y `--station-tag`, sin volver a ejecutar el lote principal.
- Un cambio de parámetros debe documentarse antes de reemplazar resultados publicados.
- Cada salida debe conservarse con su archivo fuente correspondiente.

### RF-7. Sismos históricos y secuencias regionales

- Contextualizar el sismo de Armenia de 1999 y los eventos de Chocó–Chaparral con sus fuentes oficiales e históricas.
- Presentar por separado los productos publicados por el SGC/INGEOMINAS y los cálculos reproducidos por el proyecto.
- Indicar la fecha de corte de los boletines de secuencia y no atribuir causalidad entre secuencias sin evidencia explícita.
- Marcar como aproximada toda curva digitalizada desde una figura y enlazar la página original.

---

## 5. Requisitos de contenido sísmico

### Glosario mínimo

- acelerograma;
- aceleración pico del suelo (PGA);
- espectro de respuesta elástico;
- pseudoaceleración (PSa);
- periodos naturales;
- atenuación;
- amplificación de sitio;
- velocidad de ondas de corte (Vs);
- Vs30;
- microzonificación;
- oscilador de un grado de libertad (SDOF);
- media geométrica horizontal;
- amortiguamiento;
- peligro sísmico;
- riesgo sísmico.

Cada término debe introducirse primero en lenguaje cotidiano y luego conservar la expresión especializada. Ejemplo: «la aceleración pico del suelo, conocida por sus siglas PGA, indica el máximo absoluto de aceleración registrado».

### Redacción recomendada

- Usar voz activa y oraciones breves.
- Explicar el procedimiento antes de la fórmula.
- Definir siglas en la primera aparición.
- Mantener el sistema de unidades y los símbolos de forma consistente.
- Usar «sismo» o «terremoto» según el contexto, sin alternar con el propósito de evitar repetición.
- Reservar los términos `amenaza`, `peligro`, `exposición`, `vulnerabilidad` y `riesgo` para su uso técnico distinguido.
- Evitar afirmaciones deterministas cuando exista incertidumbre.
- En cada conclusión incluir la frase o equivalente: «alcance y limitación de este resultado».

---

## 6. Requisitos de calidad de datos

| ID | Requisito | Criterio de aceptación |
|---|---|---|
| D-1 | Trazabilidad | Toda serie derivada apunta a su fuente y método |
| D-2 | Integridad | Cada estación completa conserva componentes EW, NS y VER o registra por qué no están disponibles |
| D-3 | Calidad | CBOCA conserva su advertencia en README, documentos, HTML y datos presentados |
| D-4 | Unidades | Salidas de aceleración indican cm/s² y g; periodos indican segundos |
| D-5 | Prohibición de usos | No se exporta CBOCA como estación representativa de Pereira |
| D-6 | Estado normativo | El sitio distingue claramente «vigente», «histórico» y «orientativo» |
| D-7 | Proveniencia histórica | Mapas, acelerogramas y espectros identifican la fuente y el tipo de producto |

---

## 7. Requisitos de interfaz

- Contenido principal disponible sin JavaScript; funciones interactivas pueden mejorar la experiencia.
- Tablas con encabezados claros, texto alternativo y desplazamiento accesible.
- Gráficos acompañados por tabla o descripción de los datos principales.
- Contraste suficiente para valores normales y alertas de calidad.
- Navegación consistente con los capítulos numerados del informe.
- Mensajes de advertencia visibles junto al dato, no solo en la documentación.
- Diseño adaptable a escritorio y dispositivos móviles.

---

## 8. Arquitectura actual

```text
SGC-Data/                 Datos fuente y metadatos de ShakeMap
SGC-Data/Historicos/      Registros y documentos fuente de sismos históricos
Espectros/                Productos oficiales SGC archivados
docs/                     Método, sitio y especificación del proyecto
output/
  senales/                Aceleraciones corregidas
  espectros/              Espectros elásticos derivados
  data/                   Datos preparados para interfaz y metadatos históricos
  figuras/                Gráficos reproducibles
tools/compile_armenia_spectra.py
                          Digitalización reproducible de espectros históricos
procesar_sismo.py         Procesamiento sísmico
_generate_index_html.py   Generación del informe HTML
js/espectro-diseno-nsr10.js
                          Cálculo interactivo NSR-10
index.html                Informe publicado
```

---

## 9. Plan de modernización

### Fase A — Assessment

- Inventariar todos los orígenes de datos y su procedencia.
- Verificar consistencia entre README, HTML, scripts y documentos técnicos.
- Clasificar afirmaciones como fuente primaria, cálculo reproducible, interpretación o normativa.
- Confirmar que CBOCA está excluida de modelaciones automáticas.

### Fase B — Plan

- Crear una matriz de revisión experto–documento–estado.
- Priorizar correcciones de precisión antes que cambios visuales.
- Separar lenguaje del público general y lenguaje especializado en bloques distintos.
- Preparar casos de prueba para procesamiento, generador HTML y espectro NSR-10.

### Fase C — Ejecución

1. Revisar nombres de variables, unidades y metadatos.
2. Humanizar títulos y párrafos sin simplificar fórmulas ni conceptos.
3. Añadir glosario y vínculos a definiciones.
4. Adjuntar advertencias de uso a estaciones y factores de sitio.
5. Regenerar el informe y verificar cada artefacto generado.
6. Ejecutar validación técnica con un especialista habilitado.

---

## 10. Criterios de aceptación

- Existe una especificación versionada y enlazada desde el README.
- Las fuentes, unidades y limitaciones aparecen junto a los resultados.
- El pipeline puede regenerar los productos desde el repositorio.
- CBOCA permanece marcada y excluida de usos estadísticos/modelaciones.
- Las explicaciones usan términos especializados definidos en contexto.
- Las advertencias normativas impiden presentar factores orientativos como diseño final.
- Los cambios documentales pasan una revisión técnica humana.

---

## 11. Validación requerida

La modernización no debe considerarse cerrada hasta contar con, como mínimo:

1. revisión de sismología y procesamiento de señales;
2. revisión de ingeniería estructural y espectros;
3. revisión geológica/geotécnica de efectos de sitio;
4. revisión normativa de referencias y vigencia de la NSR;
5. prueba de reproducción del pipeline;
6. revisión de accesibilidad y contenido del HTML.

---

## 12. Referencias existentes

- `README.md`
- `docs/metodos_procesamiento_y_espectro.md`
- `docs/guia_amplificacion_efectos_sitio.md`
- `procesar_sismo.py`
- `_generate_index_html.py`
- `js/espectro-diseno-nsr10.js`
- NSR-10 vigente y microzonificaciones municipales aplicables
