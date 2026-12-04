# Investigación laboral — IA, ML, LLM y MLOps
**Fecha de captura: 4 de diciembre de 2026.** Ubicaciones y requisitos se transcriben de anuncios y listados accesibles en la fecha de consulta. Las páginas agregadoras pueden cambiar; una cifra de resultados de búsqueda no equivale a vacantes únicas ni a una estadística oficial.

## Vacantes observadas

| Fecha observada / publicación | Empresa | Cargo | Ubicación / modalidad | Requisitos y tecnologías visibles |
|---|---|---|---|---|
| 04-12-2026; listado LinkedIn reciente | BairesDev | AI Engineer (RAG) | Lima / remoto desde Perú | Título visible y enfoque RAG; la ficha indexada no expuso el detalle técnico completo. No se atribuyen requisitos no visibles. |
| 04-12-2026; listado LinkedIn reciente | BairesDev | Machine Learning Engineer | Cajamarca / remoto | Cargo remoto para Perú; el listado no expuso requisitos completos. |
| 04-12-2026; anuncio aprox. 3 semanas antes | Belcorp | Artificial Intelligence Engineer | Lima, Perú | Python, SQL, Git, APIs, LLMs, RAG, embeddings, bases vectoriales, LangChain/LangGraph/CrewAI, fundamentos ML, evaluación (golden sets/LLM-as-judge), cloud, contenedores y CI/CD. |
| 04-12-2026; ficha visible en Indeed | Credicorp Capital | AI Engineer | Lima, Perú | Soluciones GenAI y agentes end-to-end; RAG, integraciones, evaluación, interfaces; colaboración con Data Engineering, Arquitectura y Cloud MLOps. |
| Publicado 27-10-2026 | Workana | AI Engineer | Remoto, abierto a países LATAM incluido Perú | Python y C#; REST, backend, microservicios, Azure, LangChain/Semantic Kernel, RAG, embeddings, vector search; inglés C1. React/TypeScript aparece como deseable. |
| 04-12-2026; listado actualizado 02-12-2026 | Truelogic | Senior MLOps Engineer — Advertising | Remoto, Latinoamérica | El agregador identifica cargo y región; el detalle de requisitos no se capturó completo, por lo que no se infieren herramientas. |
| 04-12-2026; listado actualizado 02-12-2026 | CI&T | AI Solution Architect | Remoto LATAM / Brasil | El listado muestra Python en la ficha; requisitos completos pendientes de verificación en publicación del empleador. |
| 04-12-2026; listado actualizado 02-12-2026 | Muttdata | Machine Learning Engineer — Databricks | Remoto LATAM | El listado identifica Python/Databricks y rol ML; validar detalle con empleador antes de postular. |

| 04-12-2026; vacantes publicadas en el portal | Mindshaker Talent | AI and LLM Engineer (Junior, Mid, Senior) | Remoto, Latinoamérica | Python, LangChain, proveedores OpenAI/Anthropic y Qdrant; el nivel mid añade LlamaIndex/Pinecone y RAG/MLOps; senior incluye seguridad contra prompt injection. |
| 04-12-2026; ficha indexada aprox. 3 semanas antes | Bask Health | Applied AI Engineer — Patient Experience | Remoto, Brasil | Etiquetas visibles: Python, TypeScript y JavaScript; el detalle completo debe confirmarse en la publicación original. |

