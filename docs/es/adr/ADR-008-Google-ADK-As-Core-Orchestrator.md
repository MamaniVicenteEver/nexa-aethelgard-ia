# ADR-008: Google ADK como Orquestador Central de Aethelgard

## Estado
Aceptado

## Contexto
Aethelgard requiere un sistema de agentes conversacionales modulares con personalidades múltiples, memoria a largo plazo y flujos de trabajo complejos. Se evaluó construir un orquestador propio frente a adoptar Google ADK.

## Decisión
Adoptar Google ADK como framework de orquestación de agentes, integrándolo en la arquitectura hexagonal existente.

## Consecuencias
- **Positivas:** Sesiones, memoria, jerarquía de agentes y herramientas vienen predefinidas. Reducción drástica del código de orquestación.
- **Negativas:** Acoplamiento a un producto de Google. Se mitiga definiendo puertos propios para agentes y memoria.
- **Estructura:** `core/agents/` para el root agent y flujos. `modules/` para agentes de negocio. `infrastructure/adk/` para adaptadores de sesión/memoria.