# CONTRATOS DE DATOS COMPARTIDOS

**Propósito:**  
Este documento define los esquemas de datos y metadatos que comparten los sistemas **Nexa Vector Engine** (encargado de la ingesta y escritura) y **Aethelgard** (encargado de la consulta y generación de respuestas). Ambos proyectos importan el paquete `contracts/` para garantizar consistencia en el acceso directo a las bases de datos relacional (PostgreSQL) y vectorial (ChromaDB).

**Ubicación:**  
Actualmente el paquete `contracts/` se duplica en los repositorios de `nexa-multimodal-rag` y `nexa-aethelgard-ia`. En el futuro, cuando el sistema crezca, se extraerá a un repositorio independiente (`nexa-contracts`) y se instalará como dependencia común.

---

## 1. BASE DE DATOS RELACIONAL (PostgreSQL)

### 1.1. Diagrama Entidad-Relación

```mermaid
erDiagram
    USERS {
        uuid id PK
        string email "obligatorio"
        string full_name "obligatorio"
        timestamp created_at "obligatorio"
    }

    BUSINESSES {
        uuid id PK
        uuid user_id FK "obligatorio"
        string business_name "obligatorio"
        string business_type "obligatorio"
        text description "obligatorio (para ventas; opcional en docs)"
        text purpose "opcional"
        text vision "opcional"
        text target_audience "opcional"
        string tone_of_voice "opcional"
        text special_instructions "opcional"
        timestamp created_at "obligatorio"
    }

    CHANNELS {
        uuid id PK
        uuid business_id FK "obligatorio"
        string channel_type "obligatorio"
        string identifier "obligatorio"
        boolean is_active "obligatorio (default true)"
        json config "opcional"
        timestamp created_at "obligatorio"
    }

    BUSINESS_COLLECTIONS {
        uuid id PK
        uuid business_id FK "obligatorio"
        uuid collection_id FK "obligatorio"
        timestamp created_at "obligatorio"
    }

    COLLECTIONS {
        uuid id PK
        string name "obligatorio"
        string type "obligatorio"
        int document_count "obligatorio (default 0)"
        int total_chunks "obligatorio (default 0)"
        timestamp created_at "obligatorio"
    }

    DOCUMENTS {
        uuid id PK
        uuid collection_id FK "obligatorio"
        string original_filename "obligatorio"
        string mime_type "obligatorio"
        string status "obligatorio"
        int chunks_count "obligatorio (default 0)"
        timestamp created_at "obligatorio"
    }

    USERS ||--o{ BUSINESSES : "posee"
    BUSINESSES ||--o{ CHANNELS : "se comunica por"
    BUSINESSES ||--o{ BUSINESS_COLLECTIONS : "tiene"
    BUSINESS_COLLECTIONS ||--|| COLLECTIONS : "referencia a"
    COLLECTIONS ||--o{ DOCUMENTS : "contiene"
```

### 1.2. Descripción de las Tablas y Campos

