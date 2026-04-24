# 🌳 VISIÓN MAESTRA DE AETHELGARD

**Versión:** v1.0.0  
**Autor:** Ever Mamani Vicente  
**Contacto:** evermamanivicente@gmail.com  
**Fecha:** 24 de abril de 2026  

> *"Los planes no son nada; la planificación lo es todo."* — Dwight D. Eisenhower  
> Esta estructura no es una ley rígida. Si en el proceso encontramos una mejor solución, una librería más madura o un atajo que cumpla el objetivo, **la adoptaremos sin dudar**. La meta final es innegociable; el camino para llegar puede cambiar.

---

## 📂 Árbol Completo de Carpetas y Archivos

```
aethelgard/
│
├── contracts/                            # Contratos compartidos (Nexa ↔ Aethelgard)
│   ├── __init__.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── base.py                       # Base SQLAlchemy
│   │   ├── user.py                       # Tabla 'users'
│   │   ├── business.py                   # Tabla 'businesses'
│   │   ├── channel.py                    # Tabla 'channels'
│   │   ├── business_collection.py        # Tabla 'business_collections'
│   │   ├── collection.py                 # Tabla 'collections'
│   │   └── document.py                   # Tabla 'documents'
│   └── vector/
│       ├── __init__.py
│       ├── schemas.py                    # Constantes de metadatos (CATALOG_METADATA_FIELDS, etc.)
│       └── embeddings.py                 # Función get_embedding() (Gemini Embedding 2)
│
├── docker/
│   ├── docker-compose.yml
│   └── Dockerfile
│
├── docs/
│   └── ROADMAP.md                        # Roadmap del proyecto
│
├── scripts/
│   └── seed_test_data.py                 # (Futuro) Datos de prueba
│
├── src/
│   ├── __init__.py
│   ├── main.py                           # Punto de entrada FastAPI + ADK
│   │
│   ├── api/                              # Capa de presentación HTTP
│   │   ├── __init__.py
│   │   ├── dependencies.py               # Inyección de dependencias (DB, LLM, etc.)
│   │   └── routers/
│   │       ├── __init__.py
│   │       └── health.py                 # GET /health
│   │
│   ├── core/                             # Núcleo del sistema (dominio, puertos, servicios)
│   │   ├── __init__.py
│   │   ├── domain/
│   │   │   ├── __init__.py
│   │   │   ├── collection.py             # Entidad Collection (solo lectura)
│   │   │   ├── chunk.py                  # Value Object Chunk
│   │   │   └── query.py                  # Value Object Query
│   │   ├── ports/                        # Interfaces abstractas (puertos)
│   │   │   ├── __init__.py
│   │   │   ├── vector_store.py           # Interfaz VectorStorePort
│   │   │   ├── collection_repository.py  # Interfaz CollectionRepositoryPort
│   │   │   ├── business_repository.py    # Interfaz BusinessRepositoryPort
│   │   │   ├── embedding_provider.py     # Interfaz EmbeddingProviderPort
│   │   │   ├── llm_client.py             # Interfaz LLMClientPort
│   │   │   ├── session_store.py          # Interfaz SessionStorePort
│   │   │   └── channel_port.py           # Interfaz SalesChannelPort (para módulo ventas)
│   │   ├── services/                     # Casos de uso (orquestación)
│   │   │   ├── __init__.py
│   │   │   └── query_service.py          # Servicio de búsqueda (embedding → búsqueda → formateo)
│   │   └── agents/                       # Agentes ADK centrales (orquestador)
│   │       ├── __init__.py
│   │       ├── nexus_orchestrator.py     # Agente raíz que rutea a Ventas o Documentos
│   │       └── flows/
│   │           ├── __init__.py
│   │           └── sales_pipeline.py     # SequentialAgent: buscar → comparar → recomendar
│   │
│   ├── infrastructure/                   # Adaptadores concretos
│   │   ├── __init__.py
│   │   ├── adk/                          # Adaptadores para ADK (sesiones, memoria)
│   │   │   ├── __init__.py
│   │   │   ├── session_store.py          # DatabaseSessionService (PostgreSQL)
│   │   │   └── memory_store.py           # MemoryService personalizado (pgvector)
│   │   ├── ai/                           # Clientes de modelos de IA
│   │   │   ├── __init__.py
│   │   │   ├── gemini_embedding_adapter.py
│   │   │   ├── gemini_live_adapter.py    # Voz (Gemini Live)
│   │   │   ├── deepseek_llm_adapter.py
│   │   │   └── gemini_llm_adapter.py
│   │   ├── databases/                    # Adaptadores de bases de datos
│   │   │   ├── __init__.py
│   │   │   ├── postgres/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── collection_repository_impl.py
│   │   │   │   ├── business_repository_impl.py
│   │   │   │   └── session_repository_impl.py
│   │   │   └── chroma/                   # (O Supabase pgvector en el futuro)
│   │   │       ├── __init__.py
│   │   │       └── vector_store_impl.py
│   │   ├── channels/                     # Adaptadores de canal de bajo nivel
│   │   │   ├── __init__.py
│   │   │   ├── whatsapp_business.py      # Webhook oficial WhatsApp Cloud API
│   │   │   └── whatsapp_web.py           # (Solo desarrollo) WhatsApp Web con QR
│   │   └── tenant/
│   │       ├── __init__.py
│   │       ├── business_resolver.py      # Resolución de negocio por WhatsApp ID / dominio
│   │       └── rls_policies.sql          # Políticas de seguridad (futuro)
│   │
│   ├── modules/                          # Módulos de negocio autocontenidos
│   │   ├── __init__.py
│   │   ├── sales/                        # Módulo de Ventas
│   │   │   ├── __init__.py
│   │   │   ├── agents/
│   │   │   │   ├── __init__.py
│   │   │   │   └── sales_agent.py        # Agente ADK de ventas (Alejandro/Valeria)
│   │   │   ├── tools/                    # Herramientas ADK (Function Tools)
│   │   │   │   ├── __init__.py
│   │   │   │   ├── search_products.py    # Búsqueda en catálogo
│   │   │   │   ├── compare_products.py   # Comparación de productos
│   │   │   │   ├── get_memory.py         # Recuperar preferencias
│   │   │   │   └── save_memory.py        # Guardar preferencias
│   │   │   ├── prompts/                  # Personalidades y estrategias de venta
│   │   │   │   ├── __init__.py
│   │   │   │   ├── loader.py             # Cargador dinámico que combina YAMLs
│   │   │   │   ├── personalities/
│   │   │   │   │   ├── alejandro.yaml    # Identidad del vendedor Alejandro
│   │   │   │   │   └── valeria.yaml      # Identidad de la vendedora Valeria
│   │   │   │   ├── strategies/
│   │   │   │   │   ├── spin_selling.yaml # Metodología SPIN Selling
│   │   │   │   │   ├── challenger_sale.yaml
│   │   │   │   │   └── consultive_selling.yaml
│   │   │   │   ├── persuasion/
│   │   │   │   │   └── cialdini_principles.yaml
│   │   │   │   └── behaviors/
│   │   │   │       ├── objection_handling.yaml
│   │   │   │       └── closing_techniques.yaml
│   │   │   ├── channels/                 # Adaptadores de canal del módulo (Driving Adapters)
│   │   │   │   ├── __init__.py
│   │   │   │   ├── base.py               # SalesChannelPort (interfaz común)
│   │   │   │   ├── rest_channel.py       # Canal REST (chat web)
│   │   │   │   ├── whatsapp_channel.py   # Canal WhatsApp (llama a infraestructura)
│   │   │   │   └── voice_channel.py      # Canal Voz (futuro)
│   │   │   ├── services/
│   │   │   │   └── __init__.py
│   │   │   └── api/                      # Endpoints REST del módulo
│   │   │       ├── __init__.py
│   │   │       ├── router.py             # POST /api/v1/sales/chat, POST /api/v1/sales/whatsapp/webhook
│   │   │       └── schemas.py            # Pydantic models
│   │   │
│   │   └── documents/                    # Módulo de Documentos (estructura espejo)
│   │       ├── __init__.py
│   │       ├── agents/
│   │       │   ├── __init__.py
│   │       │   └── doc_agent.py
│   │       ├── tools/
│   │       │   ├── __init__.py
│   │       │   └── search_documents.py
│   │       ├── prompts/
│   │       │   ├── __init__.py
│   │       │   ├── loader.py
│   │       │   └── personalities/
│   │       │       ├── directo.yaml
│   │       │       ├── paciente.yaml
│   │       │       └── creativo.yaml
│   │       ├── channels/
│   │       │   ├── __init__.py
│   │       │   ├── base.py
│   │       │   └── rest_channel.py
│   │       └── api/
│   │           ├── __init__.py
│   │           ├── router.py
│   │           └── schemas.py
│   │
│   └── shared/                           # Utilidades transversales
│       ├── __init__.py
│       ├── config.py                     # Pydantic Settings
│       ├── container.py                  # Contenedor de dependencias
│       ├── error_handlers.py
│       ├── exceptions.py
│       └── logging.py
│
├── tests/
│   ├── __init__.py
│   ├── unit/
│   └── integration/
│
├── main.py                               # (punto de entrada a nivel repo)
├── pyproject.toml
├── README.md
├── VISION_MAESTRA.md                     # Este documento
└── uv.lock
```

