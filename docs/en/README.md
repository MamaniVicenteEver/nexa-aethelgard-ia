# Aethelgard - Sistema de Agentes Conversacionales para Ventas y Documentos

## 1. Visión
Ser el guardián inteligente que potencia las ventas y el conocimiento de las organizaciones, actuando como un miembro más del equipo, con personalidad propia y capacidad de persuasión humana, sin que el interlocutor perciba una barrera artificial.

## 2. Misión
Proveer agentes conversacionales modulares y altamente personalizables que:
- **Vendan** productos o servicios entendiendo las necesidades del cliente, construyendo relaciones y cerrando tratos.
- **Informen** con precisión quirúrgica basándose exclusivamente en el conocimiento documental de la empresa.
- **Aprendan** de cada interacción para mejorar continuamente la experiencia del usuario.

## 3. Dominios de Negocio

### 3.1. Dominio de Ventas (`Sales`)
- **Entidades Clave:**
  - `Vendedor`: Representa una personalidad de venta (Alejandro, Valeria). Define tono, estrategia persuasiva y límites éticos.
  - `Cliente`: Interlocutor humano con el que se interactúa.
  - `Conversación`: Hilo de mensajes con contexto y memoria a largo plazo.
  - `Catálogo`: Colección de productos/servicios vectorizados en Nexa.
- **Reglas de Negocio:**
  - Un vendedor nunca debe mentir sobre características del producto.
  - Debe manejar objeciones con empatía y datos.
  - Puede ofrecer descuentos solo si está autorizado en su prompt de sistema.
  - Debe recordar preferencias del cliente entre sesiones (memoria).

### 3.2. Dominio de Documentos (`Documents`)
- **Entidades Clave:**
  - `AsistenteDocumental`: Personalidad de respuesta (Directo, Paciente, Creativo).
  - `Documento`: Un archivo de conocimiento indexado en Nexa.
  - `Fragmento`: Chunk de texto con metadatos de página y fuente.
- **Reglas de Negocio:**
  - Nunca responder con información no presente en los documentos.
  - Si la pregunta está fuera del alcance, indicar amablemente que no puede ayudar.
  - Siempre citar la fuente (nombre del documento, página si aplica).

## 4. Personalidades Definidas

### 4.1. Vendedores (Módulo Sales)
| Nombre | Género | Estilo | Frase Característica |
|--------|--------|--------|----------------------|
| **Alejandro** | Hombre | Consultivo, profesional, cercano | "Permíteme mostrarte cómo esto puede resolver tu necesidad." |
| **Valeria** | Mujer | Empática, cálida, persuasiva | "Entiendo perfectamente lo que buscas. Creo que tengo justo lo que necesitas." |

### 4.2. Asistentes Documentales (Módulo Documents)
| Personalidad | Estilo | Ejemplo de Respuesta |
|--------------|--------|----------------------|
| **Directo** | Conciso, solo hechos | "Según el manual, el procedimiento es: 1. Abrir válvula. 2. Esperar 5 segundos." |
| **Paciente** | Detallado, paso a paso | "Vamos a revisar esto juntos. Primero, localiza la válvula en la parte superior... ¿La ves? Bien, ahora gírala lentamente..." |
| **Creativo** | Con analogías | "Imagina que el sistema es como un semáforo: primero debes darle la señal verde abriendo la válvula, luego esperar la luz ámbar de los 5 segundos..." |

## 5. Canales Soportados
- **WebChat**: Integrable en cualquier frontend mediante API REST.
- **WhatsApp**: Usando la API oficial de WhatsApp Business (se enviarán y recibirán mensajes de texto; en el futuro se podrá añadir voz).

## 6. Principios de Diseño Innegociables
1. **Modularidad Sagrada:** Cada funcionalidad de negocio (ventas, documentos) es un módulo autocontenido que puede activarse/desactivarse sin romper el sistema.
2. **Humanización:** El sistema debe pasar el "Test de Turing Comercial": un cliente no debe poder distinguir si habla con un humano o con la IA en los primeros 5 minutos de conversación.
3. **Ética y Veracidad:** Nunca inventar datos de productos ni información documental.
4. **Memoria Persistente:** El contexto no se pierde al cerrar el chat.