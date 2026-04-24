# 🛣️ ROADMAP · Aethelgard

**Autor:** Ever Mamani Vicente  
**Contacto:** evermamanivicente@gmail.com  
**Fecha de creación:** 24 de abril de 2026  
**Versión:** v1.0.0  

---

## 📖 ¿Qué es Aethelgard?

**Aethelgard** es un sistema de agentes conversacionales modulares con memoria, personalidad y herramientas de búsqueda vectorial. Está diseñado para dos dominios de negocio independientes:

- **Módulo de Ventas:** Agentes persuasivos (Alejandro / Valeria) capaces de buscar productos en un catálogo vectorial, comparar, recomendar y cerrar ventas, con memoria de preferencias del cliente e inyección dinámica de estrategias de venta.
- **Módulo de Documentos:** Asistente documental con tres personalidades (Directo, Paciente, Creativo) que responde exclusivamente en base al contenido de documentos indexados, citando fuentes.

Aethelgard aplica **CQRS**: consume los datos de un motor de ingesta separado (Nexa Vector Engine) accediendo directamente a las bases de datos vectoriales (ChromaDB/Supabase pgvector) y relacionales (PostgreSQL), sin dependencia de una API intermedia. Se construye con **Google ADK** como orquestador de agentes, **FastAPI** como servidor, y está diseñado para ser **multi-canal** (API REST, WhatsApp, voz en futuro).

---

## 🧠 Filosofía del Roadmap

> *"Los planes son inútiles, pero la planificación es indispensable."* — Dwight D. Eisenhower

Este roadmap **no es una ley rígida**, sino una guía viva y adaptable. Nada está escrito en piedra. Si durante el desarrollo encontramos una forma mejor, más simple o más eficaz de lograr un objetivo, **la adoptaremos sin dudar**. La meta final es innegociable; el camino para llegar puede cambiar.

### Principios rectores

1. **Basado en objetivos, no en fechas.** Cada fase se cumple cuando el objetivo está logrado, no cuando el calendario lo dice.
2. **Simplicidad primero.** Siempre buscamos la solución más simple que funcione. La complejidad innecesaria es deuda técnica.
3. **Modularidad desde el día uno.** Cada funcionalidad se construye como un módulo autocontenido que puede activarse, desactivarse o reemplazarse sin romper el sistema.
4. **Pruebas vivas.** Cada fase termina con una prueba real de extremo a extremo. No se avanza sin validar.
5. **Documentación viva.** Lo que no está escrito, no existe. Cada decisión de arquitectura, cada cambio de rumbo, queda registrado en los ADR (Architecture Decision Records).
6. **Iteración y mejora continua.** Preferimos tener algo pequeño, funcional y bien hecho, que algo grande, a medio hacer y roto. Luego iteramos.

---

## 🗺️ Mapa General de Objetivos

| Fase | Objetivo | Resultado tangible |
|------|----------|--------------------|
| **Fase 0** | Estructura del proyecto y contratos compartidos | Árbol de carpetas completo, modelos SQLAlchemy, constantes de metadatos, función de embedding unificada. |
| **Fase 1** | API de salida y conexión a bases de datos | Endpoint de salud, adaptadores a PostgreSQL y ChromaDB/Supabase funcionales, consulta de colecciones y documentos. |
| **Fase 2** | Consumo de vectores y búsqueda semántica | Herramientas de búsqueda vectorial con filtros dinámicos; respuesta a preguntas con contexto recuperado. |
| **Fase 3** | Agente de Ventas (primer agente ADK) | Agente conversacional que busca productos, compara, recomienda y recuerda preferencias. Expuesto por API REST. |
| **Fase 4** | Sesiones y memoria conversacional | Persistencia de historial de chat en PostgreSQL (ADK SessionService) y memoria a largo plazo con pgvector. |
| **Fase 5** | Módulo de Documentos | Agente documental con tres personalidades, búsqueda semántica en documentos, citación de fuentes. Expuesto por API REST. |
| **Fase 6** | Multi-canal: WhatsApp (Business API) | Adaptador de WhatsApp funcional, webhook, enrutamiento multi-tenant. |
| **Fase 7** | Refinamiento y producción | Humanización, monitoreo, pruebas de carga, despliegue en la nube, documentación final. |
| **Fase 8** | Expansiones futuras (opcionales) | Voz (Gemini Live), A2A para microservicios, integraciones MCP, bases de datos de grafos. |

---