---

## 🌊 Flujo del Sistema: Cómo se Comunican las Carpetas

### 1. Llega un mensaje (WhatsApp o REST)
- **WhatsApp:** `infrastructure/channels/whatsapp_business.py` recibe el webhook → extrae `phone_number_id`.
- **REST:** `modules/sales/channels/rest_channel.py` recibe `POST /api/v1/sales/chat` con `X-Tenant-ID`.

### 2. Resolución del negocio
- Ambos canales llaman a `infrastructure/tenant/business_resolver.py` que consulta `infrastructure/databases/postgres/business_repository_impl.py` (usando los modelos de `contracts/models/business.py` y `channel.py`).
- Se obtiene el `business` con su `collection_id` y `personality_profile`.

### 3. Inyección en el agente ADK
- El canal adapta el mensaje a un formato común (`SalesChannelPort.receive_message`) y lo pasa al agente ADK (`modules/sales/agents/sales_agent.py`).
- El agente ya tiene inyectado el prompt dinámico construido por `modules/sales/prompts/loader.py` combinando personalidad + estrategia + persuasión.

### 4. Herramientas de búsqueda
- Cuando el LLM decide buscar productos, invoca la tool `modules/sales/tools/search_products.py`.
- Esta tool usa los puertos `VectorStorePort` y `EmbeddingProviderPort` (definidos en `core/ports/`) cuyas implementaciones concretas están en `infrastructure/databases/chroma/vector_store_impl.py` y `infrastructure/ai/gemini_embedding_adapter.py`.
- La búsqueda se filtra por `collection_id` obtenido del negocio resuelto.