| Tabla | Campo | Obligatorio | Descripción |
|-------|-------|-------------|-------------|
| `users` | | | Datos de los dueños de los negocios. |
| | `id` | Sí | UUID v4. Identificador único del usuario. |
| | `email` | Sí | Correo electrónico único. |
| | `full_name` | Sí | Nombre completo del usuario. |
| | `created_at` | Sí | Fecha de creación de la cuenta. |
| `businesses` | | | Información del negocio. Personaliza el comportamiento del agente tanto en ventas como en documentos. |
| | `id` | Sí | UUID v4. Identificador único del negocio. |
| | `user_id` | Sí | Clave foránea a `users.id`. Dueño del negocio. |
| | `business_name` | Sí | Nombre comercial del negocio. |
| | `business_type` | Sí | Categoría principal (ej. "calzado deportivo", "servicios legales"). |
| | `description` | Obligatorio para ventas, opcional para docs | Descripción detallada de productos/servicios, marcas, líneas. Esencial para el prompt del agente de ventas. En documentos puede quedar vacío. |
| | `purpose` | No | Misión o propósito del negocio. Enriquece el tono y enfoque en ventas. |
| | `vision` | No | Visión a largo plazo. Refuerza la identidad de marca en ventas. |
| | `target_audience` | No | Audiencia objetivo. Orienta las preguntas de descubrimiento en ventas. |
| | `tone_of_voice` | No | Tono de comunicación deseado (ej. "cercano y motivador", "formal y preciso"). Define el estilo de respuesta para ambos módulos. |
| | `special_instructions` | No | Instrucciones especiales (ej. "preguntar tipo de pisada", "solo responder con información de los documentos"). |
| | `created_at` | Sí | Fecha de registro del negocio. |
| `channels` | | | Canales de comunicación por negocio. |
| | `id` | Sí | UUID v4. |
| | `business_id` | Sí | Clave foránea a `businesses.id`. |
| | `channel_type` | Sí | Tipo de canal: `whatsapp_cloud_api`, `whatsapp_web`, `web_widget`, `voice`. |
| | `identifier` | Sí | Identificador único del canal: `phone_number_id` de WhatsApp Cloud API o dominio web. |
| | `is_active` | Sí | Indica si el canal está activo. Por defecto `true`. |
| | `config` | No | Configuración adicional en JSON (ej. teléfono). |
| | `created_at` | Sí | Fecha de alta del canal. |
| `business_collections` | | | Relación muchos a muchos entre negocios y colecciones. Una misma colección puede estar asociada a varios negocios, y un negocio puede tener múltiples colecciones. |
| | `id` | Sí | UUID v4. |
| | `business_id` | Sí | Clave foránea a `businesses.id`. |
| | `collection_id` | Sí | Clave foránea a `collections.id`. |
| | `created_at` | Sí | Fecha de asociación. |
| `collections` | | | Colecciones de conocimiento en el RAG. Solo metadatos técnicos; la descripción del contenido reside en `businesses`. |
| | `id` | Sí | UUID v4. |
| | `name` | Sí | Nombre interno corto (ej. "Catálogo RunStore", "Legislación Mercantil 2026"). |
| | `type` | Sí | Tipo de colección: `catalog` o `document`. |
| | `document_count` | Sí | Número de documentos subidos. |
| | `total_chunks` | Sí | Total de chunks vectorizados. |
| | `created_at` | Sí | Fecha de creación. |
| `documents` | | | Documentos subidos a una colección. |
| | `id` | Sí | UUID v4. |
| | `collection_id` | Sí | Clave foránea a `collections.id`. |
| | `original_filename` | Sí | Nombre original del archivo subido. |
| | `mime_type` | Sí | Tipo MIME (ej. `application/pdf`). |
| | `status` | Sí | Estado del pipeline: `pending`, `processing`, `ready`, `failed`. |
| | `chunks_count` | Sí | Número de chunks generados para este documento. |
| | `created_at` | Sí | Fecha de subida. |

### 1.3. Consultas útiles para Aethelgard

**Obtener negocio por WhatsApp Business API (con todas sus colecciones):**
```sql
SELECT b.*, c.id AS collection_id, c.name AS collection_name, c.type AS collection_type
FROM businesses b
JOIN channels ch ON ch.business_id = b.id
JOIN business_collections bc ON bc.business_id = b.id
JOIN collections c ON c.id = bc.collection_id
WHERE ch.channel_type = 'whatsapp_cloud_api'
  AND ch.identifier = '123456789012345';
```
Esta consulta devuelve una fila por cada colección asociada. El orquestador Nexus decide cuál usar en función de `collection_type` y del mensaje del usuario.

**Obtener negocio por dominio web:**
```sql
SELECT b.*, c.id AS collection_id, c.name AS collection_name, c.type AS collection_type
FROM businesses b
JOIN channels ch ON ch.business_id = b.id
JOIN business_collections bc ON bc.business_id = b.id
JOIN collections c ON c.id = bc.collection_id
WHERE ch.channel_type = 'web_widget'
  AND ch.identifier = 'bufetelex.com';
```

---

## 2. BASE DE DATOS VECTORIAL (ChromaDB)

### 2.1. Estructura de un Chunk

| Campo | Tipo | Descripción |
|-------|------|-------------|
| `id` | `string` | UUID v4 generado por el sistema. |
| `embedding` | `float[]` | Vector de 3072 dimensiones (Gemini Embedding 2). |
| `document` | `string` | Contenido textual del chunk (Markdown o descripción de imagen). |
| `metadata` | `dict` | Metadatos estandarizados (ver sección 2.2). |

### 2.2. Metadatos Estándar