## 🎯 FASE 0 — Estructura del Proyecto y Contratos Compartidos

### Objetivo
Dejar lista la estructura de carpetas completa y los contratos (modelos, constantes, funciones compartidas) que garantizan la consistencia entre el motor de ingesta (Nexa) y el consumidor (Aethelgard).

### Tareas

1. **Crear la estructura de carpetas** de Aethelgard según el árbol definido.
2. **Crear el paquete `contracts/`** con los modelos SQLAlchemy de solo lectura para `users`, `businesses`, `channels`, `business_collections`, `collections`, `documents`.
3. **Definir las constantes de metadatos** (`vector/schemas.py`): campos para catálogos (`brand`, `price`, `sku`, etc.) y documentos (`page_number`, `source_filename`, etc.).
4. **Centralizar la función `get_embedding()`** en `vector/embeddings.py` usando Gemini Embedding 2 (3072 dimensiones). Ambos proyectos (Nexa y Aethelgard) la importarán de aquí.
5. **Configurar el entorno de desarrollo**: `pyproject.toml`, `uv.lock`, `.env.example`, `docker-compose.yml` con Redis (para sesiones ADK) y Supabase local (opcional).

### Estrategia de trabajo
- Usamos `uv` como gestor de dependencias y paquetes.
- La carpeta `contracts/` se instalará como dependencia editable (`pip install -e ../contracts`) tanto en Nexa como en Aethelgard.
- Cada modelo SQLAlchemy se define sin dependencias circulares, usando una `Base` compartida que se puede instanciar con diferentes cadenas de conexión.

### Puntos importantes
- Los contratos **no incluyen lógica de negocio**, solo definiciones de datos.
- Cualquier cambio en los contratos debe venir con una actualización de versión semántica y comunicación entre los dos sistemas.

---

## 🎯 FASE 1 — API de Salida y Conexión a Bases de Datos

### Objetivo
Tener un servidor FastAPI mínimo con un endpoint de salud y los adaptadores de base de datos funcionales que permitan listar colecciones y documentos desde PostgreSQL.

### Tareas

1. **Crear `main.py`** con la instancia de FastAPI y el montaje de routers.
2. **Implementar `api/routers/health.py`** con un endpoint `GET /health` que devuelva estado del sistema y conexión a BD.
3. **Implementar el adaptador `infrastructure/databases/postgres/`** para conectarse a PostgreSQL de Nexa/Supabase:
   - `collection_repository.py`: métodos `list_collections()`, `get_collection_by_id()`.
   - `business_repository.py`: métodos `find_by_whatsapp_phone_id()`, `find_by_web_domain()`.
4. **Implementar el adaptador `infrastructure/databases/chroma/`** (o Supabase pgvector):
   - `vector_store.py`: método `search(collection_id, query_vector, where, top_k)`.
5. **Configurar la inyección de dependencias** en `api/dependencies.py` usando el contenedor de `shared/container.py`.
6. **Probar la conexión** a las bases de datos con datos reales del sistema Nexa.

### Estrategia de trabajo
- Los adaptadores implementan los puertos definidos en `core/ports/`.
- Usamos SQLAlchemy asíncrono para PostgreSQL.
- Para ChromaDB, usamos el cliente Python oficial en modo lectura.
- Las credenciales se toman de variables de entorno, nunca hardcodeadas.

### Puntos importantes
- El endpoint de salud debe devolver 200 si la conexión a BD está viva, 503 si no.
- Esta fase **no incluye búsqueda vectorial** todavía, solo conexión y listado de metadatos.

---

## 🎯 FASE 2 — Consumo de Vectores y Búsqueda Semántica

### Objetivo
Implementar una búsqueda semántica funcional: recibir una pregunta → generar embedding → buscar en la colección vectorial → devolver los chunks más relevantes. Sin generación de respuesta todavía.

### Tareas

1. **Implementar el puerto `EmbeddingProvider`** en `core/ports/embedding_provider.py`.
2. **Crear el adaptador `infrastructure/ai/gemini_embedding_adapter.py`** que use la función `get_embedding()` de los contratos.
3. **Implementar el servicio `core/services/query_service.py`**:
   - `search(collection_id, query_text, filters=None)` → embedding → vector_store.search → chunks.
4. **Exponer endpoint temporal** `POST /api/v1/search/` que reciba `collection_id` y `question`, y devuelva los chunks crudos (sin LLM).
5. **Probar con colecciones de tipo `catalog` y `document`** aplicando filtros por metadatos (ej. `{"brand": "Adidas"}` para catálogos).

