# Ingeniería Profesional de Inteligencia Artificial — INNODIT

Curso audiovisual independiente, en español, para un desarrollador senior de PHP/Laravel que incorpora Python y busca construir, adaptar, evaluar, integrar y operar sistemas de IA.

## Ejecutar localmente
Desde la raíz del repositorio:

    php artisan serve

Abrir http://127.0.0.1:8000/cursos/ia/ si Laravel sirve public/. Alternativa estática:

    python -m http.server 8000 --directory public/cursos/ia

Abrir http://127.0.0.1:8000. No abrir index.html con file:// porque course.json se carga mediante fetch.

## Contenido
- 4 niveles, 16 módulos y 32 lecciones.
- Fundamentos matemáticos, Python científico, ML, Deep Learning, Transformers, LLM, RAG, vector stores, fine-tuning, LoRA/QLoRA, agentes, MCP, MLOps, LLMOps, integración empresarial y seguridad.
- Reproductor con audio local MP3, subtítulos, velocidad, volumen, búsqueda y avance automático entre lecciones cuando termina el audio.
- Progreso local en localStorage; completar depende de aprobar la comprobación o declarar el reto práctico ejecutado, nunca solo del tiempo.
- Laboratorios Python con datos sintéticos y ejemplos de PyTorch, scikit-learn, FastAPI, pgvector y PEFT.

## Estado honesto de esta versión
La interfaz, el currículo y los laboratorios están incorporados. El generador de narración Piper está incluido, pero los 32 MP3 todavía deben generarse y escucharse en un equipo con Piper y ffmpeg. La plataforma no simula que ya existen audios. El informe y certificado institucional requieren evaluación final, configuración de la identidad emisora y publicación del mecanismo de verificación; no se emite una acreditación externa ni se inventa una firma.

## Arquitectura didáctica
- Utilizar un modelo: invocar inferencia sin modificar pesos.
- Construir un sistema: conectar modelo, datos, herramientas, reglas, evaluación, interfaz y operación.
- RAG: recuperar evidencia externa en tiempo de consulta; no es entrenamiento.
- Fine-tuning: actualizar parámetros del modelo con un dataset de entrenamiento.
- LoRA/QLoRA: entrenar adaptadores pequeños, manteniendo congelada la mayor parte o la totalidad de los pesos base.
- Entrenamiento desde cero: aprender todos los parámetros desde una inicialización nueva; requiere datos y cómputo de otra escala.

## Repositorios INNODIT inspeccionados
- Cambios Jotta: AnthonyFilgueira/cambios_jota; workspace AnthonyFilgueira/workspace_cambios_jotta. El workspace lo identifica como multitenant y documenta FlowPay/Cambios Jotta. No se conectan servicios ni se modifican datos productivos desde este curso.
- Organízate: Innodite/organizate. Su README documenta una aplicación multitenant de gestión administrativa personal, familiar y de negocios; Laravel 13, Suite Innodite, stancl/tenancy, permisos y auditoría.
- Trayecta: AnthonyFilgueira/trayecta; workspace AnthonyFilgueira/workspace_trayecta. El workspace lo describe como CV multitenant, perfiles laborales y adaptación de CV a ofertas con IA. Las reglas prohíben que Trayecta postule o envíe propuestas en nombre del usuario.
- Suite: Innodite/suite. Biblioteca compartida de componentes y módulos para los productos Innodite.
- Potenciate: no apareció un repositorio con ese nombre entre los repositorios accesibles de la cuenta/organización inspeccionados; no se inventa una arquitectura ni una oportunidad de integración.

Las oportunidades descritas en el módulo 12 son hipótesis didácticas, no funcionalidades afirmadas. Antes de integrarlas hay que revisar módulos, contratos, permisos, datos y pruebas del producto correspondiente.

## Seguridad de datos
Trabaja solo con datasets sintéticos o datos públicos con licencia. La identidad del tenant y los permisos deben derivarse de autenticación de backend; jamás del prompt o de un campo manipulable por el navegador. Prueba explícitamente el acceso cruzado entre tenants.

## Investigación laboral y fuentes
Ver docs/research-laboral.md. La fotografía de vacantes está fechada el 04-12-2026 y no representa un censo exhaustivo del mercado.


## Interfaz y experiencia de aprendizaje
La experiencia utiliza una identidad visual premium INNODIT, dashboard con métricas derivadas del progreso real, navegación lateral adaptable, controles accesibles y estilos responsive. La auditoría UX/UI y los criterios de verificación están documentados en docs/ux-audit.md.