| Campo | Tipo | Presencia | Descripción |
|-------|------|-----------|-------------|
| `document_id` | `string` | Siempre | UUID del documento original. |
| `collection_id` | `string` | Siempre | UUID de la colección a la que pertenece. |
| `source_filename` | `string` | Siempre | Nombre original del archivo subido. |
| `type` | `string` | Siempre | `text`, `image` o `entity`. |
| `chunking_strategy` | `string` | Siempre | `entity` (catálogos) o `recursive` (documentos). |
| `page_number` | `integer` | Solo PDF | Número de página (1‑based). |
| `page_type` | `string` | Solo PDF | `LOCAL`, `OCR` o `OMITIDA`. |
| `image_url` | `string` | Chunks `image` o `entity` | URL pública de la imagen principal. |
| `gallery` | `list[string]` | Chunks `entity` con múltiples imágenes | Lista de URLs adicionales. |
| `sku` | `string` | Chunks `entity` | SKU del producto. |
| `price` | `number` | Chunks `entity` | Precio del producto. |
| `brand` | `string` | Chunks `entity` | Marca. |
| `category` | `string` | Chunks `entity` | Categoría. |
| `entity_index` | `integer` | Chunks `entity` | Índice del producto en el array JSON original. |
| `chunk_index` | `integer` | Chunks de documentos largos | Índice secuencial dentro del documento. |

### 2.3. Ejemplos de Chunks en JSON

**Chunk de catálogo (tipo `entity`):**

```json
{
  "id": "a1b2c3d4-...",
  "embedding": [0.0123, -0.0456, ...],
  "document": "## Adidas Forum Bold\nZapatillas urbanas con suela gruesa...",
  "metadata": {
    "document_id": "254e4bbd-7bdf-48e7-b8a1-1dbc79e33724",
    "collection_id": "aa0cfdf5-3539-4317-b693-7b742f413a91",
    "source_filename": "productos_aeternum.json",
    "type": "entity",
    "chunking_strategy": "entity",
    "page_number": 1,
    "page_type": "TEXT",
    "image_url": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400",
    "gallery": [
      "https://images.unsplash.com/photo-1608231387042-66d1773070a5?w=400"
    ],
    "sku": "ADI-FORUM-BB",
    "price": 3200,
    "brand": "Adidas",
    "category": "Tenis",
    "entity_index": 0
  }
}
```

**Chunk de documento PDF (tipo `text`):**

```json
{
  "id": "b2c3d4e5-...",
  "embedding": [0.0789, -0.0321, ...],
  "document": "En la página 12 del informe se detalla el procedimiento de mantenimiento...",
  "metadata": {
    "document_id": "1629ea50-0af3-4e1a-9ebb-f9a6bd683e84",
    "collection_id": "c0572f89-f251-4b54-9aad-a5fbafcf5604",
    "source_filename": "Informe-prueba2.pdf",
    "type": "text",
    "chunking_strategy": "recursive",
    "page_number": 12,
    "page_type": "OCR",
    "chunk_index": 3
  }
}
```

### 2.4. Uso de los Metadatos en Aethelgard

- Las herramientas de búsqueda en `modules/sales/tools/search_products.py` filtran por `collection_id` y por campos del metadata como `brand`, `category`, `price`.
- Las herramientas de búsqueda en `modules/documents/tools/search_documents.py` filtran por `collection_id` y usan `page_number` y `source_filename` para citar fuentes.
- El `BusinessResolver` en `infrastructure/tenant/` usa las tablas relacionales para obtener el `collection_id` y los datos del negocio, que se inyectan en el prompt del agente.

---

## 3. EJEMPLOS COMPLETOS DE DATOS EN JSON

### Ejemplo 1: Tienda de tenis (RunStore) – Catálogo de ventas