## Obligatorio frente a deseable (solo cuando el anuncio lo etiqueta)
- **Workana — AI Engineer:** la ficha separa explícitamente must-have (Python, C#, REST/backend/microservicios, Azure, LLM, LangChain o Semantic Kernel, RAG, embeddings, vector search, inglés C1 y residencia LATAM) de nice-to-have (React y TypeScript).
- **Belcorp — Artificial Intelligence Engineer:** el anuncio enumera Python, SQL, Git, APIs, LLMs, RAG, embeddings, bases vectoriales, frameworks de agentes, fundamentos ML, evaluación, cloud, contenedores y CI/CD bajo «lo que buscamos»; no separa formalmente obligatorios y deseables.
- **Credicorp Capital — AI Engineer:** la ficha describe misión y áreas de trabajo, pero no expone una lista formal de must-have/nice-to-have.
- **BairesDev, Truelogic, CI&T y Muttdata en los listados consultados:** algunos resultados solo exponen cargo, ubicación y etiquetas. No se convierten esas etiquetas en requisitos obligatorios sin una descripción del empleador.

## Señales observadas, no porcentajes universales
- En Perú aparecen roles que combinan ingeniería de software con RAG, agentes, LLMs, evaluación y despliegue; los anuncios de Belcorp y Credicorp Capital lo muestran explícitamente.
- Para posiciones remotas LATAM, Python, APIs, nube, RAG, embeddings y plataformas de datos aparecen en las fichas consultadas.
- El trabajo de producción exige más que prompts: evaluación, seguridad, observabilidad, CI/CD y control de costos.
- La demanda de MLOps se cruza con plataformas cloud, despliegue y operación de modelos. El detalle varía por empresa.
- No se identificó en esta muestra una vacante suficientemente detallada de Deep Learning Engineer; esa ruta se enseña por profundidad técnica, no por demanda cuantificada.
- No se calculan porcentajes de habilidades a partir de esta muestra. Los contadores de portales son propios del sitio y no se suman ni se tratan como vacantes únicas.

## Rutas y competencias

| Ruta | Competencias principales | Módulos | Evidencia de portfolio |
|---|---|---|---|
| AI / Applied AI Engineer | APIs, Python, RAG, agentes, evaluación, producto, seguridad, cloud | 02, 05–07, 09–14 | RAG multitenant integrado con backend |
| Machine Learning Engineer | datasets, features, ML clásico, validación, serving, monitoreo | 01–04, 10, 13–15 | Modelo tabular con baseline, métricas y serving |
| LLM Engineer | Transformers, tokenización, inferencia, evaluación, serving y adaptación | 05–10, 13–15 | Benchmark de modelos y adaptador LoRA evaluado |
| Deep Learning Engineer | cálculo, redes neuronales, CNN, secuencias, Transformers, GPU | 01, 04, 05, 08 | Experimentos PyTorch reproducibles |
| MLOps Engineer | pipelines, versionado, registro, CI/CD, serving, observabilidad, infraestructura | 02, 04, 10, 11, 13, 14 | Pipeline versionado con MLflow y release gates |
| AI Architect / Solution Architect | requisitos, trade-offs, seguridad, integración, coste, gobernanza | 05–14, 16 | Diseño de sistema con ADR, threat model y benchmark |

## Matriz demanda–profundidad–módulos–proyectos–evaluación

| Señal observada | Profundidad | Módulos | Proyecto | Evaluación |
|---|---|---|---|---|
| Python, APIs, backend y cloud | Aplicación e ingeniería | 02, 11 | Servicio FastAPI consumido desde Laravel | Contratos, autenticación, idempotencia y tests |
| RAG, embeddings, vector search | Sistemas y recuperación | 06, 07, 14 | RAG con pgvector y búsqueda híbrida | Recall@k, MRR, citas, abstención y aislamiento |
| Agentes y tool calling | Orquestación, permisos y control | 09, 13 | Agente con herramientas de solo lectura | Éxito de tarea, acciones inválidas y revisión humana |
| ML y entrenamiento | Matemáticas, datos, algoritmos y validación | 01–04, 08 | Clasificador tabular | F1/ROC-AUC según problema, leakage y baseline |
| Fine-tuning y adaptación | Dataset, SFT, PEFT, reproducibilidad | 08, 15 | Adaptador LoRA | Comparación antes/después en golden set |
| MLOps, CI/CD y observabilidad | Ingeniería de producción | 10, 11, 13 | Modelo registrado y servido | Linaje, latencia, rollback, drift y coste |

## Fuentes de vacantes
- LinkedIn Perú — AI Engineer: https://pe.linkedin.com/jobs/ai-engineer-empleos
- Belcorp — Artificial Intelligence Engineer, Lima: https://pe.linkedin.com/jobs/view/artificial-intelligence-engineer-at-belcorp-4487778082
- Credicorp Capital — AI Engineer, Lima: https://pe.indeed.com/viewjob?jk=6cfe04dde70eda45
- Workana — AI Engineer, remoto LATAM (27-10-2026): https://remotehunt.app/job/workana-ai-engineer-fc6167b6-b344-4a22-9988-21e309d561d7
- Remoteli — Machine Learning remoto LATAM (actualizado 02-12-2026): https://remoteli.io/remote-machine-learning-jobs/latin-america
- Remoteli — LLM remoto LATAM (actualizado 02-12-2026): https://remoteli.io/remote-llm-jobs/latin-america
- Mindshaker Talent — vacantes AI/LLM y ML: https://mindshaker-talent.com/en/find-jobs\n- Jobs Every Hour — Applied AI Engineer en LATAM: https://jobseveryhour.com/locations/latin-america/skills/rag/
- Jobs Every Hour — vacantes RAG LATAM: https://jobseveryhour.com/locations/latin-america/skills/rag/

## Limitaciones
Las vacantes se observan en fuentes públicas y agregadores; no se garantizan vigentes al momento de lectura. Algunas fichas indexadas exponen título/ubicación, pero no descripción completa. Antes de postular, abrir el anuncio del empleador y confirmar fecha, modalidad, países elegibles, requisitos y estado.