### Estrategia de trabajo
- La búsqueda se hace directamente contra ChromaDB/Supabase, sin pasar por la API de Nexa.
- Los filtros `where` se construyen dinámicamente según el tipo de colección (obtenido de PostgreSQL).
- Los resultados incluyen todos los metadatos del chunk (precio, marca, página, etc.).

### Puntos importantes
- Esta fase **valida que la arquitectura CQRS funciona**: Aethelgard lee datos que Nexa escribió, sin intermediario.
- El endpoint temporal se reemplazará luego por las herramientas de ADK.

---

## 🎯 FASE 3 — Agente de Ventas (Primer Agente ADK)

### Objetivo
Crear el primer agente conversacional completo: el vendedor **Alejandro**, equipado con herramientas de búsqueda en catálogo, comparación de productos y memoria básica. Expuesto por API REST.

### Tareas

1. **Instalar y configurar Google ADK** (`google-adk`) en el proyecto.
2. **Crear las herramientas ADK** en `modules/sales/tools/`:
   - `search_products(query, filters)` — busca en el catálogo vectorial.
   - `compare_products(product_ids)` — compara productos por características.
   - `get_user_preferences(user_id)` — recupera preferencias de memoria.
   - `add_user_preference(user_id, preference)` — guarda una preferencia.
3. **Crear el agente ADK** en `modules/sales/agents/sales_agent.py`:
   - Modelo: Gemini Flash-Lite o DeepSeek.
   - Prompt de sistema cargado dinámicamente desde `prompts/personalities/alejandro.yaml`.
   - Herramientas registradas.
4. **Crear el `loader.py` de prompts** que combine personalidad + estrategia de ventas (SPIN Selling por defecto) + persuasión (Cialdini).
5. **Exponer endpoint REST** en `modules/sales/api/router.py`:
   - `POST /api/v1/sales/chat` → recibe `message`, `user_id`, `collection_id` → devuelve respuesta del agente.
6. **Probar conversación completa** con un catálogo real de productos.

### Estrategia de trabajo
- Usamos `LlmAgent` de ADK como base.
- La personalidad se inyecta desde archivos YAML, no hardcodeada.
- La estrategia SPIN Selling se aplica mediante reglas en el prompt: el agente **no puede recomendar** hasta haber hecho preguntas de Situación, Problema, Implicación y Necesidad-Beneficio.
- La persuasión de Cialdini se implementa como instrucciones condicionales en el prompt.

### Puntos importantes
- En esta fase, la memoria es **por sesión** (in-memory o Redis temporal). La persistencia de sesiones y la memoria a largo plazo vienen en la Fase 4.
- El agente **no sabe todavía** de WhatsApp; solo se comunica por REST.
- La personalidad se puede cambiar de Alejandro a Valeria solo cambiando el archivo YAML cargado.

---

## 🎯 FASE 4 — Sesiones y Memoria Conversacional

### Objetivo
Implementar persistencia de sesiones (historial de chat) y memoria a largo plazo (preferencias del cliente) usando PostgreSQL y pgvector.

### Tareas

1. **Configurar `DatabaseSessionService` de ADK** en `infrastructure/adk/session_store.py`:
   - Apuntar a PostgreSQL/Supabase.
   - Configurar TTL para sesiones inactivas.
   - Configurar `EventCompactionConfig` con `SlidingWindowEventCompactor` (últimos N mensajes) para WhatsApp.
2. **Implementar `MemoryService` personalizado** en `infrastructure/adk/memory_store.py`:
   - Usar pgvector para almacenar embeddings de preferencias (`user:brand_favorita`, `user:talla`, etc.).
   - Métodos: `add_session_to_memory()`, `search_memory()`.
3. **Integrar `MemoryService` en el agente de ventas**:
   - Al iniciar conversación, recuperar preferencias del usuario y añadirlas al contexto del prompt.
   - Al finalizar conversación, extraer y guardar nuevas preferencias.
4. **Probar** que el agente recuerda preferencias entre sesiones (ej. "Recuerda que la talla de Juan es 42").

### Estrategia de trabajo
- ADK ya provee la interfaz `MemoryService`; solo necesitamos implementarla.
- Para almacenar preferencias como vectores, usamos el mismo `EmbeddingProvider` de Gemini.
- El prefijo `user:` se usa para datos compartidos entre sesiones del mismo usuario.
- El prefijo `app:` se puede usar para datos globales (ej. políticas de descuento).