```json
{
  "user": {
    "id": "u1-12345678-...",
    "email": "juan@runstore.com",
    "full_name": "Juan Pérez",
    "created_at": "2026-01-15T10:00:00Z"
  },
  "business": {
    "id": "b1-abcdefgh-...",
    "user_id": "u1-12345678-...",
    "business_name": "RunStore",
    "business_type": "calzado deportivo",
    "description": "Tienda especializada en tenis para correr, entrenamiento y lifestyle. Marcas: Adidas, Nike, New Balance, Asics. Líneas: amortiguación, estabilidad, minimalistas.",
    "purpose": "Ayudar a cada corredor a encontrar el calzado perfecto para mejorar su rendimiento y prevenir lesiones.",
    "vision": "Ser la tienda de referencia en calzado de running en el país, ofreciendo asesoría experta y personalizada.",
    "target_audience": "Corredores amateur y avanzados de 20 a 50 años, preocupados por su salud y rendimiento.",
    "tone_of_voice": "cercano y motivador, con conocimiento técnico",
    "special_instructions": "Preguntar siempre: tipo de pisada, distancia semanal, tipo de superficie. Ofrecer análisis de pisada gratuito en tienda. No recomendar zapatillas de competición a principiantes.",
    "created_at": "2026-01-15T10:00:00Z"
  },
  "channels": [
    {
      "id": "ch1-...",
      "business_id": "b1-abcdefgh-...",
      "channel_type": "whatsapp_cloud_api",
      "identifier": "123456789012345",
      "is_active": true,
      "config": { "phone_number": "+5215551234567" },
      "created_at": "2026-01-15T10:00:00Z"
    },
    {
      "id": "ch2-...",
      "business_id": "b1-abcdefgh-...",
      "channel_type": "web_widget",
      "identifier": "runstore.com",
      "is_active": true,
      "config": {},
      "created_at": "2026-01-15T10:00:00Z"
    }
  ],
  "business_collections": [
    { "id": "bc1-...", "business_id": "b1-abcdefgh-...", "collection_id": "col-catalog-001", "created_at": "2026-01-15T10:00:00Z" },
    { "id": "bc2-...", "business_id": "b1-abcdefgh-...", "collection_id": "col-docs-001", "created_at": "2026-01-15T10:00:00Z" }
  ],
  "collections": [
    { "id": "col-catalog-001", "name": "Catálogo RunStore", "type": "catalog", "document_count": 15, "total_chunks": 120, "created_at": "2026-01-15T10:00:00Z" },
    { "id": "col-docs-001", "name": "Políticas de devolución", "type": "document", "document_count": 3, "total_chunks": 25, "created_at": "2026-01-15T10:00:00Z" }
  ]
}
```

### Ejemplo 2: Electrodomésticos (ElectroHogar) – Solo catálogo

```json
{
  "user": {
    "id": "u2-...",
    "email": "maria@electrohogar.com",
    "full_name": "María García",
    "created_at": "2026-02-20T08:30:00Z"
  },
  "business": {
    "id": "b2-...",
    "user_id": "u2-...",
    "business_name": "ElectroHogar",
    "business_type": "electrodomésticos",
    "description": "Venta de electrodomésticos para el hogar: refrigeradores, lavadoras, estufas, microondas, aires acondicionados. Marcas: Samsung, LG, Whirlpool, Mabe.",
    "purpose": "Facilitar la vida de las familias con tecnología eficiente y accesible.",
    "vision": "Ser la cadena de electrodomésticos más confiable del país, ofreciendo los mejores precios y servicio postventa.",
    "target_audience": "Familias, parejas jóvenes y personas que equipan su primer hogar.",
    "tone_of_voice": "profesional y asesor, con lenguaje claro y sin tecnicismos",
    "special_instructions": "Mencionar siempre el consumo energético. Ofrecer comparativas de eficiencia. Preguntar por dimensiones del espacio disponible. Dar prioridad a productos con garantía extendida.",
    "created_at": "2026-02-20T08:30:00Z"
  },
  "channels": [
    { "id": "ch3-...", "business_id": "b2-...", "channel_type": "whatsapp_cloud_api", "identifier": "987654321098765", "is_active": true, "config": { "phone_number": "+5215557654321" }, "created_at": "2026-02-20T08:30:00Z" }
  ],
  "business_collections": [
    { "id": "bc3-...", "business_id": "b2-...", "collection_id": "col-catalog-002", "created_at": "2026-02-20T08:30:00Z" }
  ],
  "collections": [
    { "id": "col-catalog-002", "name": "Catálogo ElectroHogar", "type": "catalog", "document_count": 8, "total_chunks": 200, "created_at": "2026-02-20T08:30:00Z" }
  ]
}
```

### Ejemplo 3: Ropa casual (ModaUrbana) – Catálogo y documentos de políticas