### 5. Memoria y sesión
- La sesión de ADK se persiste vía `infrastructure/adk/session_store.py` en PostgreSQL.
- La memoria a largo plazo (preferencias) se gestiona con `infrastructure/adk/memory_store.py` (pgvector), llamada por las tools `get_memory.py` y `save_memory.py`.

### 6. Respuesta al canal
- El agente devuelve la respuesta al canal (rest_channel o whatsapp_channel), que la envía al usuario por el medio correspondiente.

---

## 🧠 Estrategias y Arquitectura

### Arquitectura Hexagonal + CQRS + ADK
- **Hexagonal:** `core/ports/` define interfaces; `infrastructure/` las implementa. El dominio (`core/domain/`) no conoce detalles externos.
- **CQRS:** Nexa escribe en las bases de datos; Aethelgard solo lee.
- **ADK:** Los agentes (`LlmAgent`, `SequentialAgent`) orquestan la conversación y el uso de herramientas.

### Personalidades y estrategias en YAML
- Las personalidades de venta no están hardcodeadas. Se definen en archivos `.yaml` separados (identidad, metodología, persuasión) y se cargan dinámicamente con `loader.py`.
- Esto permite añadir un nuevo vendedor o cambiar de estrategia sin tocar código.

### Canales multi‑tenant
- El módulo de ventas expone dos canales (REST y WhatsApp) mediante el patrón Puerto‑Adaptador (`SalesChannelPort`). La lógica del agente es idéntica; solo cambia el transporte.



---

## ⚠️ Puntos Críticos (donde podríamos cambiar de rumbo)

1. **WhatsApp no oficial vs. oficial:**  
   Si la librería `whatsapp_web.py` se vuelve inestable o Meta nos bloquea, migraremos **todo** a WhatsApp Cloud API. La arquitectura de canales permite este cambio sin afectar al agente.

2. **ChromaDB vs. Supabase pgvector:**  
   Si ChromaDB limita el escalado multi‑tenant (colecciones ilimitadas), nos pasaremos a Supabase con pgvector y RLS. El puerto `VectorStorePort` abstrae este detalle.

3. **ADK vs. LangGraph:**  
   Si ADK no cubre necesidades de flujo complejo (ej. interrupciones de voz), evaluaremos mover la orquestación a LangGraph manteniendo las herramientas. El dominio permanecería intacto.

4. **Estrategia de precios de LLM:**  
   Si los costos de Gemini se disparan, podemos cambiar a DeepSeek para generación sin modificar la lógica de negocio (solo el adaptador en `infrastructure/ai/`).

---

> **Recuerda:** Esta visión es un punto de partida, no un destino inamovible. Cada línea de código debe justificarse por el valor que aporta. Si encuentras un atajo que cumple el objetivo con menos complejidad, **tómalo**. Estaré aquí para aconsejarte y señalarte si nos desviamos del objetivo real: un sistema de agentes que venda y asista con excelencia.
```