### Puntos importantes
- La memoria a largo plazo **no es el historial de chat**, sino datos estructurados (preferencias, última compra, etc.).
- El historial de chat lo gestiona automáticamente `DatabaseSessionService`.
- La compactación de eventos es crucial para WhatsApp, donde las sesiones pueden ser largas.

---

## 🎯 FASE 5 — Módulo de Documentos

### Objetivo
Crear el segundo módulo de negocio: un asistente documental con tres personalidades (Directo, Paciente, Creativo) que responde exclusivamente en base al contenido de documentos indexados.

### Tareas

1. **Crear la estructura de `modules/documents/`** con agentes, herramientas, prompts, api.
2. **Crear la herramienta ADK** en `modules/documents/tools/`:
   - `search_documents(query, collection_id)` — busca en la colección de documentos.
3. **Crear el agente ADK** en `modules/documents/agents/doc_agent.py`:
   - Tres personalidades cargadas desde `prompts/personalities/`: `directo.yaml`, `paciente.yaml`, `creativo.yaml`.
   - Regla estricta: "Nunca responder con información no presente en los documentos. Si no está, indicarlo amablemente."
   - Citación de fuentes (nombre del documento, página si aplica).
4. **Exponer endpoint REST** en `modules/documents/api/router.py`:
   - `POST /api/v1/documents/chat` → recibe `message`, `collection_id`, `personality` → devuelve respuesta con fuentes.
5. **Crear el orquestador Nexus** en `core/agents/nexus_orchestrator.py`:
   - Agente raíz que rutea: si la consulta es de ventas → `sales_agent`; si es de documentos → `doc_agent`.
   - Dependiendo del tipo de colección (`catalog` vs `document`), rutea automáticamente.
6. **Probar** con documentos reales: hacer preguntas, verificar que no se inventa respuestas, que cita correctamente.

### Estrategia de trabajo
- El agente de documentos es más simple que el de ventas: no tiene memoria de preferencias ni estrategias de persuasión.
- La personalidad se selecciona con un parámetro en la petición o en la configuración del tenant.
- El orquestador Nexus usa `sub_agents=[sales_agent, doc_agent]` de ADK.
- La búsqueda en documentos no aplica filtros de metadatos como el catálogo; solo búsqueda semántica por similitud.

### Puntos importantes
- La citación de fuentes se logra devolviendo los metadatos del chunk (`source_filename`, `page_number`) junto con la respuesta generada.
- El umbral de similitud para documentos puede ser más laxo que para catálogos.
- El agente debe poder manejar preguntas fuera de alcance sin alucinaciones.

---

## 🎯 FASE 6 — Multi-Canal: WhatsApp (Business API)

### Objetivo
Habilitar WhatsApp como canal de entrada para el módulo de ventas, usando la WhatsApp Business Cloud API, con enrutamiento multi‑tenant automático.

### Tareas

1. **Implementar el adaptador de canal WhatsApp** en `modules/sales/channels/whatsapp_channel.py`:
   - Implementa `SalesChannelPort`.
   - Al recibir un mensaje: extraer `phone_number_id`, buscar tenant en `BusinessResolver`, cargar configuración y `collection_id`, invocar al agente.
   - Enviar indicador de "escribiendo..." (`POST /messages` con `type: "typing"`).
2. **Crear el endpoint webhook** en `modules/sales/api/router.py`:
   - `POST /api/v1/sales/whatsapp/webhook` — valida la firma de Meta, procesa mensajes entrantes.
   - `GET /api/v1/sales/whatsapp/webhook` — verificación del webhook (token de verificación).
3. **Implementar `BusinessResolver`** en `infrastructure/databases/postgres/business_repository.py`:
   - `find_by_whatsapp_phone_id(phone_number_id)` → devuelve `business` con `collection_id` y `personality_profile`.
4. **Configurar la tabla `channels`** para los negocios que usan WhatsApp.
5. **Probar** con un número de WhatsApp Business real: enviar mensajes, verificar que el agente responde correctamente.

### Estrategia de trabajo
- Usamos la **WhatsApp Cloud API** oficial (no librerías no oficiales de QR).
- Cada cliente debe tener una cuenta de Meta Business y un número de teléfono verificado.
- La sesión de ADK se identifica por el `phone_number_id` (o una combinación de `business_id` + `user_id`).
- Para clientes que aún no tienen Business API, se les guía en el proceso de registro.
- La opción de QR con WhatsApp Web solo se considera para desarrollo local, nunca para producción.