```json
{
  "user": {
    "id": "u3-...",
    "email": "carlos@modaurbana.com",
    "full_name": "Carlos López",
    "created_at": "2026-03-10T14:15:00Z"
  },
  "business": {
    "id": "b3-...",
    "user_id": "u3-...",
    "business_name": "ModaUrbana",
    "business_type": "ropa casual",
    "description": "Ropa casual para hombre y mujer: camisetas, jeans, chaquetas, vestidos. Marcas: Zara, H&M, Pull&Bear, Bershka. Colecciones de temporada.",
    "purpose": "Vestir a jóvenes y adultos con estilo actual y precios accesibles.",
    "vision": "Convertirnos en la tienda de moda preferida por los millennials y centennials.",
    "target_audience": "Hombres y mujeres de 18 a 35 años, interesados en moda, tendencias y estilo personal.",
    "tone_of_voice": "cercano y con onda, usando lenguaje juvenil pero respetuoso",
    "special_instructions": "Sugerir combinaciones de outfits. Informar sobre tallas disponibles y guía de tallas. Ofrecer descuentos por compras mayores a 3 prendas. Recordar política de devoluciones.",
    "created_at": "2026-03-10T14:15:00Z"
  },
  "channels": [
    { "id": "ch4-...", "business_id": "b3-...", "channel_type": "whatsapp_cloud_api", "identifier": "111122223333444", "is_active": true, "config": { "phone_number": "+5215551112222" }, "created_at": "2026-03-10T14:15:00Z" },
    { "id": "ch5-...", "business_id": "b3-...", "channel_type": "web_widget", "identifier": "modaurbana.com", "is_active": true, "config": {}, "created_at": "2026-03-10T14:15:00Z" }
  ],
  "business_collections": [
    { "id": "bc4-...", "business_id": "b3-...", "collection_id": "col-catalog-003", "created_at": "2026-03-10T14:15:00Z" },
    { "id": "bc5-...", "business_id": "b3-...", "collection_id": "col-docs-002", "created_at": "2026-03-10T14:15:00Z" }
  ],
  "collections": [
    { "id": "col-catalog-003", "name": "Catálogo ModaUrbana", "type": "catalog", "document_count": 20, "total_chunks": 350, "created_at": "2026-03-10T14:15:00Z" },
    { "id": "col-docs-002", "name": "Políticas de devolución y privacidad", "type": "document", "document_count": 2, "total_chunks": 15, "created_at": "2026-03-10T14:15:00Z" }
  ]
}
```

### Ejemplo 4: Documentos legales (Bufete Lex) – Solo documentos, sin ventas

```json
{
  "user": {
    "id": "u5-...",
    "email": "abogado@bufetelex.com",
    "full_name": "Lic. Roberto Sánchez",
    "created_at": "2026-04-01T09:00:00Z"
  },
  "business": {
    "id": "b5-...",
    "user_id": "u5-...",
    "business_name": "Bufete Lex",
    "business_type": "servicios legales",
    "description": null,
    "purpose": null,
    "vision": null,
    "target_audience": null,
    "tone_of_voice": "formal y preciso, citando siempre el artículo correspondiente",
    "special_instructions": "Solo responder con información contenida en los documentos. Si no se encuentra, indicar 'No consta en los documentos disponibles'. Nunca dar opiniones personales ni interpretaciones libres.",
    "created_at": "2026-04-01T09:00:00Z"
  },
  "channels": [
    { "id": "ch6-...", "business_id": "b5-...", "channel_type": "web_widget", "identifier": "bufetelex.com", "is_active": true, "config": {}, "created_at": "2026-04-01T09:00:00Z" }
  ],
  "business_collections": [
    { "id": "bc6-...", "business_id": "b5-...", "collection_id": "col-docs-legal-001", "created_at": "2026-04-01T09:00:00Z" }
  ],
  "collections": [
    { "id": "col-docs-legal-001", "name": "Legislación Mercantil 2026", "type": "document", "document_count": 5, "total_chunks": 80, "created_at": "2026-04-01T09:00:00Z" }
  ]
}
```

---

## 4. NOTA SOBRE EL USO DE `businesses` EN AMBOS MÓDULOS

- **Para ventas:** Los campos `description`, `purpose`, `vision`, `target_audience` y `special_instructions` son esenciales para construir un agente persuasivo y conocedor del producto. El `loader.py` de ventas los inyecta en el prompt.
- **Para documentos:** Muchos de esos campos serán nulos porque no aplican. El `loader.py` de documentos solo tomará `business_name`, `tone_of_voice` y `special_instructions`. El sistema funciona perfectamente sin los campos de ventas; la flexibilidad de la tabla permite ambos escenarios sin modificaciones.

---

## 5. MANTENIMIENTO DE LOS CONTRATOS

- **Versión del contrato:** Se versiona siguiendo **SemVer**. Cualquier adición de campo nuevo es un cambio *minor*; la eliminación o renombrado es un cambio *major*.
- **Sincronización:** Como el paquete `contracts/` está duplicado en ambos repositorios, cualquier cambio debe aplicarse en ambos lados simultáneamente.
- **Futuro:** Cuando el sistema crezca, `contracts/` se moverá a un repositorio independiente `nexa-contracts` y se instalará como dependencia con `pip` desde un índice privado o público.

---

**Autor:** Ever Mamani Vicente  
**Fecha:** 24 de abril de 2026  
**Versión:** 1.2.0
```