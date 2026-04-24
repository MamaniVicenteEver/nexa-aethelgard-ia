# Lista de campos de metadatos que pueden usarse en filtros where de ChromaDB
CATALOG_METADATA_FIELDS = [
    "brand",
    "category",
    "price",
    "sku",
    "entity_index",
    "image_url",
    "gallery",
]

DOCUMENT_METADATA_FIELDS = [
    "page_number",
    "page_type",
    "chunk_index",
    "source_filename",
]

# Todos los metadatos estándar que Nexa escribe en cualquier chunk
ALL_METADATA_FIELDS = [
    "document_id",
    "collection_id",
    "source_filename",
    "type",
    "chunking_strategy",
    "page_number",        # solo en PDF
    "page_type",          # solo en PDF
    "image_url",          # en entity/image
    "gallery",            # en entity con galería
    "sku",
    "price",
    "brand",
    "category",
    "entity_index",
    "chunk_index",
]