### Puntos importantes
- El webhook de WhatsApp espera una respuesta en menos de 10 segundos. Si la generación tarda más, usamos mensajes de "espera" o procesamiento asíncrono.
- La verificación del webhook requiere un token de verificación configurado en Meta Developers.
- El mismo agente de ventas que funciona por REST ahora funciona por WhatsApp sin cambios en su lógica interna.

---

## 🎯 FASE 7 — Refinamiento y Producción

### Objetivo
Ajustar la experiencia de usuario, implementar monitoreo, pruebas de carga y preparar el despliegue en producción.

### Tareas

1. **Humanización del vendedor:**
   - Ajuste fino de prompts con imperfección calculada (muletillas, errores tipográficos ocasionales).
   - Simulación de pausas (latencia artificial de 2-4 segundos antes de responder en WhatsApp).
   - Implementar `Human-In-The-Loop` (HITL) para acciones críticas (descuentos grandes) usando `ToolConfirmation` de ADK.
2. **Monitoreo y observabilidad:**
   - Integrar OpenTelemetry para trazado de las interacciones.
   - Implementar logging estructurado.
   - Dashboard de métricas (número de conversaciones, tasa de conversión, latencia promedio).
3. **Pruebas:**
   - Pruebas unitarias para herramientas, adaptadores, servicios.
   - Pruebas de integración para el flujo completo.
   - Pruebas de carga simulando 100 conversaciones simultáneas.
4. **Despliegue:**
   - Configurar Cloud Run (Google Cloud) para el servidor FastAPI.
   - Configurar Supabase como base de datos de producción.
   - Configurar CI/CD con GitHub Actions.
5. **Documentación final:**
   - README completo de instalación y configuración.
   - Guía de onboarding para nuevos clientes (cómo registrar su negocio, configurar WhatsApp, subir catálogo).
   - ADR (Architecture Decision Records) de todas las decisiones tomadas.

### Estrategia de trabajo
- La humanización se itera con pruebas A/B: comparar respuestas con y sin imperfecciones, medir engagement.
- El monitoreo es esencial para detectar alucinaciones, latencias anómalas, errores de búsqueda.
- El despliegue en Cloud Run permite escalar a cero cuando no hay tráfico, optimizando costos.

### Puntos importantes
- Esta fase es la que convierte el prototipo en un producto listo para clientes reales.
- Las pruebas de carga nos dirán si es necesario migrar a A2A para escalar módulos por separado.

---

## 🎯 FASE 8 — Expansiones Futuras (Opcionales)

Estas funcionalidades se implementarán solo cuando haya una necesidad real de negocio. No forman parte del MVP.

- **Voz (Gemini Live):** Integrar llamadas de voz bidireccionales con Gemini 3.1 Flash Live. Adaptador `voice_channel.py`.
- **A2A (Agent-to-Agent):** Desplegar módulos como microservicios independientes y comunicarlos vía protocolo A2A para escalar.
- **MCP (Model Context Protocol):** Exponer herramientas de búsqueda como servidor MCP para que otros agentes las consuman.
- **Base de datos de grafos:** Solo si se necesitan recomendaciones avanzadas ("clientes que compraron X también compraron Y").
- **Panel de administración:** Dashboard web para que los clientes gestionen su catálogo, vean estadísticas de conversación y configuren la personalidad de su agente.

---

## 🧭 Cómo se va a trabajar

1. **Una fase a la vez.** No se avanza a la siguiente fase hasta que la actual esté completa y validada.
2. **Cada fase termina con una prueba de extremo a extremo.** Si algo falla, se corrige antes de seguir.
3. **Commits pequeños y frecuentes.** Cada cambio se documenta en el mensaje del commit.
4. **Ramas por fase.** `fase-0-estructura`, `fase-1-conexion-bd`, `fase-2-busqueda`, etc. Solo se fusionan a `main` cuando la fase está completa.
5. **Adaptabilidad total.** Si en cualquier momento se descubre una herramienta, librería o patrón mejor que lo planificado, **se reevalúa y se cambia el rumbo sin apego al plan original**. La meta es lo importante, no el camino.
6. **Revisión continua.** Cada semana se revisa el progreso, los obstáculos y se ajusta el roadmap si es necesario.

---

> *"No es el más fuerte ni el más inteligente el que sobrevive, sino el que mejor se adapta al cambio."* — Charles Darwin
