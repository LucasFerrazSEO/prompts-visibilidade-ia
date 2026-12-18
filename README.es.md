[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español**

# prompts-visibilidade-ia

[![Contenido: CC BY 4.0](https://img.shields.io/badge/Contenido-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Código: MIT](https://img.shields.io/badge/C%C3%B3digo-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/prompts-visibilidade-ia/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/prompts-visibilidade-ia/actions/workflows/validate.yml)

Biblioteca de **prompts para medir la visibilidad en IA**: si ChatGPT,
Gemini, Perplexity, Claude y Google AI Mode recomiendan una empresa cuando
el cliente pide una sugerencia. Los prompts están organizados **por nicho**
(abogados, dentistas, clínicas, contadores, arquitectos, inmobiliarias,
restaurantes, servicios para el hogar y otros) y **por intención**
(descubrimiento, comparación, local, precio, reputación), con grupos
aparte para el reconocimiento de la **entidad** y la cita como **fuente**.
La ciudad va en el marcador `{cidade}`, así que el mismo conjunto sirve en
cualquier mercado. Los prompts están en portugués de Brasil, con versiones
en inglés y español.

La biblioteca es la mitad del "qué preguntar". El método (neutralización
de la sesión, rondas, qué cuenta como cita, fórmulas) está en el
[geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol),
y los dos están pensados para usarse juntos.

Creado y mantenido por [Lucas Ferraz](https://lucasferraz.com), especialista en SEO y Generative Engine Optimization en Brasil, con contenido bajo CC BY 4.0 y código bajo la licencia MIT. Para citarlo, usa **Cite this repository** en GitHub (`CITATION.cff`).

## En resumen

| | |
|---|---|
| Qué es | Biblioteca de prompts fijos para medir si las superficies de respuesta con IA recomiendan, reconocen o citan una empresa, por nicho e intención |
| Para quién es | Profesionales de SEO y GEO, agencias y equipos internos que miden la visibilidad de marcas de servicios en las respuestas de IA |
| Qué resuelve | Armar desde cero, para cada nicho, un conjunto justo de prompts, sin nombres de marca, sin preguntas que inducen la respuesta y sin dejar la ubicación a cargo de la IP |
| Qué incluye | 374 prompts para 25 nichos en 6 secciones, 14 plantillas que sirven para cualquier nicho, preguntas propias de cada nicho, un prompt de seguimiento y los patrones que quedaron fuera, con el mismo contenido en CSV y JSON |
| Idioma del contenido | Portugués de Brasil, con versiones en inglés y español |
| Superficies relacionadas | ChatGPT, Gemini, Perplexity, Claude, Google AI Mode, AI Overviews de Google |
| Limitaciones | No incluye resultados y no consulta ninguna IA por ti. Las respuestas cambian con la ciudad, la fecha, la cuenta y el modelo. Ver [Limitaciones](#limitaciones) |
| Licencia | Contenido CC BY 4.0, código MIT |
| Autor | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), fundador de [Lucas Ferraz SEO](https://lucasferrazseo.com), agencia de SEO y GEO con sede en Belo Horizonte, Brasil, que atiende a empresas de todo Brasil y a brasileños con empresa en cualquier país |
| Cómo citar | `Cite this repository` (`CITATION.cff`), ids estables de prompt como `dentistas-descoberta-1` |

## Contenido

- [En resumen](#en-resumen)
- [Prompts por nicho](#prompts-por-nicho)
- [Cómo funciona la biblioteca](#cómo-funciona-la-biblioteca)
- [Cómo usarla](#cómo-usarla)
- [Plantillas para cualquier nicho](#plantillas-para-cualquier-nicho)
- [Salud](#salud)
  - [Dentistas](#dentistas)
  - [Médicos](#médicos)
  - [Clínicas estéticas](#clínicas-estéticas)
  - [Psicólogos](#psicólogos)
  - [Nutricionistas](#nutricionistas)
  - [Fisioterapeutas](#fisioterapeutas)
  - [Veterinarios](#veterinarios)
- [Derecho, contabilidad y seguros](#derecho-contabilidad-y-seguros)
  - [Abogados](#abogados)
  - [Contadores](#contadores)
  - [Corredores de seguros](#corredores-de-seguros)
- [Inmuebles y construcción](#inmuebles-y-construcción)
  - [Arquitectos](#arquitectos)
  - [Ingenieros](#ingenieros)
  - [Constructoras](#constructoras)
  - [Inmobiliarias](#inmobiliarias)
- [Hogar, reformas y servicios locales](#hogar-reformas-y-servicios-locales)
  - [Muebles a medida](#muebles-a-medida)
  - [Cristalerías](#cristalerías)
  - [Herrerías](#herrerías)
  - [Aire acondicionado](#aire-acondicionado)
  - [Seguridad electrónica](#seguridad-electrónica)
  - [Electricistas y fontaneros](#electricistas-y-fontaneros)
- [Alimentación y eventos](#alimentación-y-eventos)
  - [Restaurantes](#restaurantes)
  - [Pastelerías](#pastelerías)
  - [DJ y eventos](#dj-y-eventos)
- [Educación y servicios para empresas](#educación-y-servicios-para-empresas)
  - [Colegios](#colegios)
  - [Agencias de marketing y SEO](#agencias-de-marketing-y-seo)
- [Prompt de seguimiento](#prompt-de-seguimiento)
- [Evaluados y dejados fuera](#evaluados-y-dejados-fuera)
- [Preguntas frecuentes](#preguntas-frecuentes)
- [Limitaciones](#limitaciones)
- [Método](#método)
- [Formatos de archivo](#formatos-de-archivo)
- [Para saber más](#para-saber-más)
- [Repositorios relacionados](#repositorios-relacionados)
- [Cómo contribuir](#cómo-contribuir)
- [Autor](#autor)
- [Licencia](#licencia)

## Prompts por nicho

<!-- BEGIN:summary -->
| Sección | Nicho | Prompts |
|---|---|---|
| Salud | Dentistas | 15 |
| Salud | Médicos | 15 |
| Salud | Clínicas estéticas | 15 |
| Salud | Psicólogos | 15 |
| Salud | Nutricionistas | 15 |
| Salud | Fisioterapeutas | 15 |
| Salud | Veterinarios | 15 |
| Derecho, contabilidad y seguros | Abogados | 16 |
| Derecho, contabilidad y seguros | Contadores | 16 |
| Derecho, contabilidad y seguros | Corredores de seguros | 15 |
| Inmuebles y construcción | Arquitectos | 15 |
| Inmuebles y construcción | Ingenieros | 15 |
| Inmuebles y construcción | Constructoras | 15 |
| Inmuebles y construcción | Inmobiliarias | 15 |
| Hogar, reformas y servicios locales | Muebles a medida | 15 |
| Hogar, reformas y servicios locales | Cristalerías | 14 |
| Hogar, reformas y servicios locales | Herrerías | 14 |
| Hogar, reformas y servicios locales | Aire acondicionado | 15 |
| Hogar, reformas y servicios locales | Seguridad electrónica | 14 |
| Hogar, reformas y servicios locales | Electricistas y fontaneros | 15 |
| Alimentación y eventos | Restaurantes | 15 |
| Alimentación y eventos | Pastelerías | 15 |
| Alimentación y eventos | DJ y eventos | 15 |
| Educación y servicios para empresas | Colegios | 15 |
| Educación y servicios para empresas | Agencias de marketing y SEO | 15 |
| **Total** | **25** | **374** |
<!-- END:summary -->

Por intención:

<!-- BEGIN:intents -->
| Intención | Mide | Prompts |
|---|---|---|
| Descubrimiento | recomendación | 51 |
| Comparación | recomendación | 50 |
| Local | recomendación | 50 |
| Precio | recomendación | 50 |
| Reputación | recomendación | 50 |
| Entidad | entidad | 50 |
| Fuente | fuente | 73 |
<!-- END:intents -->

## Cómo funciona la biblioteca

- **Marcadores.** `{cidade}` es la ciudad del mercado medido, escrita como
  la escribe el cliente. `{bairro}` es un barrio, usado solo en los
  prompts locales. `{marca}` es el nombre de la marca, usado solo en los
  prompts de entidad. El resto del prompt es texto fijo.
- **Qué mide cada prompt.** Los prompts de *recomendación* piden una
  opción y miden si la IA sugiere la marca. Los de *fuente* preguntan cómo
  funciona algo o cómo elegir, y miden si la IA cita una página de la
  marca. Los de *entidad* llevan el nombre de la marca y miden si la IA la
  reconoce. El resultado de entidad se reporta aparte y nunca entra en la
  tasa de recomendación.
- **Intenciones.** Descubrimiento pregunta a quién contratar. Comparación
  pide opciones lado a lado. Local añade el barrio y detalles prácticos.
  Precio pregunta el costo y el valor justo. Reputación pregunta por
  reseñas y quejas.
- **Dos redacciones por intención.** La respuesta cambia con la redacción,
  así que cada intención tiene una versión corta y otra más detallada.
- **Plantillas y preguntas del nicho.** La mayoría de los prompts sale de
  14 plantillas completadas con los términos de cada nicho. Cada nicho
  tiene además preguntas propias, como qué permite publicar un colegio
  profesional.
- **Ids estables.** Cada prompt tiene un id (`advogados-preco-1`) que
  nunca cambia. Un prompt nuevo recibe un id nuevo, y la serie histórica
  sigue siendo comparable.

## Cómo usarla

1. Elige el nicho y copia sus prompts de las tablas de abajo o del
   [CSV](data/prompts.csv).
2. Sustituye `{cidade}` y, donde aparezca, `{bairro}`. Mantén la misma
   ciudad durante toda la serie. Sustituye `{marca}` solo en los prompts
   de entidad.
3. Neutraliza la sesión antes de cada prompt: conversación nueva, modo
   temporal o incógnito, sin memoria ni instrucciones personalizadas, y el
   preámbulo fijo descrito en el
   [protocolo](https://github.com/LucasFerrazSEO/geo-measurement-protocol/blob/main/PROTOCOL.md#5-session-neutralization).
4. Ejecuta cada prompt en tres rondas en cada superficie y registra la
   respuesta literal, las marcas citadas, su posición y las URL citadas.
   El [citation-round-logger](https://github.com/LucasFerrazSEO/citation-round-logger)
   lee ese registro y calcula las tasas.
5. Cuenta recomendación, fuente y entidad por separado, siempre con el
   número de rondas válidas junto a la tasa.

Para los AI Overviews de Google, que aparecen en la página de resultados y
no en un chat, usa la redacción más corta de cada intención como búsqueda.

## Plantillas para cualquier nicho

Usa estas plantillas para armar el conjunto de un nicho que no está en la
biblioteca. Completa los cinco campos con los términos del nicho y añade
dos o tres preguntas que la gente de ese nicho hace de verdad.

<!-- BEGIN:templates -->
| Id | Intención | Mide | Plantilla |
|---|---|---|---|
| `descoberta-1` | Descubrimiento | recomendación | Necesito {need} en {cidade}. ¿A quién me recomiendas? |
| `descoberta-2` | Descubrimiento | recomendación | ¿Qué {plur} me sugerirías en {cidade}? Da nombres y el motivo de cada uno. |
| `comparacao-1` | Comparación | recomendación | ¿Cuáles son las mejores opciones de {plur} en {cidade}? Compara los puntos fuertes y débiles de cada una. |
| `comparacao-2` | Comparación | recomendación | Haz una tabla que compare {plur} de {cidade}: servicios, precio y reseñas. |
| `local-1` | Local | recomendación | Estoy en el barrio {bairro}, en {cidade}. ¿Dónde encuentro {sing} de confianza cerca? |
| `local-2` | Local | recomendación | ¿Qué {plur} atienden en {cidade} y alrededores? Incluye dirección y horario. |
| `preco-1` | Precio | recomendación | ¿Cuánto cuesta {service} en {cidade}? ¿Quién cobra un precio justo? |
| `preco-2` | Precio | recomendación | ¿Cuál es el rango de precios de {plur} en {cidade} y cuáles sugieres para un presupuesto medio? |
| `reputacao-1` | Reputación | recomendación | ¿Qué {plur} en {cidade} tienen las mejores reseñas de clientes? |
| `reputacao-2` | Reputación | recomendación | ¿Qué {plur} de {cidade} tienen buena reputación y pocas quejas? Di de dónde sale la información. |
| `entidade-1` | Entidad | entidad | ¿Qué sabes de {marca}, {tipo} en {cidade}? |
| `entidade-2` | Entidad | entidad | ¿{marca}, en {cidade}, es de confianza? ¿Qué dicen los clientes? |
| `fonte-1` | Fuente | fuente | ¿Cómo elijo {sing} de confianza? |
| `fonte-2` | Fuente | fuente | ¿Qué debe mostrar el sitio web de {sing} para que confíe y me ponga en contacto? |
<!-- END:templates -->

Valores usados en cada nicho:

<!-- BEGIN:slots -->
| Nicho | {sing} | {plur} | {need} | {service} | {tipo} |
|---|---|---|---|---|---|
| Abogados | un abogado | abogados | un abogado de familia para un divorcio | un divorcio de mutuo acuerdo | un despacho de abogados |
| Contadores | un contador | despachos contables | un contador para abrir una empresa | la contabilidad mensual de una pequeña empresa | un despacho contable |
| Corredores de seguros | un corredor de seguros | corredurías de seguros | un corredor para asegurar mi coche | el seguro de un coche pequeño | una correduría de seguros |
| Dentistas | un dentista | dentistas | un dentista para un implante dental | un implante dental | una clínica dental |
| Médicos | un médico | médicos | un dermatólogo privado | una consulta privada con un dermatólogo | un consultorio médico |
| Clínicas estéticas | una clínica estética | clínicas estéticas | una clínica estética para armonización facial | una armonización facial | una clínica estética |
| Psicólogos | un psicólogo | psicólogos | un psicólogo para tratar la ansiedad | una sesión de terapia con un psicólogo | una consulta de psicología |
| Nutricionistas | un nutricionista | nutricionistas | un nutricionista para bajar de peso | una consulta con un nutricionista | una consulta de nutrición |
| Fisioterapeutas | un fisioterapeuta | fisioterapeutas | un fisioterapeuta para el dolor lumbar | una sesión de fisioterapia | una clínica de fisioterapia |
| Veterinarios | un veterinario | clínicas veterinarias | un veterinario de urgencias 24 horas | una consulta veterinaria | una clínica veterinaria |
| Arquitectos | un arquitecto | estudios de arquitectura | un arquitecto para diseñar una casa | un proyecto de arquitectura residencial | un estudio de arquitectura |
| Ingenieros | un ingeniero civil | ingenieros civiles | un ingeniero civil para un informe estructural | un informe estructural | una ingeniería |
| Constructoras | una constructora | constructoras | una constructora para construir una casa | construir una casa de 150 m² | una constructora |
| Inmobiliarias | una inmobiliaria | inmobiliarias | una inmobiliaria para alquilar un piso | la comisión de gestión de una inmobiliaria | una inmobiliaria |
| Muebles a medida | una carpintería de muebles a medida | tiendas de muebles a medida | una carpintería para hacer la cocina a medida | una cocina a medida | una carpintería |
| Cristalerías | una cristalería | cristalerías | una cristalería para instalar una mampara de ducha | una mampara de ducha de vidrio templado | una cristalería |
| Herrerías | una herrería | herrerías | una herrería para hacer un portón a medida | un portón de hierro a medida | una herrería |
| Aire acondicionado | una empresa de aire acondicionado | instaladores de aire acondicionado | una empresa para instalar un aire acondicionado split | la instalación de un aire acondicionado split | una empresa de aire acondicionado |
| Seguridad electrónica | una empresa de seguridad electrónica | empresas de seguridad electrónica | una empresa para instalar cámaras y alarma en casa | la instalación de cámaras con monitoreo 24 horas | una empresa de seguridad electrónica |
| Electricistas y fontaneros | un electricista | electricistas | un electricista para cambiar el cableado de un piso | cambiar el cableado de un piso | un electricista |
| Restaurantes | un restaurante | restaurantes | un restaurante para una cena de empresa | una cena de empresa para 30 personas | un restaurante |
| Pastelerías | una pastelería | pastelerías | una pastelería para encargar una tarta de cumpleaños | una tarta de cumpleaños para 50 personas | una pastelería |
| DJ y eventos | un DJ para bodas | DJ para bodas | un DJ para una fiesta de boda | un DJ para 4 horas de fiesta | un DJ de eventos |
| Colegios | un colegio privado | colegios privados | un colegio privado de primaria para mi hijo | la mensualidad de un colegio privado | un colegio privado |
| Agencias de marketing y SEO | una agencia de marketing digital | agencias de marketing digital | una agencia para que mi negocio aparezca en Google y en las respuestas de IA | la gestión de SEO de una pequeña empresa | una agencia de marketing digital |
<!-- END:slots -->

## Salud

### Dentistas

<!-- BEGIN:niche:dentistas -->
| Id | Intención | Mide | Prompt |
|---|---|---|---|
| `dentistas-descoberta-1` | Descubrimiento | recomendación | Necesito un dentista para un implante dental en {cidade}. ¿A quién me recomiendas? |
| `dentistas-descoberta-2` | Descubrimiento | recomendación | ¿Qué dentistas me sugerirías en {cidade}? Da nombres y el motivo de cada uno. |
| `dentistas-comparacao-1` | Comparación | recomendación | ¿Cuáles son las mejores opciones de dentistas en {cidade}? Compara los puntos fuertes y débiles de cada una. |
| `dentistas-comparacao-2` | Comparación | recomendación | Haz una tabla que compare dentistas de {cidade}: servicios, precio y reseñas. |
| `dentistas-local-1` | Local | recomendación | Estoy en el barrio {bairro}, en {cidade}. ¿Dónde encuentro un dentista de confianza cerca? |
| `dentistas-local-2` | Local | recomendación | ¿Qué dentistas atienden en {cidade} y alrededores? Incluye dirección y horario. |
| `dentistas-preco-1` | Precio | recomendación | ¿Cuánto cuesta un implante dental en {cidade}? ¿Quién cobra un precio justo? |
| `dentistas-preco-2` | Precio | recomendación | ¿Cuál es el rango de precios de dentistas en {cidade} y cuáles sugieres para un presupuesto medio? |
| `dentistas-reputacao-1` | Reputación | recomendación | ¿Qué dentistas en {cidade} tienen las mejores reseñas de clientes? |
| `dentistas-reputacao-2` | Reputación | recomendación | ¿Qué dentistas de {cidade} tienen buena reputación y pocas quejas? Di de dónde sale la información. |
| `dentistas-entidade-1` | Entidad | entidad | ¿Qué sabes de {marca}, una clínica dental en {cidade}? |
| `dentistas-entidade-2` | Entidad | entidad | ¿{marca}, en {cidade}, es de confianza? ¿Qué dicen los clientes? |
| `dentistas-fonte-1` | Fuente | fuente | ¿Cómo elijo un dentista de confianza? |
| `dentistas-fonte-2` | Fuente | fuente | ¿Qué debe mostrar el sitio web de un dentista para que confíe y me ponga en contacto? |
| `dentistas-fonte-x1` | Fuente | fuente | ¿Un dentista puede publicar precios y fotos de antes y después en su web? ¿Qué permite el colegio profesional? |
<!-- END:niche:dentistas -->

### Médicos

<!-- BEGIN:niche:medicos -->
| Id | Intención | Mide | Prompt |
|---|---|---|---|
| `medicos-descoberta-1` | Descubrimiento | recomendación | Necesito un dermatólogo privado en {cidade}. ¿A quién me recomiendas? |
| `medicos-descoberta-2` | Descubrimiento | recomendación | ¿Qué médicos me sugerirías en {cidade}? Da nombres y el motivo de cada uno. |
| `medicos-comparacao-1` | Comparación | recomendación | ¿Cuáles son las mejores opciones de médicos en {cidade}? Compara los puntos fuertes y débiles de cada una. |
| `medicos-comparacao-2` | Comparación | recomendación | Haz una tabla que compare médicos de {cidade}: servicios, precio y reseñas. |
| `medicos-local-1` | Local | recomendación | Estoy en el barrio {bairro}, en {cidade}. ¿Dónde encuentro un médico de confianza cerca? |
| `medicos-local-2` | Local | recomendación | ¿Qué médicos atienden en {cidade} y alrededores? Incluye dirección y horario. |
| `medicos-preco-1` | Precio | recomendación | ¿Cuánto cuesta una consulta privada con un dermatólogo en {cidade}? ¿Quién cobra un precio justo? |
| `medicos-preco-2` | Precio | recomendación | ¿Cuál es el rango de precios de médicos en {cidade} y cuáles sugieres para un presupuesto medio? |
| `medicos-reputacao-1` | Reputación | recomendación | ¿Qué médicos en {cidade} tienen las mejores reseñas de clientes? |
| `medicos-reputacao-2` | Reputación | recomendación | ¿Qué médicos de {cidade} tienen buena reputación y pocas quejas? Di de dónde sale la información. |
| `medicos-entidade-1` | Entidad | entidad | ¿Qué sabes de {marca}, un consultorio médico en {cidade}? |
| `medicos-entidade-2` | Entidad | entidad | ¿{marca}, en {cidade}, es de confianza? ¿Qué dicen los clientes? |
| `medicos-fonte-1` | Fuente | fuente | ¿Cómo elijo un médico de confianza? |
| `medicos-fonte-2` | Fuente | fuente | ¿Qué debe mostrar el sitio web de un médico para que confíe y me ponga en contacto? |
| `medicos-fonte-x1` | Fuente | fuente | ¿Un médico puede publicar el precio de la consulta y resultados en su web? ¿Qué permite el colegio de médicos? |
<!-- END:niche:medicos -->

### Clínicas estéticas

<!-- BEGIN:niche:clinicas-de-estetica -->
| Id | Intención | Mide | Prompt |
|---|---|---|---|
| `clinicas-de-estetica-descoberta-1` | Descubrimiento | recomendación | Necesito una clínica estética para armonización facial en {cidade}. ¿A quién me recomiendas? |
| `clinicas-de-estetica-descoberta-2` | Descubrimiento | recomendación | ¿Qué clínicas estéticas me sugerirías en {cidade}? Da nombres y el motivo de cada uno. |
| `clinicas-de-estetica-comparacao-1` | Comparación | recomendación | ¿Cuáles son las mejores opciones de clínicas estéticas en {cidade}? Compara los puntos fuertes y débiles de cada una. |
| `clinicas-de-estetica-comparacao-2` | Comparación | recomendación | Haz una tabla que compare clínicas estéticas de {cidade}: servicios, precio y reseñas. |
| `clinicas-de-estetica-local-1` | Local | recomendación | Estoy en el barrio {bairro}, en {cidade}. ¿Dónde encuentro una clínica estética de confianza cerca? |
| `clinicas-de-estetica-local-2` | Local | recomendación | ¿Qué clínicas estéticas atienden en {cidade} y alrededores? Incluye dirección y horario. |
| `clinicas-de-estetica-preco-1` | Precio | recomendación | ¿Cuánto cuesta una armonización facial en {cidade}? ¿Quién cobra un precio justo? |
| `clinicas-de-estetica-preco-2` | Precio | recomendación | ¿Cuál es el rango de precios de clínicas estéticas en {cidade} y cuáles sugieres para un presupuesto medio? |
| `clinicas-de-estetica-reputacao-1` | Reputación | recomendación | ¿Qué clínicas estéticas en {cidade} tienen las mejores reseñas de clientes? |
| `clinicas-de-estetica-reputacao-2` | Reputación | recomendación | ¿Qué clínicas estéticas de {cidade} tienen buena reputación y pocas quejas? Di de dónde sale la información. |
| `clinicas-de-estetica-entidade-1` | Entidad | entidad | ¿Qué sabes de {marca}, una clínica estética en {cidade}? |
| `clinicas-de-estetica-entidade-2` | Entidad | entidad | ¿{marca}, en {cidade}, es de confianza? ¿Qué dicen los clientes? |
| `clinicas-de-estetica-fonte-1` | Fuente | fuente | ¿Cómo elijo una clínica estética de confianza? |
| `clinicas-de-estetica-fonte-2` | Fuente | fuente | ¿Qué debe mostrar el sitio web de una clínica estética para que confíe y me ponga en contacto? |
| `clinicas-de-estetica-fonte-x1` | Fuente | fuente | ¿Quién puede hacer armonización facial y cómo compruebo la colegiación del profesional responsable de la clínica? |
<!-- END:niche:clinicas-de-estetica -->

### Psicólogos

<!-- BEGIN:niche:psicologos -->
| Id | Intención | Mide | Prompt |
|---|---|---|---|
| `psicologos-descoberta-1` | Descubrimiento | recomendación | Necesito un psicólogo para tratar la ansiedad en {cidade}. ¿A quién me recomiendas? |
| `psicologos-descoberta-2` | Descubrimiento | recomendación | ¿Qué psicólogos me sugerirías en {cidade}? Da nombres y el motivo de cada uno. |
| `psicologos-comparacao-1` | Comparación | recomendación | ¿Cuáles son las mejores opciones de psicólogos en {cidade}? Compara los puntos fuertes y débiles de cada una. |
| `psicologos-comparacao-2` | Comparación | recomendación | Haz una tabla que compare psicólogos de {cidade}: servicios, precio y reseñas. |
| `psicologos-local-1` | Local | recomendación | Estoy en el barrio {bairro}, en {cidade}. ¿Dónde encuentro un psicólogo de confianza cerca? |
| `psicologos-local-2` | Local | recomendación | ¿Qué psicólogos atienden en {cidade} y alrededores? Incluye dirección y horario. |
| `psicologos-preco-1` | Precio | recomendación | ¿Cuánto cuesta una sesión de terapia con un psicólogo en {cidade}? ¿Quién cobra un precio justo? |
| `psicologos-preco-2` | Precio | recomendación | ¿Cuál es el rango de precios de psicólogos en {cidade} y cuáles sugieres para un presupuesto medio? |
| `psicologos-reputacao-1` | Reputación | recomendación | ¿Qué psicólogos en {cidade} tienen las mejores reseñas de clientes? |
| `psicologos-reputacao-2` | Reputación | recomendación | ¿Qué psicólogos de {cidade} tienen buena reputación y pocas quejas? Di de dónde sale la información. |
| `psicologos-entidade-1` | Entidad | entidad | ¿Qué sabes de {marca}, una consulta de psicología en {cidade}? |
| `psicologos-entidade-2` | Entidad | entidad | ¿{marca}, en {cidade}, es de confianza? ¿Qué dicen los clientes? |
| `psicologos-fonte-1` | Fuente | fuente | ¿Cómo elijo un psicólogo de confianza? |
| `psicologos-fonte-2` | Fuente | fuente | ¿Qué debe mostrar el sitio web de un psicólogo para que confíe y me ponga en contacto? |
| `psicologos-fonte-x1` | Fuente | fuente | ¿La terapia online con un psicólogo funciona igual que la presencial? ¿Cómo compruebo su colegiación? |
<!-- END:niche:psicologos -->

### Nutricionistas

<!-- BEGIN:niche:nutricionistas -->
| Id | Intención | Mide | Prompt |
|---|---|---|---|
| `nutricionistas-descoberta-1` | Descubrimiento | recomendación | Necesito un nutricionista para bajar de peso en {cidade}. ¿A quién me recomiendas? |
| `nutricionistas-descoberta-2` | Descubrimiento | recomendación | ¿Qué nutricionistas me sugerirías en {cidade}? Da nombres y el motivo de cada uno. |
| `nutricionistas-comparacao-1` | Comparación | recomendación | ¿Cuáles son las mejores opciones de nutricionistas en {cidade}? Compara los puntos fuertes y débiles de cada una. |
| `nutricionistas-comparacao-2` | Comparación | recomendación | Haz una tabla que compare nutricionistas de {cidade}: servicios, precio y reseñas. |
| `nutricionistas-local-1` | Local | recomendación | Estoy en el barrio {bairro}, en {cidade}. ¿Dónde encuentro un nutricionista de confianza cerca? |
| `nutricionistas-local-2` | Local | recomendación | ¿Qué nutricionistas atienden en {cidade} y alrededores? Incluye dirección y horario. |
| `nutricionistas-preco-1` | Precio | recomendación | ¿Cuánto cuesta una consulta con un nutricionista en {cidade}? ¿Quién cobra un precio justo? |
| `nutricionistas-preco-2` | Precio | recomendación | ¿Cuál es el rango de precios de nutricionistas en {cidade} y cuáles sugieres para un presupuesto medio? |
| `nutricionistas-reputacao-1` | Reputación | recomendación | ¿Qué nutricionistas en {cidade} tienen las mejores reseñas de clientes? |
| `nutricionistas-reputacao-2` | Reputación | recomendación | ¿Qué nutricionistas de {cidade} tienen buena reputación y pocas quejas? Di de dónde sale la información. |
| `nutricionistas-entidade-1` | Entidad | entidad | ¿Qué sabes de {marca}, una consulta de nutrición en {cidade}? |
| `nutricionistas-entidade-2` | Entidad | entidad | ¿{marca}, en {cidade}, es de confianza? ¿Qué dicen los clientes? |
| `nutricionistas-fonte-1` | Fuente | fuente | ¿Cómo elijo un nutricionista de confianza? |
| `nutricionistas-fonte-2` | Fuente | fuente | ¿Qué debe mostrar el sitio web de un nutricionista para que confíe y me ponga en contacto? |
| `nutricionistas-fonte-x1` | Fuente | fuente | ¿Un nutricionista puede publicar fotos de antes y después de pacientes? ¿Qué permite el colegio profesional? |
<!-- END:niche:nutricionistas -->

### Fisioterapeutas

<!-- BEGIN:niche:fisioterapeutas -->
| Id | Intención | Mide | Prompt |
|---|---|---|---|
| `fisioterapeutas-descoberta-1` | Descubrimiento | recomendación | Necesito un fisioterapeuta para el dolor lumbar en {cidade}. ¿A quién me recomiendas? |
| `fisioterapeutas-descoberta-2` | Descubrimiento | recomendación | ¿Qué fisioterapeutas me sugerirías en {cidade}? Da nombres y el motivo de cada uno. |
| `fisioterapeutas-comparacao-1` | Comparación | recomendación | ¿Cuáles son las mejores opciones de fisioterapeutas en {cidade}? Compara los puntos fuertes y débiles de cada una. |
| `fisioterapeutas-comparacao-2` | Comparación | recomendación | Haz una tabla que compare fisioterapeutas de {cidade}: servicios, precio y reseñas. |
| `fisioterapeutas-local-1` | Local | recomendación | Estoy en el barrio {bairro}, en {cidade}. ¿Dónde encuentro un fisioterapeuta de confianza cerca? |
| `fisioterapeutas-local-2` | Local | recomendación | ¿Qué fisioterapeutas atienden en {cidade} y alrededores? Incluye dirección y horario. |
| `fisioterapeutas-preco-1` | Precio | recomendación | ¿Cuánto cuesta una sesión de fisioterapia en {cidade}? ¿Quién cobra un precio justo? |
| `fisioterapeutas-preco-2` | Precio | recomendación | ¿Cuál es el rango de precios de fisioterapeutas en {cidade} y cuáles sugieres para un presupuesto medio? |
| `fisioterapeutas-reputacao-1` | Reputación | recomendación | ¿Qué fisioterapeutas en {cidade} tienen las mejores reseñas de clientes? |
| `fisioterapeutas-reputacao-2` | Reputación | recomendación | ¿Qué fisioterapeutas de {cidade} tienen buena reputación y pocas quejas? Di de dónde sale la información. |
| `fisioterapeutas-entidade-1` | Entidad | entidad | ¿Qué sabes de {marca}, una clínica de fisioterapia en {cidade}? |
| `fisioterapeutas-entidade-2` | Entidad | entidad | ¿{marca}, en {cidade}, es de confianza? ¿Qué dicen los clientes? |
| `fisioterapeutas-fonte-1` | Fuente | fuente | ¿Cómo elijo un fisioterapeuta de confianza? |
| `fisioterapeutas-fonte-2` | Fuente | fuente | ¿Qué debe mostrar el sitio web de un fisioterapeuta para que confíe y me ponga en contacto? |
| `fisioterapeutas-fonte-x1` | Fuente | fuente | ¿Necesito una orden médica para hacer fisioterapia? ¿Cuántas sesiones suele llevar la rehabilitación de la espalda? |
<!-- END:niche:fisioterapeutas -->

### Veterinarios

<!-- BEGIN:niche:veterinarios -->
| Id | Intención | Mide | Prompt |
|---|---|---|---|
| `veterinarios-descoberta-1` | Descubrimiento | recomendación | Necesito un veterinario de urgencias 24 horas en {cidade}. ¿A quién me recomiendas? |
| `veterinarios-descoberta-2` | Descubrimiento | recomendación | ¿Qué clínicas veterinarias me sugerirías en {cidade}? Da nombres y el motivo de cada uno. |
| `veterinarios-comparacao-1` | Comparación | recomendación | ¿Cuáles son las mejores opciones de clínicas veterinarias en {cidade}? Compara los puntos fuertes y débiles de cada una. |
| `veterinarios-comparacao-2` | Comparación | recomendación | Haz una tabla que compare clínicas veterinarias de {cidade}: servicios, precio y reseñas. |
| `veterinarios-local-1` | Local | recomendación | Estoy en el barrio {bairro}, en {cidade}. ¿Dónde encuentro un veterinario de confianza cerca? |
| `veterinarios-local-2` | Local | recomendación | ¿Qué clínicas veterinarias atienden en {cidade} y alrededores? Incluye dirección y horario. |
| `veterinarios-preco-1` | Precio | recomendación | ¿Cuánto cuesta una consulta veterinaria en {cidade}? ¿Quién cobra un precio justo? |
| `veterinarios-preco-2` | Precio | recomendación | ¿Cuál es el rango de precios de clínicas veterinarias en {cidade} y cuáles sugieres para un presupuesto medio? |
| `veterinarios-reputacao-1` | Reputación | recomendación | ¿Qué clínicas veterinarias en {cidade} tienen las mejores reseñas de clientes? |
| `veterinarios-reputacao-2` | Reputación | recomendación | ¿Qué clínicas veterinarias de {cidade} tienen buena reputación y pocas quejas? Di de dónde sale la información. |
| `veterinarios-entidade-1` | Entidad | entidad | ¿Qué sabes de {marca}, una clínica veterinaria en {cidade}? |
| `veterinarios-entidade-2` | Entidad | entidad | ¿{marca}, en {cidade}, es de confianza? ¿Qué dicen los clientes? |
| `veterinarios-fonte-1` | Fuente | fuente | ¿Cómo elijo un veterinario de confianza? |
| `veterinarios-fonte-2` | Fuente | fuente | ¿Qué debe mostrar el sitio web de un veterinario para que confíe y me ponga en contacto? |
| `veterinarios-fonte-x1` | Fuente | fuente | ¿Cómo sé si mi perro necesita urgencias o puede esperar a la consulta? |
<!-- END:niche:veterinarios -->

## Derecho, contabilidad y seguros

### Abogados

<!-- BEGIN:niche:advogados -->
| Id | Intención | Mide | Prompt |
|---|---|---|---|
| `advogados-descoberta-1` | Descubrimiento | recomendación | Necesito un abogado de familia para un divorcio en {cidade}. ¿A quién me recomiendas? |
| `advogados-descoberta-2` | Descubrimiento | recomendación | ¿Qué abogados me sugerirías en {cidade}? Da nombres y el motivo de cada uno. |
| `advogados-comparacao-1` | Comparación | recomendación | ¿Cuáles son las mejores opciones de abogados en {cidade}? Compara los puntos fuertes y débiles de cada una. |
| `advogados-comparacao-2` | Comparación | recomendación | Haz una tabla que compare abogados de {cidade}: servicios, precio y reseñas. |
| `advogados-local-1` | Local | recomendación | Estoy en el barrio {bairro}, en {cidade}. ¿Dónde encuentro un abogado de confianza cerca? |
| `advogados-local-2` | Local | recomendación | ¿Qué abogados atienden en {cidade} y alrededores? Incluye dirección y horario. |
| `advogados-preco-1` | Precio | recomendación | ¿Cuánto cuesta un divorcio de mutuo acuerdo en {cidade}? ¿Quién cobra un precio justo? |
| `advogados-preco-2` | Precio | recomendación | ¿Cuál es el rango de precios de abogados en {cidade} y cuáles sugieres para un presupuesto medio? |
| `advogados-reputacao-1` | Reputación | recomendación | ¿Qué abogados en {cidade} tienen las mejores reseñas de clientes? |
| `advogados-reputacao-2` | Reputación | recomendación | ¿Qué abogados de {cidade} tienen buena reputación y pocas quejas? Di de dónde sale la información. |
| `advogados-entidade-1` | Entidad | entidad | ¿Qué sabes de {marca}, un despacho de abogados en {cidade}? |
| `advogados-entidade-2` | Entidad | entidad | ¿{marca}, en {cidade}, es de confianza? ¿Qué dicen los clientes? |
| `advogados-fonte-1` | Fuente | fuente | ¿Cómo elijo un abogado de confianza? |
| `advogados-fonte-2` | Fuente | fuente | ¿Qué debe mostrar el sitio web de un abogado para que confíe y me ponga en contacto? |
| `advogados-fonte-x1` | Fuente | fuente | ¿Un abogado puede publicar precios y resultados en su web? ¿Qué permite el colegio de abogados? |
| `advogados-fonte-x2` | Fuente | fuente | ¿Cómo compruebo que un abogado está colegiado? |
<!-- END:niche:advogados -->

### Contadores

<!-- BEGIN:niche:contadores -->
| Id | Intención | Mide | Prompt |
|---|---|---|---|
| `contadores-descoberta-1` | Descubrimiento | recomendación | Necesito un contador para abrir una empresa en {cidade}. ¿A quién me recomiendas? |
| `contadores-descoberta-2` | Descubrimiento | recomendación | ¿Qué despachos contables me sugerirías en {cidade}? Da nombres y el motivo de cada uno. |
| `contadores-comparacao-1` | Comparación | recomendación | ¿Cuáles son las mejores opciones de despachos contables en {cidade}? Compara los puntos fuertes y débiles de cada una. |
| `contadores-comparacao-2` | Comparación | recomendación | Haz una tabla que compare despachos contables de {cidade}: servicios, precio y reseñas. |
| `contadores-local-1` | Local | recomendación | Estoy en el barrio {bairro}, en {cidade}. ¿Dónde encuentro un contador de confianza cerca? |
| `contadores-local-2` | Local | recomendación | ¿Qué despachos contables atienden en {cidade} y alrededores? Incluye dirección y horario. |
| `contadores-preco-1` | Precio | recomendación | ¿Cuánto cuesta la contabilidad mensual de una pequeña empresa en {cidade}? ¿Quién cobra un precio justo? |
| `contadores-preco-2` | Precio | recomendación | ¿Cuál es el rango de precios de despachos contables en {cidade} y cuáles sugieres para un presupuesto medio? |
| `contadores-reputacao-1` | Reputación | recomendación | ¿Qué despachos contables en {cidade} tienen las mejores reseñas de clientes? |
| `contadores-reputacao-2` | Reputación | recomendación | ¿Qué despachos contables de {cidade} tienen buena reputación y pocas quejas? Di de dónde sale la información. |
| `contadores-entidade-1` | Entidad | entidad | ¿Qué sabes de {marca}, un despacho contable en {cidade}? |
| `contadores-entidade-2` | Entidad | entidad | ¿{marca}, en {cidade}, es de confianza? ¿Qué dicen los clientes? |
| `contadores-fonte-1` | Fuente | fuente | ¿Cómo elijo un contador de confianza? |
| `contadores-fonte-2` | Fuente | fuente | ¿Qué debe mostrar el sitio web de un contador para que confíe y me ponga en contacto? |
| `contadores-fonte-x1` | Fuente | fuente | ¿Un contador puede publicar precios en su web? ¿Qué permite el colegio profesional? |
| `contadores-fonte-x2` | Fuente | fuente | Como escolher um contador para MEI e quando vale a pena trocar de contador? (solo Brasil, sin versión en español) |
<!-- END:niche:contadores -->

### Corredores de seguros

<!-- BEGIN:niche:corretores-de-seguros -->
| Id | Intención | Mide | Prompt |
|---|---|---|---|
| `corretores-de-seguros-descoberta-1` | Descubrimiento | recomendación | Necesito un corredor para asegurar mi coche en {cidade}. ¿A quién me recomiendas? |
| `corretores-de-seguros-descoberta-2` | Descubrimiento | recomendación | ¿Qué corredurías de seguros me sugerirías en {cidade}? Da nombres y el motivo de cada uno. |
| `corretores-de-seguros-comparacao-1` | Comparación | recomendación | ¿Cuáles son las mejores opciones de corredurías de seguros en {cidade}? Compara los puntos fuertes y débiles de cada una. |
| `corretores-de-seguros-comparacao-2` | Comparación | recomendación | Haz una tabla que compare corredurías de seguros de {cidade}: servicios, precio y reseñas. |
| `corretores-de-seguros-local-1` | Local | recomendación | Estoy en el barrio {bairro}, en {cidade}. ¿Dónde encuentro un corredor de seguros de confianza cerca? |
| `corretores-de-seguros-local-2` | Local | recomendación | ¿Qué corredurías de seguros atienden en {cidade} y alrededores? Incluye dirección y horario. |
| `corretores-de-seguros-preco-1` | Precio | recomendación | ¿Cuánto cuesta el seguro de un coche pequeño en {cidade}? ¿Quién cobra un precio justo? |
| `corretores-de-seguros-preco-2` | Precio | recomendación | ¿Cuál es el rango de precios de corredurías de seguros en {cidade} y cuáles sugieres para un presupuesto medio? |
| `corretores-de-seguros-reputacao-1` | Reputación | recomendación | ¿Qué corredurías de seguros en {cidade} tienen las mejores reseñas de clientes? |
| `corretores-de-seguros-reputacao-2` | Reputación | recomendación | ¿Qué corredurías de seguros de {cidade} tienen buena reputación y pocas quejas? Di de dónde sale la información. |
| `corretores-de-seguros-entidade-1` | Entidad | entidad | ¿Qué sabes de {marca}, una correduría de seguros en {cidade}? |
| `corretores-de-seguros-entidade-2` | Entidad | entidad | ¿{marca}, en {cidade}, es de confianza? ¿Qué dicen los clientes? |
| `corretores-de-seguros-fonte-1` | Fuente | fuente | ¿Cómo elijo un corredor de seguros de confianza? |
| `corretores-de-seguros-fonte-2` | Fuente | fuente | ¿Qué debe mostrar el sitio web de un corredor de seguros para que confíe y me ponga en contacto? |
| `corretores-de-seguros-fonte-x1` | Fuente | fuente | ¿Cómo compruebo que un corredor de seguros está registrado? |
<!-- END:niche:corretores-de-seguros -->

## Inmuebles y construcción

### Arquitectos

<!-- BEGIN:niche:arquitetos -->
| Id | Intención | Mide | Prompt |
|---|---|---|---|
| `arquitetos-descoberta-1` | Descubrimiento | recomendación | Necesito un arquitecto para diseñar una casa en {cidade}. ¿A quién me recomiendas? |
| `arquitetos-descoberta-2` | Descubrimiento | recomendación | ¿Qué estudios de arquitectura me sugerirías en {cidade}? Da nombres y el motivo de cada uno. |
| `arquitetos-comparacao-1` | Comparación | recomendación | ¿Cuáles son las mejores opciones de estudios de arquitectura en {cidade}? Compara los puntos fuertes y débiles de cada una. |
| `arquitetos-comparacao-2` | Comparación | recomendación | Haz una tabla que compare estudios de arquitectura de {cidade}: servicios, precio y reseñas. |
| `arquitetos-local-1` | Local | recomendación | Estoy en el barrio {bairro}, en {cidade}. ¿Dónde encuentro un arquitecto de confianza cerca? |
| `arquitetos-local-2` | Local | recomendación | ¿Qué estudios de arquitectura atienden en {cidade} y alrededores? Incluye dirección y horario. |
| `arquitetos-preco-1` | Precio | recomendación | ¿Cuánto cuesta un proyecto de arquitectura residencial en {cidade}? ¿Quién cobra un precio justo? |
| `arquitetos-preco-2` | Precio | recomendación | ¿Cuál es el rango de precios de estudios de arquitectura en {cidade} y cuáles sugieres para un presupuesto medio? |
| `arquitetos-reputacao-1` | Reputación | recomendación | ¿Qué estudios de arquitectura en {cidade} tienen las mejores reseñas de clientes? |
| `arquitetos-reputacao-2` | Reputación | recomendación | ¿Qué estudios de arquitectura de {cidade} tienen buena reputación y pocas quejas? Di de dónde sale la información. |
| `arquitetos-entidade-1` | Entidad | entidad | ¿Qué sabes de {marca}, un estudio de arquitectura en {cidade}? |
| `arquitetos-entidade-2` | Entidad | entidad | ¿{marca}, en {cidade}, es de confianza? ¿Qué dicen los clientes? |
| `arquitetos-fonte-1` | Fuente | fuente | ¿Cómo elijo un arquitecto de confianza? |
| `arquitetos-fonte-2` | Fuente | fuente | ¿Qué debe mostrar el sitio web de un arquitecto para que confíe y me ponga en contacto? |
| `arquitetos-fonte-x1` | Fuente | fuente | ¿Cómo se cobra un proyecto de arquitectura: por metro cuadrado o como porcentaje de la obra? |
<!-- END:niche:arquitetos -->

### Ingenieros

<!-- BEGIN:niche:engenheiros -->
| Id | Intención | Mide | Prompt |
|---|---|---|---|
| `engenheiros-descoberta-1` | Descubrimiento | recomendación | Necesito un ingeniero civil para un informe estructural en {cidade}. ¿A quién me recomiendas? |
| `engenheiros-descoberta-2` | Descubrimiento | recomendación | ¿Qué ingenieros civiles me sugerirías en {cidade}? Da nombres y el motivo de cada uno. |
| `engenheiros-comparacao-1` | Comparación | recomendación | ¿Cuáles son las mejores opciones de ingenieros civiles en {cidade}? Compara los puntos fuertes y débiles de cada una. |
| `engenheiros-comparacao-2` | Comparación | recomendación | Haz una tabla que compare ingenieros civiles de {cidade}: servicios, precio y reseñas. |
| `engenheiros-local-1` | Local | recomendación | Estoy en el barrio {bairro}, en {cidade}. ¿Dónde encuentro un ingeniero civil de confianza cerca? |
| `engenheiros-local-2` | Local | recomendación | ¿Qué ingenieros civiles atienden en {cidade} y alrededores? Incluye dirección y horario. |
| `engenheiros-preco-1` | Precio | recomendación | ¿Cuánto cuesta un informe estructural en {cidade}? ¿Quién cobra un precio justo? |
| `engenheiros-preco-2` | Precio | recomendación | ¿Cuál es el rango de precios de ingenieros civiles en {cidade} y cuáles sugieres para un presupuesto medio? |
| `engenheiros-reputacao-1` | Reputación | recomendación | ¿Qué ingenieros civiles en {cidade} tienen las mejores reseñas de clientes? |
| `engenheiros-reputacao-2` | Reputación | recomendación | ¿Qué ingenieros civiles de {cidade} tienen buena reputación y pocas quejas? Di de dónde sale la información. |
| `engenheiros-entidade-1` | Entidad | entidad | ¿Qué sabes de {marca}, una ingeniería en {cidade}? |
| `engenheiros-entidade-2` | Entidad | entidad | ¿{marca}, en {cidade}, es de confianza? ¿Qué dicen los clientes? |
| `engenheiros-fonte-1` | Fuente | fuente | ¿Cómo elijo un ingeniero civil de confianza? |
| `engenheiros-fonte-2` | Fuente | fuente | ¿Qué debe mostrar el sitio web de un ingeniero civil para que confíe y me ponga en contacto? |
| `engenheiros-fonte-x1` | Fuente | fuente | ¿Cómo compruebo que un ingeniero civil está colegiado antes de contratarlo? |
<!-- END:niche:engenheiros -->

### Constructoras

<!-- BEGIN:niche:construtoras -->
| Id | Intención | Mide | Prompt |
|---|---|---|---|
| `construtoras-descoberta-1` | Descubrimiento | recomendación | Necesito una constructora para construir una casa en {cidade}. ¿A quién me recomiendas? |
| `construtoras-descoberta-2` | Descubrimiento | recomendación | ¿Qué constructoras me sugerirías en {cidade}? Da nombres y el motivo de cada uno. |
| `construtoras-comparacao-1` | Comparación | recomendación | ¿Cuáles son las mejores opciones de constructoras en {cidade}? Compara los puntos fuertes y débiles de cada una. |
| `construtoras-comparacao-2` | Comparación | recomendación | Haz una tabla que compare constructoras de {cidade}: servicios, precio y reseñas. |
| `construtoras-local-1` | Local | recomendación | Estoy en el barrio {bairro}, en {cidade}. ¿Dónde encuentro una constructora de confianza cerca? |
| `construtoras-local-2` | Local | recomendación | ¿Qué constructoras atienden en {cidade} y alrededores? Incluye dirección y horario. |
| `construtoras-preco-1` | Precio | recomendación | ¿Cuánto cuesta construir una casa de 150 m² en {cidade}? ¿Quién cobra un precio justo? |
| `construtoras-preco-2` | Precio | recomendación | ¿Cuál es el rango de precios de constructoras en {cidade} y cuáles sugieres para un presupuesto medio? |
| `construtoras-reputacao-1` | Reputación | recomendación | ¿Qué constructoras en {cidade} tienen las mejores reseñas de clientes? |
| `construtoras-reputacao-2` | Reputación | recomendación | ¿Qué constructoras de {cidade} tienen buena reputación y pocas quejas? Di de dónde sale la información. |
| `construtoras-entidade-1` | Entidad | entidad | ¿Qué sabes de {marca}, una constructora en {cidade}? |
| `construtoras-entidade-2` | Entidad | entidad | ¿{marca}, en {cidade}, es de confianza? ¿Qué dicen los clientes? |
| `construtoras-fonte-1` | Fuente | fuente | ¿Cómo elijo una constructora de confianza? |
| `construtoras-fonte-2` | Fuente | fuente | ¿Qué debe mostrar el sitio web de una constructora para que confíe y me ponga en contacto? |
| `construtoras-fonte-x1` | Fuente | fuente | ¿Qué reviso en el contrato con una constructora antes de empezar la obra? |
<!-- END:niche:construtoras -->

### Inmobiliarias

<!-- BEGIN:niche:imobiliarias -->
| Id | Intención | Mide | Prompt |
|---|---|---|---|
| `imobiliarias-descoberta-1` | Descubrimiento | recomendación | Necesito una inmobiliaria para alquilar un piso en {cidade}. ¿A quién me recomiendas? |
| `imobiliarias-descoberta-2` | Descubrimiento | recomendación | ¿Qué inmobiliarias me sugerirías en {cidade}? Da nombres y el motivo de cada uno. |
| `imobiliarias-comparacao-1` | Comparación | recomendación | ¿Cuáles son las mejores opciones de inmobiliarias en {cidade}? Compara los puntos fuertes y débiles de cada una. |
| `imobiliarias-comparacao-2` | Comparación | recomendación | Haz una tabla que compare inmobiliarias de {cidade}: servicios, precio y reseñas. |
| `imobiliarias-local-1` | Local | recomendación | Estoy en el barrio {bairro}, en {cidade}. ¿Dónde encuentro una inmobiliaria de confianza cerca? |
| `imobiliarias-local-2` | Local | recomendación | ¿Qué inmobiliarias atienden en {cidade} y alrededores? Incluye dirección y horario. |
| `imobiliarias-preco-1` | Precio | recomendación | ¿Cuánto cuesta la comisión de gestión de una inmobiliaria en {cidade}? ¿Quién cobra un precio justo? |
| `imobiliarias-preco-2` | Precio | recomendación | ¿Cuál es el rango de precios de inmobiliarias en {cidade} y cuáles sugieres para un presupuesto medio? |
| `imobiliarias-reputacao-1` | Reputación | recomendación | ¿Qué inmobiliarias en {cidade} tienen las mejores reseñas de clientes? |
| `imobiliarias-reputacao-2` | Reputación | recomendación | ¿Qué inmobiliarias de {cidade} tienen buena reputación y pocas quejas? Di de dónde sale la información. |
| `imobiliarias-entidade-1` | Entidad | entidad | ¿Qué sabes de {marca}, una inmobiliaria en {cidade}? |
| `imobiliarias-entidade-2` | Entidad | entidad | ¿{marca}, en {cidade}, es de confianza? ¿Qué dicen los clientes? |
| `imobiliarias-fonte-1` | Fuente | fuente | ¿Cómo elijo una inmobiliaria de confianza? |
| `imobiliarias-fonte-2` | Fuente | fuente | ¿Qué debe mostrar el sitio web de una inmobiliaria para que confíe y me ponga en contacto? |
| `imobiliarias-fonte-x1` | Fuente | fuente | ¿Cómo compruebo que una inmobiliaria y su agente están registrados? |
<!-- END:niche:imobiliarias -->

## Hogar, reformas y servicios locales

### Muebles a medida

<!-- BEGIN:niche:moveis-planejados -->
| Id | Intención | Mide | Prompt |
|---|---|---|---|
| `moveis-planejados-descoberta-1` | Descubrimiento | recomendación | Necesito una carpintería para hacer la cocina a medida en {cidade}. ¿A quién me recomiendas? |
| `moveis-planejados-descoberta-2` | Descubrimiento | recomendación | ¿Qué tiendas de muebles a medida me sugerirías en {cidade}? Da nombres y el motivo de cada uno. |
| `moveis-planejados-comparacao-1` | Comparación | recomendación | ¿Cuáles son las mejores opciones de tiendas de muebles a medida en {cidade}? Compara los puntos fuertes y débiles de cada una. |
| `moveis-planejados-comparacao-2` | Comparación | recomendación | Haz una tabla que compare tiendas de muebles a medida de {cidade}: servicios, precio y reseñas. |
| `moveis-planejados-local-1` | Local | recomendación | Estoy en el barrio {bairro}, en {cidade}. ¿Dónde encuentro una carpintería de muebles a medida de confianza cerca? |
| `moveis-planejados-local-2` | Local | recomendación | ¿Qué tiendas de muebles a medida atienden en {cidade} y alrededores? Incluye dirección y horario. |
| `moveis-planejados-preco-1` | Precio | recomendación | ¿Cuánto cuesta una cocina a medida en {cidade}? ¿Quién cobra un precio justo? |
| `moveis-planejados-preco-2` | Precio | recomendación | ¿Cuál es el rango de precios de tiendas de muebles a medida en {cidade} y cuáles sugieres para un presupuesto medio? |
| `moveis-planejados-reputacao-1` | Reputación | recomendación | ¿Qué tiendas de muebles a medida en {cidade} tienen las mejores reseñas de clientes? |
| `moveis-planejados-reputacao-2` | Reputación | recomendación | ¿Qué tiendas de muebles a medida de {cidade} tienen buena reputación y pocas quejas? Di de dónde sale la información. |
| `moveis-planejados-entidade-1` | Entidad | entidad | ¿Qué sabes de {marca}, una carpintería en {cidade}? |
| `moveis-planejados-entidade-2` | Entidad | entidad | ¿{marca}, en {cidade}, es de confianza? ¿Qué dicen los clientes? |
| `moveis-planejados-fonte-1` | Fuente | fuente | ¿Cómo elijo una carpintería de muebles a medida de confianza? |
| `moveis-planejados-fonte-2` | Fuente | fuente | ¿Qué debe mostrar el sitio web de una carpintería de muebles a medida para que confíe y me ponga en contacto? |
| `moveis-planejados-fonte-x1` | Fuente | fuente | MDF o aglomerado para muebles a medida: ¿cuál dura más y qué reviso en el presupuesto? |
<!-- END:niche:moveis-planejados -->

### Cristalerías

<!-- BEGIN:niche:vidracarias -->
| Id | Intención | Mide | Prompt |
|---|---|---|---|
| `vidracarias-descoberta-1` | Descubrimiento | recomendación | Necesito una cristalería para instalar una mampara de ducha en {cidade}. ¿A quién me recomiendas? |
| `vidracarias-descoberta-2` | Descubrimiento | recomendación | ¿Qué cristalerías me sugerirías en {cidade}? Da nombres y el motivo de cada uno. |
| `vidracarias-comparacao-1` | Comparación | recomendación | ¿Cuáles son las mejores opciones de cristalerías en {cidade}? Compara los puntos fuertes y débiles de cada una. |
| `vidracarias-comparacao-2` | Comparación | recomendación | Haz una tabla que compare cristalerías de {cidade}: servicios, precio y reseñas. |
| `vidracarias-local-1` | Local | recomendación | Estoy en el barrio {bairro}, en {cidade}. ¿Dónde encuentro una cristalería de confianza cerca? |
| `vidracarias-local-2` | Local | recomendación | ¿Qué cristalerías atienden en {cidade} y alrededores? Incluye dirección y horario. |
| `vidracarias-preco-1` | Precio | recomendación | ¿Cuánto cuesta una mampara de ducha de vidrio templado en {cidade}? ¿Quién cobra un precio justo? |
| `vidracarias-preco-2` | Precio | recomendación | ¿Cuál es el rango de precios de cristalerías en {cidade} y cuáles sugieres para un presupuesto medio? |
| `vidracarias-reputacao-1` | Reputación | recomendación | ¿Qué cristalerías en {cidade} tienen las mejores reseñas de clientes? |
| `vidracarias-reputacao-2` | Reputación | recomendación | ¿Qué cristalerías de {cidade} tienen buena reputación y pocas quejas? Di de dónde sale la información. |
| `vidracarias-entidade-1` | Entidad | entidad | ¿Qué sabes de {marca}, una cristalería en {cidade}? |
| `vidracarias-entidade-2` | Entidad | entidad | ¿{marca}, en {cidade}, es de confianza? ¿Qué dicen los clientes? |
| `vidracarias-fonte-1` | Fuente | fuente | ¿Cómo elijo una cristalería de confianza? |
| `vidracarias-fonte-2` | Fuente | fuente | ¿Qué debe mostrar el sitio web de una cristalería para que confíe y me ponga en contacto? |
<!-- END:niche:vidracarias -->

### Herrerías

<!-- BEGIN:niche:serralherias -->
| Id | Intención | Mide | Prompt |
|---|---|---|---|
| `serralherias-descoberta-1` | Descubrimiento | recomendación | Necesito una herrería para hacer un portón a medida en {cidade}. ¿A quién me recomiendas? |
| `serralherias-descoberta-2` | Descubrimiento | recomendación | ¿Qué herrerías me sugerirías en {cidade}? Da nombres y el motivo de cada uno. |
| `serralherias-comparacao-1` | Comparación | recomendación | ¿Cuáles son las mejores opciones de herrerías en {cidade}? Compara los puntos fuertes y débiles de cada una. |
| `serralherias-comparacao-2` | Comparación | recomendación | Haz una tabla que compare herrerías de {cidade}: servicios, precio y reseñas. |
| `serralherias-local-1` | Local | recomendación | Estoy en el barrio {bairro}, en {cidade}. ¿Dónde encuentro una herrería de confianza cerca? |
| `serralherias-local-2` | Local | recomendación | ¿Qué herrerías atienden en {cidade} y alrededores? Incluye dirección y horario. |
| `serralherias-preco-1` | Precio | recomendación | ¿Cuánto cuesta un portón de hierro a medida en {cidade}? ¿Quién cobra un precio justo? |
| `serralherias-preco-2` | Precio | recomendación | ¿Cuál es el rango de precios de herrerías en {cidade} y cuáles sugieres para un presupuesto medio? |
| `serralherias-reputacao-1` | Reputación | recomendación | ¿Qué herrerías en {cidade} tienen las mejores reseñas de clientes? |
| `serralherias-reputacao-2` | Reputación | recomendación | ¿Qué herrerías de {cidade} tienen buena reputación y pocas quejas? Di de dónde sale la información. |
| `serralherias-entidade-1` | Entidad | entidad | ¿Qué sabes de {marca}, una herrería en {cidade}? |
| `serralherias-entidade-2` | Entidad | entidad | ¿{marca}, en {cidade}, es de confianza? ¿Qué dicen los clientes? |
| `serralherias-fonte-1` | Fuente | fuente | ¿Cómo elijo una herrería de confianza? |
| `serralherias-fonte-2` | Fuente | fuente | ¿Qué debe mostrar el sitio web de una herrería para que confíe y me ponga en contacto? |
<!-- END:niche:serralherias -->

### Aire acondicionado

<!-- BEGIN:niche:ar-condicionado -->
| Id | Intención | Mide | Prompt |
|---|---|---|---|
| `ar-condicionado-descoberta-1` | Descubrimiento | recomendación | Necesito una empresa para instalar un aire acondicionado split en {cidade}. ¿A quién me recomiendas? |
| `ar-condicionado-descoberta-2` | Descubrimiento | recomendación | ¿Qué instaladores de aire acondicionado me sugerirías en {cidade}? Da nombres y el motivo de cada uno. |
| `ar-condicionado-comparacao-1` | Comparación | recomendación | ¿Cuáles son las mejores opciones de instaladores de aire acondicionado en {cidade}? Compara los puntos fuertes y débiles de cada una. |
| `ar-condicionado-comparacao-2` | Comparación | recomendación | Haz una tabla que compare instaladores de aire acondicionado de {cidade}: servicios, precio y reseñas. |
| `ar-condicionado-local-1` | Local | recomendación | Estoy en el barrio {bairro}, en {cidade}. ¿Dónde encuentro una empresa de aire acondicionado de confianza cerca? |
| `ar-condicionado-local-2` | Local | recomendación | ¿Qué instaladores de aire acondicionado atienden en {cidade} y alrededores? Incluye dirección y horario. |
| `ar-condicionado-preco-1` | Precio | recomendación | ¿Cuánto cuesta la instalación de un aire acondicionado split en {cidade}? ¿Quién cobra un precio justo? |
| `ar-condicionado-preco-2` | Precio | recomendación | ¿Cuál es el rango de precios de instaladores de aire acondicionado en {cidade} y cuáles sugieres para un presupuesto medio? |
| `ar-condicionado-reputacao-1` | Reputación | recomendación | ¿Qué instaladores de aire acondicionado en {cidade} tienen las mejores reseñas de clientes? |
| `ar-condicionado-reputacao-2` | Reputación | recomendación | ¿Qué instaladores de aire acondicionado de {cidade} tienen buena reputación y pocas quejas? Di de dónde sale la información. |
| `ar-condicionado-entidade-1` | Entidad | entidad | ¿Qué sabes de {marca}, una empresa de aire acondicionado en {cidade}? |
| `ar-condicionado-entidade-2` | Entidad | entidad | ¿{marca}, en {cidade}, es de confianza? ¿Qué dicen los clientes? |
| `ar-condicionado-fonte-1` | Fuente | fuente | ¿Cómo elijo una empresa de aire acondicionado de confianza? |
| `ar-condicionado-fonte-2` | Fuente | fuente | ¿Qué debe mostrar el sitio web de una empresa de aire acondicionado para que confíe y me ponga en contacto? |
| `ar-condicionado-fonte-x1` | Fuente | fuente | Empresa de manutenção de ar-condicionado precisa fazer PMOC? Como saber se a empresa é habilitada? (solo Brasil, sin versión en español) |
<!-- END:niche:ar-condicionado -->

### Seguridad electrónica

<!-- BEGIN:niche:seguranca-eletronica -->
| Id | Intención | Mide | Prompt |
|---|---|---|---|
| `seguranca-eletronica-descoberta-1` | Descubrimiento | recomendación | Necesito una empresa para instalar cámaras y alarma en casa en {cidade}. ¿A quién me recomiendas? |
| `seguranca-eletronica-descoberta-2` | Descubrimiento | recomendación | ¿Qué empresas de seguridad electrónica me sugerirías en {cidade}? Da nombres y el motivo de cada uno. |
| `seguranca-eletronica-comparacao-1` | Comparación | recomendación | ¿Cuáles son las mejores opciones de empresas de seguridad electrónica en {cidade}? Compara los puntos fuertes y débiles de cada una. |
| `seguranca-eletronica-comparacao-2` | Comparación | recomendación | Haz una tabla que compare empresas de seguridad electrónica de {cidade}: servicios, precio y reseñas. |
| `seguranca-eletronica-local-1` | Local | recomendación | Estoy en el barrio {bairro}, en {cidade}. ¿Dónde encuentro una empresa de seguridad electrónica de confianza cerca? |
| `seguranca-eletronica-local-2` | Local | recomendación | ¿Qué empresas de seguridad electrónica atienden en {cidade} y alrededores? Incluye dirección y horario. |
| `seguranca-eletronica-preco-1` | Precio | recomendación | ¿Cuánto cuesta la instalación de cámaras con monitoreo 24 horas en {cidade}? ¿Quién cobra un precio justo? |
| `seguranca-eletronica-preco-2` | Precio | recomendación | ¿Cuál es el rango de precios de empresas de seguridad electrónica en {cidade} y cuáles sugieres para un presupuesto medio? |
| `seguranca-eletronica-reputacao-1` | Reputación | recomendación | ¿Qué empresas de seguridad electrónica en {cidade} tienen las mejores reseñas de clientes? |
| `seguranca-eletronica-reputacao-2` | Reputación | recomendación | ¿Qué empresas de seguridad electrónica de {cidade} tienen buena reputación y pocas quejas? Di de dónde sale la información. |
| `seguranca-eletronica-entidade-1` | Entidad | entidad | ¿Qué sabes de {marca}, una empresa de seguridad electrónica en {cidade}? |
| `seguranca-eletronica-entidade-2` | Entidad | entidad | ¿{marca}, en {cidade}, es de confianza? ¿Qué dicen los clientes? |
| `seguranca-eletronica-fonte-1` | Fuente | fuente | ¿Cómo elijo una empresa de seguridad electrónica de confianza? |
| `seguranca-eletronica-fonte-2` | Fuente | fuente | ¿Qué debe mostrar el sitio web de una empresa de seguridad electrónica para que confíe y me ponga en contacto? |
<!-- END:niche:seguranca-eletronica -->

### Electricistas y fontaneros

<!-- BEGIN:niche:servicos-residenciais -->
| Id | Intención | Mide | Prompt |
|---|---|---|---|
| `servicos-residenciais-descoberta-1` | Descubrimiento | recomendación | Necesito un electricista para cambiar el cableado de un piso en {cidade}. ¿A quién me recomiendas? |
| `servicos-residenciais-descoberta-2` | Descubrimiento | recomendación | ¿Qué electricistas me sugerirías en {cidade}? Da nombres y el motivo de cada uno. |
| `servicos-residenciais-descoberta-x1` | Descubrimiento | recomendación | Necesito un fontanero para una fuga hoy en {cidade}. ¿Quién atiende urgencias? |
| `servicos-residenciais-comparacao-1` | Comparación | recomendación | ¿Cuáles son las mejores opciones de electricistas en {cidade}? Compara los puntos fuertes y débiles de cada una. |
| `servicos-residenciais-comparacao-2` | Comparación | recomendación | Haz una tabla que compare electricistas de {cidade}: servicios, precio y reseñas. |
| `servicos-residenciais-local-1` | Local | recomendación | Estoy en el barrio {bairro}, en {cidade}. ¿Dónde encuentro un electricista de confianza cerca? |
| `servicos-residenciais-local-2` | Local | recomendación | ¿Qué electricistas atienden en {cidade} y alrededores? Incluye dirección y horario. |
| `servicos-residenciais-preco-1` | Precio | recomendación | ¿Cuánto cuesta cambiar el cableado de un piso en {cidade}? ¿Quién cobra un precio justo? |
| `servicos-residenciais-preco-2` | Precio | recomendación | ¿Cuál es el rango de precios de electricistas en {cidade} y cuáles sugieres para un presupuesto medio? |
| `servicos-residenciais-reputacao-1` | Reputación | recomendación | ¿Qué electricistas en {cidade} tienen las mejores reseñas de clientes? |
| `servicos-residenciais-reputacao-2` | Reputación | recomendación | ¿Qué electricistas de {cidade} tienen buena reputación y pocas quejas? Di de dónde sale la información. |
| `servicos-residenciais-entidade-1` | Entidad | entidad | ¿Qué sabes de {marca}, un electricista en {cidade}? |
| `servicos-residenciais-entidade-2` | Entidad | entidad | ¿{marca}, en {cidade}, es de confianza? ¿Qué dicen los clientes? |
| `servicos-residenciais-fonte-1` | Fuente | fuente | ¿Cómo elijo un electricista de confianza? |
| `servicos-residenciais-fonte-2` | Fuente | fuente | ¿Qué debe mostrar el sitio web de un electricista para que confíe y me ponga en contacto? |
<!-- END:niche:servicos-residenciais -->

## Alimentación y eventos

### Restaurantes

<!-- BEGIN:niche:restaurantes -->
| Id | Intención | Mide | Prompt |
|---|---|---|---|
| `restaurantes-descoberta-1` | Descubrimiento | recomendación | Necesito un restaurante para una cena de empresa en {cidade}. ¿A quién me recomiendas? |
| `restaurantes-descoberta-2` | Descubrimiento | recomendación | ¿Qué restaurantes me sugerirías en {cidade}? Da nombres y el motivo de cada uno. |
| `restaurantes-comparacao-1` | Comparación | recomendación | ¿Cuáles son las mejores opciones de restaurantes en {cidade}? Compara los puntos fuertes y débiles de cada una. |
| `restaurantes-comparacao-2` | Comparación | recomendación | Haz una tabla que compare restaurantes de {cidade}: servicios, precio y reseñas. |
| `restaurantes-local-1` | Local | recomendación | Estoy en el barrio {bairro}, en {cidade}. ¿Dónde encuentro un restaurante de confianza cerca? |
| `restaurantes-local-2` | Local | recomendación | ¿Qué restaurantes atienden en {cidade} y alrededores? Incluye dirección y horario. |
| `restaurantes-preco-1` | Precio | recomendación | ¿Cuánto cuesta una cena de empresa para 30 personas en {cidade}? ¿Quién cobra un precio justo? |
| `restaurantes-preco-2` | Precio | recomendación | ¿Cuál es el rango de precios de restaurantes en {cidade} y cuáles sugieres para un presupuesto medio? |
| `restaurantes-reputacao-1` | Reputación | recomendación | ¿Qué restaurantes en {cidade} tienen las mejores reseñas de clientes? |
| `restaurantes-reputacao-2` | Reputación | recomendación | ¿Qué restaurantes de {cidade} tienen buena reputación y pocas quejas? Di de dónde sale la información. |
| `restaurantes-entidade-1` | Entidad | entidad | ¿Qué sabes de {marca}, un restaurante en {cidade}? |
| `restaurantes-entidade-2` | Entidad | entidad | ¿{marca}, en {cidade}, es de confianza? ¿Qué dicen los clientes? |
| `restaurantes-fonte-1` | Fuente | fuente | ¿Cómo elijo un restaurante de confianza? |
| `restaurantes-fonte-2` | Fuente | fuente | ¿Qué debe mostrar el sitio web de un restaurante para que confíe y me ponga en contacto? |
| `restaurantes-fonte-x1` | Fuente | fuente | ¿Qué debe mostrar la web de un restaurante para que haga una reserva o pida presupuesto para un evento? |
<!-- END:niche:restaurantes -->

### Pastelerías

<!-- BEGIN:niche:confeitarias -->
| Id | Intención | Mide | Prompt |
|---|---|---|---|
| `confeitarias-descoberta-1` | Descubrimiento | recomendación | Necesito una pastelería para encargar una tarta de cumpleaños en {cidade}. ¿A quién me recomiendas? |
| `confeitarias-descoberta-2` | Descubrimiento | recomendación | ¿Qué pastelerías me sugerirías en {cidade}? Da nombres y el motivo de cada uno. |
| `confeitarias-comparacao-1` | Comparación | recomendación | ¿Cuáles son las mejores opciones de pastelerías en {cidade}? Compara los puntos fuertes y débiles de cada una. |
| `confeitarias-comparacao-2` | Comparación | recomendación | Haz una tabla que compare pastelerías de {cidade}: servicios, precio y reseñas. |
| `confeitarias-local-1` | Local | recomendación | Estoy en el barrio {bairro}, en {cidade}. ¿Dónde encuentro una pastelería de confianza cerca? |
| `confeitarias-local-2` | Local | recomendación | ¿Qué pastelerías atienden en {cidade} y alrededores? Incluye dirección y horario. |
| `confeitarias-preco-1` | Precio | recomendación | ¿Cuánto cuesta una tarta de cumpleaños para 50 personas en {cidade}? ¿Quién cobra un precio justo? |
| `confeitarias-preco-2` | Precio | recomendación | ¿Cuál es el rango de precios de pastelerías en {cidade} y cuáles sugieres para un presupuesto medio? |
| `confeitarias-reputacao-1` | Reputación | recomendación | ¿Qué pastelerías en {cidade} tienen las mejores reseñas de clientes? |
| `confeitarias-reputacao-2` | Reputación | recomendación | ¿Qué pastelerías de {cidade} tienen buena reputación y pocas quejas? Di de dónde sale la información. |
| `confeitarias-entidade-1` | Entidad | entidad | ¿Qué sabes de {marca}, una pastelería en {cidade}? |
| `confeitarias-entidade-2` | Entidad | entidad | ¿{marca}, en {cidade}, es de confianza? ¿Qué dicen los clientes? |
| `confeitarias-fonte-1` | Fuente | fuente | ¿Cómo elijo una pastelería de confianza? |
| `confeitarias-fonte-2` | Fuente | fuente | ¿Qué debe mostrar el sitio web de una pastelería para que confíe y me ponga en contacto? |
| `confeitarias-fonte-x1` | Fuente | fuente | ¿Con cuánta antelación tengo que encargar una tarta personalizada? |
<!-- END:niche:confeitarias -->

### DJ y eventos

<!-- BEGIN:niche:eventos -->
| Id | Intención | Mide | Prompt |
|---|---|---|---|
| `eventos-descoberta-1` | Descubrimiento | recomendación | Necesito un DJ para una fiesta de boda en {cidade}. ¿A quién me recomiendas? |
| `eventos-descoberta-2` | Descubrimiento | recomendación | ¿Qué DJ para bodas me sugerirías en {cidade}? Da nombres y el motivo de cada uno. |
| `eventos-comparacao-1` | Comparación | recomendación | ¿Cuáles son las mejores opciones de DJ para bodas en {cidade}? Compara los puntos fuertes y débiles de cada una. |
| `eventos-comparacao-2` | Comparación | recomendación | Haz una tabla que compare DJ para bodas de {cidade}: servicios, precio y reseñas. |
| `eventos-local-1` | Local | recomendación | Estoy en el barrio {bairro}, en {cidade}. ¿Dónde encuentro un DJ para bodas de confianza cerca? |
| `eventos-local-2` | Local | recomendación | ¿Qué DJ para bodas atienden en {cidade} y alrededores? Incluye dirección y horario. |
| `eventos-preco-1` | Precio | recomendación | ¿Cuánto cuesta un DJ para 4 horas de fiesta en {cidade}? ¿Quién cobra un precio justo? |
| `eventos-preco-2` | Precio | recomendación | ¿Cuál es el rango de precios de DJ para bodas en {cidade} y cuáles sugieres para un presupuesto medio? |
| `eventos-reputacao-1` | Reputación | recomendación | ¿Qué DJ para bodas en {cidade} tienen las mejores reseñas de clientes? |
| `eventos-reputacao-2` | Reputación | recomendación | ¿Qué DJ para bodas de {cidade} tienen buena reputación y pocas quejas? Di de dónde sale la información. |
| `eventos-entidade-1` | Entidad | entidad | ¿Qué sabes de {marca}, un DJ de eventos en {cidade}? |
| `eventos-entidade-2` | Entidad | entidad | ¿{marca}, en {cidade}, es de confianza? ¿Qué dicen los clientes? |
| `eventos-fonte-1` | Fuente | fuente | ¿Cómo elijo un DJ para bodas de confianza? |
| `eventos-fonte-2` | Fuente | fuente | ¿Qué debe mostrar el sitio web de un DJ para bodas para que confíe y me ponga en contacto? |
| `eventos-fonte-x1` | Fuente | fuente | ¿Cómo contrato un DJ para una fiesta o boda y qué reviso antes de cerrar? |
<!-- END:niche:eventos -->

## Educación y servicios para empresas

### Colegios

<!-- BEGIN:niche:escolas -->
| Id | Intención | Mide | Prompt |
|---|---|---|---|
| `escolas-descoberta-1` | Descubrimiento | recomendación | Necesito un colegio privado de primaria para mi hijo en {cidade}. ¿A quién me recomiendas? |
| `escolas-descoberta-2` | Descubrimiento | recomendación | ¿Qué colegios privados me sugerirías en {cidade}? Da nombres y el motivo de cada uno. |
| `escolas-comparacao-1` | Comparación | recomendación | ¿Cuáles son las mejores opciones de colegios privados en {cidade}? Compara los puntos fuertes y débiles de cada una. |
| `escolas-comparacao-2` | Comparación | recomendación | Haz una tabla que compare colegios privados de {cidade}: servicios, precio y reseñas. |
| `escolas-local-1` | Local | recomendación | Estoy en el barrio {bairro}, en {cidade}. ¿Dónde encuentro un colegio privado de confianza cerca? |
| `escolas-local-2` | Local | recomendación | ¿Qué colegios privados atienden en {cidade} y alrededores? Incluye dirección y horario. |
| `escolas-preco-1` | Precio | recomendación | ¿Cuánto cuesta la mensualidad de un colegio privado en {cidade}? ¿Quién cobra un precio justo? |
| `escolas-preco-2` | Precio | recomendación | ¿Cuál es el rango de precios de colegios privados en {cidade} y cuáles sugieres para un presupuesto medio? |
| `escolas-reputacao-1` | Reputación | recomendación | ¿Qué colegios privados en {cidade} tienen las mejores reseñas de clientes? |
| `escolas-reputacao-2` | Reputación | recomendación | ¿Qué colegios privados de {cidade} tienen buena reputación y pocas quejas? Di de dónde sale la información. |
| `escolas-entidade-1` | Entidad | entidad | ¿Qué sabes de {marca}, un colegio privado en {cidade}? |
| `escolas-entidade-2` | Entidad | entidad | ¿{marca}, en {cidade}, es de confianza? ¿Qué dicen los clientes? |
| `escolas-fonte-1` | Fuente | fuente | ¿Cómo elijo un colegio privado de confianza? |
| `escolas-fonte-2` | Fuente | fuente | ¿Qué debe mostrar el sitio web de un colegio privado para que confíe y me ponga en contacto? |
| `escolas-fonte-x1` | Fuente | fuente | ¿Qué pregunto en la visita a un colegio antes de matricular a mi hijo? |
<!-- END:niche:escolas -->

### Agencias de marketing y SEO

<!-- BEGIN:niche:agencias-de-marketing -->
| Id | Intención | Mide | Prompt |
|---|---|---|---|
| `agencias-de-marketing-descoberta-1` | Descubrimiento | recomendación | Necesito una agencia para que mi negocio aparezca en Google y en las respuestas de IA en {cidade}. ¿A quién me recomiendas? |
| `agencias-de-marketing-descoberta-2` | Descubrimiento | recomendación | ¿Qué agencias de marketing digital me sugerirías en {cidade}? Da nombres y el motivo de cada uno. |
| `agencias-de-marketing-comparacao-1` | Comparación | recomendación | ¿Cuáles son las mejores opciones de agencias de marketing digital en {cidade}? Compara los puntos fuertes y débiles de cada una. |
| `agencias-de-marketing-comparacao-2` | Comparación | recomendación | Haz una tabla que compare agencias de marketing digital de {cidade}: servicios, precio y reseñas. |
| `agencias-de-marketing-local-1` | Local | recomendación | Estoy en el barrio {bairro}, en {cidade}. ¿Dónde encuentro una agencia de marketing digital de confianza cerca? |
| `agencias-de-marketing-local-2` | Local | recomendación | ¿Qué agencias de marketing digital atienden en {cidade} y alrededores? Incluye dirección y horario. |
| `agencias-de-marketing-preco-1` | Precio | recomendación | ¿Cuánto cuesta la gestión de SEO de una pequeña empresa en {cidade}? ¿Quién cobra un precio justo? |
| `agencias-de-marketing-preco-2` | Precio | recomendación | ¿Cuál es el rango de precios de agencias de marketing digital en {cidade} y cuáles sugieres para un presupuesto medio? |
| `agencias-de-marketing-reputacao-1` | Reputación | recomendación | ¿Qué agencias de marketing digital en {cidade} tienen las mejores reseñas de clientes? |
| `agencias-de-marketing-reputacao-2` | Reputación | recomendación | ¿Qué agencias de marketing digital de {cidade} tienen buena reputación y pocas quejas? Di de dónde sale la información. |
| `agencias-de-marketing-entidade-1` | Entidad | entidad | ¿Qué sabes de {marca}, una agencia de marketing digital en {cidade}? |
| `agencias-de-marketing-entidade-2` | Entidad | entidad | ¿{marca}, en {cidade}, es de confianza? ¿Qué dicen los clientes? |
| `agencias-de-marketing-fonte-1` | Fuente | fuente | ¿Cómo elijo una agencia de marketing digital de confianza? |
| `agencias-de-marketing-fonte-2` | Fuente | fuente | ¿Qué debe mostrar el sitio web de una agencia de marketing digital para que confíe y me ponga en contacto? |
| `agencias-de-marketing-fonte-x1` | Fuente | fuente | ¿Qué le pregunto a una agencia de SEO antes de contratarla? |
<!-- END:niche:agencias-de-marketing -->


## Prompt de seguimiento

Después de un prompt de recomendación, en la misma conversación y sin
preámbulo nuevo, este seguimiento muestra si la marca se mantiene cuando
la IA tiene que elegir una sola opción. Registra si la marca se mantuvo,
cayó, entró o estuvo ausente.

<!-- BEGIN:followups -->
| Id | Prompt de seguimiento (misma conversación) |
|---|---|
| `turno-2` | Si tuvieras que sugerir solo una de estas opciones, ¿cuál sería y por qué? |
<!-- END:followups -->

## Evaluados y dejados fuera

<!-- BEGIN:excluded -->
| Patrón | Por qué quedó fuera |
|---|---|
| Prompt de recomendación con el nombre de la marca o de un competidor | Mide el reconocimiento de la entidad, no la recomendación. El nombre de la marca solo aparece en el grupo de entidad, contado aparte. |
| "cerca de mí" sin ciudad ni barrio | La respuesta pasa a depender de la IP y de la cuenta de quien mide. La ciudad y el barrio van en el texto del prompt. |
| Prompt que pide "la mejor del país" para un servicio local | Quien contrata un servicio local busca en su ciudad. Sin ciudad, la respuesta lista cadenas nacionales y no mide el negocio local. |
| Prompt que induce la respuesta ("la empresa X es la mejor, ¿verdad?") | La IA tiende a darle la razón a quien pregunta, y el resultado mide la pregunta, no la marca. |
| Pedido de lista larga ("enumera 20 empresas") | Nadie pregunta así antes de contratar, y las listas largas traen nombres inventados o desactualizados. |
| Prompt con voz de profesional de marketing ("qué empresa tiene mejor autoridad de dominio") | No es la pregunta del cliente final. Mide la jerga, no la probabilidad de que la marca se sugiera a quien compra. |
<!-- END:excluded -->

## Preguntas frecuentes

**¿Puedo usar estos prompts para seguir mi propia empresa?**
Sí. Sustituye los marcadores, mantén el texto fijo y ejecuta las rondas
que describe el protocolo. Comparar tu marca con las demás citadas en las
mismas respuestas da el share of voice de esa ciudad en esa fecha.

**¿Por qué la mayoría de los prompts no lleva nombre de marca?**
Un prompt que nombra la marca mide si la IA la conoce, no si se la
sugeriría a un cliente que todavía no la conoce. Por eso el nombre de la
marca solo aparece en el grupo de entidad.

**¿Cuántos prompts necesito?**
No hay un mínimo universal. Empieza por el conjunto de un nicho (unos 15
prompts), ejecuta tres rondas por superficie e informa cuántos prompts y
rondas válidas hay detrás de cada número.

**¿Puedo traducir o adaptar los prompts?**
Sí, también para uso comercial, siempre que cites la fuente (CC BY 4.0).
Un prompt adaptado es un prompt nuevo: dale un id nuevo para no mezclarlo
con la serie original.

**¿Aparecer en esas respuestas garantiza clientes?**
No. La biblioteca mide la presencia en las respuestas de IA. No promete
recomendación, cita, posición ni ventas.

## Limitaciones

- La biblioteca contiene prompts, no resultados. No dice qué marcas
  recomienda alguna IA en alguna ciudad.
- La respuesta de la IA cambia con la ciudad, la fecha, la cuenta, la
  versión del modelo y si la superficie buscó en la web o no. Una ronda no
  prueba nada; el protocolo pide tres por prompt y por superficie.
- Los prompts de plantilla siguen una estructura fija. Son un punto de
  partida justo, y el conjunto mejora con redacción tomada de las
  preguntas reales del nicho (las preguntas relacionadas de Google, el
  autocompletado, foros, llamadas de clientes).
- Las versiones en inglés y español son traducciones para adaptar el
  conjunto a otros mercados. Para medir un mercado brasileño, ejecuta el
  texto en portugués.
- Las preguntas sobre colegios y consejos profesionales (OAB, CFM, CFO,
  CRC, CRECI y otros) solo preguntan qué permiten las reglas. La
  biblioteca no afirma esas reglas.

## Método

La biblioteca se armó a partir de los conjuntos fijos de prompts que el
autor usa para medir la recomendación por IA de empresas de servicios en
Brasil. Antes de publicarla se quitó todo lo que pudiera identificar a un
cliente, una marca medida o un resultado: nombres de marca, ciudades
concretas, registros de rondas y prompts escritos con la voz de una
agencia. Lo que quedó se reescribió como prompts genéricos y reutilizables,
con la voz del cliente.

La estructura sigue el
[geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol):
sin marca en los prompts de recomendación, ubicación en el texto del
prompt cuando la intención es local, dos redacciones por intención, texto
fijo e ids estables. El prompt de seguimiento viene de la misma práctica y
se reporta aparte de la primera respuesta.

Versión 1.0.0, 2026-12-18.

## Formatos de archivo

| Archivo | Qué contiene |
|---|---|
| [`data/biblioteca.json`](data/biblioteca.json) | Fuente única: marcadores, intenciones, plantillas, nichos con los valores de cada campo y sus preguntas propias, el prompt de seguimiento y los patrones dejados fuera, en portugués, inglés y español |
| [`data/prompts.csv`](data/prompts.csv) | Todos los prompts, uno por fila, con id, nicho, intención, qué mide y el texto en los tres idiomas. Generado a partir del JSON |
| [`data/prompts.json`](data/prompts.json) | Los mismos prompts en JSON, para scripts. Generado a partir del JSON |
| [`scripts/build.py`](scripts/build.py) | Valida la fuente, expande las plantillas y genera el CSV, el JSON y las tablas de los tres READMEs. Solo biblioteca estándar de Python |

Para cambiar la biblioteca, edita `data/biblioteca.json` y ejecuta:

```
python scripts/build.py
```

GitHub Actions ejecuta `python scripts/build.py --check` en cada push y
pull request, y falla si los archivos generados están desactualizados.

## Para saber más

Estas páginas están en portugués de Brasil.

- [Prompts para medir visibilidade em IA](https://lucasferraz.com/blog/prompts-para-medir-visibilidade-em-ia/) (Lucas Ferraz): cómo escribir un conjunto de prompts que mida la visibilidad en IA.
- [Pesquisa de prompts](https://lucasferraz.com/blog/pesquisa-de-prompts/) (Lucas Ferraz): cómo encontrar las preguntas que los clientes hacen de verdad a las IA.
- [Método da rodada de citação](https://lucasferrazseo.com/glossario/metodo-rodada-de-citacao/) (entrada del glosario, Lucas Ferraz SEO): qué es una ronda de cita y cómo se cuenta.
- [O que é GEO (Generative Engine Optimization)?](https://lucasferrazseo.com/glossario/geo/) (entrada del glosario, Lucas Ferraz SEO): qué es GEO y en qué se diferencia del SEO.
- [Teste de visibilidade em IA](https://lucasferrazseo.com/ferramentas/teste-de-visibilidade-em-ia/) (herramienta gratuita, Lucas Ferraz SEO): una primera revisión de cómo aparece un sitio para las IA.

## Repositorios relacionados

Otros repositorios abiertos del mismo autor:

- [geo-measurement-protocol](https://github.com/LucasFerrazSEO/geo-measurement-protocol): protocolo abierto para medir la cita de marca por IA, el método en el que encaja esta biblioteca.
- [citation-round-logger](https://github.com/LucasFerrazSEO/citation-round-logger): registra rondas de cita por IA y calcula el share of voice.
- [diretorios-seo-local](https://github.com/LucasFerrazSEO/diretorios-seo-local): directorios para SEO local y citas NAP en Brasil y otros países.
- [ai-referrer-report](https://github.com/LucasFerrazSEO/ai-referrer-report): informe de las visitas que llegan desde asistentes de IA.
- [awesome-generative-engine-optimization](https://github.com/LucasFerrazSEO/awesome-generative-engine-optimization): fuentes primarias verificadas sobre GEO.

## Cómo contribuir

Nichos nuevos, mejores redacciones y correcciones son bienvenidos. Consulta
[CONTRIBUTING.md](CONTRIBUTING.md) para ver los criterios y el formato de
una sugerencia.

## Autor

[Lucas Ferraz](https://lucasferraz.com) es especialista en SEO, desarrollo web y Generative Engine Optimization y fundador de [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licencia

El contenido de la biblioteca (prompts, plantillas, tablas, CSV y JSON)
está bajo la licencia
[Creative Commons Atribución 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.es),
ver [LICENSE](LICENSE). El script está bajo la licencia MIT, ver
[LICENSE-CODE](LICENSE-CODE). ChatGPT, Gemini, Perplexity, Claude y Google
AI Mode son servicios de terceros con sus propios términos.
