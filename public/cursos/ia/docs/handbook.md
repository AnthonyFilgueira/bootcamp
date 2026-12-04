# Manual técnico de referencia — Ingeniería de IA

Este manual complementa las clases. Los laboratorios son ejecutables donde se indica; los diagramas son conceptuales. No confundas una representación didáctica con una medición.

## 1. Matemáticas que sí necesitas para ingeniería de IA

### Vectores, matrices y tensores
Un vector es una lista ordenada de magnitudes. Una matriz organiza vectores por filas y columnas. Un tensor generaliza esta idea a más dimensiones. En ML, una matriz de características suele tener forma N × D: N observaciones y D variables. Una capa lineal calcula:

`y = XW + b`

El producto matricial transforma las características. Las dimensiones deben ser compatibles: si X es N×D, W debe ser D×K y el resultado N×K.

### Probabilidad y estadística
Una probabilidad cuantifica incertidumbre. Una distribución describe resultados posibles; una muestra es una observación de esa distribución. Media, mediana, varianza y cuantiles resumen datos, pero no sustituyen revisar su forma. La correlación mide asociación lineal, no causalidad. La probabilidad condicional P(A|B) es central en clasificación y en la interpretación de predicciones.

### Cálculo y optimización
La derivada mide el cambio local de una función. Para varias variables, el gradiente reúne derivadas parciales. Descenso por gradiente actualiza θ:

`θ(t+1) = θ(t) − η ∇L(θ)`

η es la tasa de aprendizaje. Si es demasiado grande, el entrenamiento puede divergir; si es demasiado pequeña, puede avanzar lentamente. Backpropagation aplica la regla de la cadena para calcular gradientes de parámetros en redes neuronales.

### Funciones de pérdida
- Regresión: MAE penaliza el error absoluto; MSE eleva errores al cuadrado y castiga más los grandes.
- Clasificación: cross-entropy compara distribución objetivo y predicha.
- Ranking: pairwise/listwise losses ordenan elementos.
- Generación: causal language modeling optimiza la probabilidad del siguiente token.

No selecciones una pérdida por costumbre: deriva de la tarea y del costo de errores.

## 2. Machine Learning: seleccionar el algoritmo

1. Define unidad de predicción, momento de decisión y costo de falsos positivos/negativos.
2. Construye una baseline simple.
3. Divide datos respetando tiempo, grupos y entidades.
4. Ajusta preprocesamiento dentro de un Pipeline.
5. Evalúa con métricas alineadas al negocio.
6. Revisa calibración, sesgo, drift y estabilidad.
7. Registra modelo, dataset, features y umbral.

### Algoritmos
- Regresión lineal/logística: baseline interpretable y rápida.
- Árbol de decisión: reglas no lineales y fácil inspección, con riesgo de alta varianza.
- Random Forest: bagging de árboles; reduce varianza.
- Gradient Boosting / XGBoost: árboles secuenciales que corrigen errores; muy competitivos en tabular.
- SVM: margen máximo; sensible a escalado y coste computacional en datasets grandes.
- K-means: clustering por centroides, sensible a escala y k.
- DBSCAN: grupos por densidad y puntos de ruido; sensible a parámetros.
- Aprendizaje por refuerzo: un agente aprende una política π(a|s) maximizando retorno acumulado en un entorno. Se usa cuando acciones afectan estados futuros; no es simplemente clasificación con etiquetas.

### Métricas
Accuracy puede ocultar fallos con clases desbalanceadas. Precision responde «de los positivos predichos, cuántos eran positivos»; recall responde «de los positivos reales, cuántos detectamos». F1 combina ambas mediante media armónica. ROC-AUC mide ordenamiento a través de umbrales; PR-AUC es especialmente informativa cuando la clase positiva es rara. Para regresión, MAE es interpretable; RMSE penaliza más errores grandes. Para clustering, silhouette es una señal, no prueba de utilidad.

## 3. Deep Learning y frameworks

Una red neuronal aplica una composición de funciones parametrizadas. En clasificación, la última capa suele producir logits; cross-entropy combina logits con etiquetas. El ciclo típico es: cargar batch, forward, calcular loss, limpiar gradientes, backward y optimizer.step.

### Arquitecturas
- MLP: capas densas para datos vectoriales.
- CNN: filtros compartidos detectan patrones locales; pooling reduce resolución.
- RNN: mantiene estado secuencial; LSTM añade compuertas para gestionar dependencias largas.
- Transformer: atención permite relacionar posiciones y paralelizar entrenamiento de secuencias.

### PyTorch frente a TensorFlow
PyTorch es la prioridad del curso por su uso extendido en investigación, modelos abiertos y ecosistema Hugging Face; el grafo dinámico facilita depuración y experimentación. TensorFlow/Keras sigue siendo importante en organizaciones con infraestructura existente, despliegues móviles/edge y equipos que ya dominan su stack. No es necesario aprender ambos con la misma profundidad al inicio: dominar tensores, autograd, dataloaders, entrenamiento y evaluación en PyTorch da una base transferible.

### GPU y CUDA
La GPU acelera operaciones matriciales, pero mover datos, tokenizar y esperar I/O puede ser el cuello de botella. Mide uso, VRAM, throughput, tiempo por batch y p95. CUDA es el ecosistema de cómputo de NVIDIA; PyTorch ofrece builds compatibles. Antes de comprar hardware, mide un modelo pequeño y estima batch size, longitud de secuencia y memoria de activaciones.

## 4. Transformers y modelos de lenguaje

Un tokenizer convierte texto en IDs de tokens. Un embedding transforma cada ID en un vector. La atención escalada usa consultas Q, claves K y valores V:

`Attention(Q,K,V) = softmax(QKᵀ / √dₖ)V`

Multi-head attention aprende varias relaciones en paralelo. La posición se codifica para que el modelo distinga el orden. En un decoder causal, la máscara impide atender a tokens futuros. El modelo produce logits y un decodificador selecciona el siguiente token. Temperatura, top-p, top-k y penalizaciones cambian diversidad y repetición; no sustituyen una buena evaluación.

### Selección de modelo
Evalúa el mismo conjunto de casos y compara:
- calidad de tarea y robustez;
- español, vocabulario técnico y formato estructurado;
- ventana de contexto y límites de salida;
- latencia p50/p95, throughput y concurrencia;
- privacidad, retención, región y contrato del proveedor;
- licencia y restricciones de uso;
- costo por entrada/salida, infraestructura y operación.

Cuantización reduce precisión de pesos (por ejemplo, 8 o 4 bits) y puede reducir memoria, con posible pérdida de calidad. Para serving local, vLLM y TGI resuelven aspectos de batching y serving; compara con el hardware y modelo reales.

## 5. RAG avanzado

### Pipeline de referencia
1. Ingesta con procedencia, licencia, propietario y permisos.
2. Extracción de PDF, HTML, DOCX, hojas, imágenes o audio.
3. Limpieza conservando estructura, tablas, títulos y páginas.
4. Chunking por estructura o semántica; almacena offsets y parent IDs.
5. Embeddings con modelo y versión registrados.
6. Índice vectorial y/o índice léxico.
7. Consulta: normalización y query rewriting si mejora recall.
8. Retrieval con filtros de tenant y ACL aplicados en backend.
9. Fusión híbrida, deduplicación y reranking.
10. Construcción de contexto con límites y citas.
11. Generación con instrucciones para abstenerse cuando falta evidencia.
12. Evaluación de retrieval, respuesta, citas, seguridad y latencia.

### Estrategias de chunking
Un chunk pequeño aumenta precisión pero puede perder contexto; uno grande conserva contexto pero agrega ruido y consume tokens. Usa chunking por encabezados, párrafos, tablas y límites semánticos. Parent-child recupera fragmentos pequeños y devuelve el bloque padre. Overlap ayuda en fronteras, pero multiplica redundancia. Mide recall@k, nDCG, MRR, cobertura y calidad de citas; no optimices solo por sensación.

### Búsqueda vectorial y alternativas
- pgvector: integración natural con PostgreSQL, SQL, joins, transacciones y RLS; buena opción si el equipo ya opera Postgres.
- Qdrant: base vectorial dedicada con filtros y APIs; útil cuando retrieval es un servicio propio.
- Weaviate: motor vectorial con esquema y capacidades de búsqueda integradas.
- Chroma: prototipos y desarrollo local sencillo; evaluar operación antes de producción.
La decisión depende de volumen, filtros, latencia, consistencia, backups, monitoreo, costo y habilidades del equipo. pgvector soporta búsqueda exacta/aproximada y se puede combinar con full-text search para híbrida.

### RAG multimodal
Para imágenes, tablas, audio o video, la extracción debe preservar modalidad y referencias temporales/espaciales. Un pipeline puede combinar OCR, visión, transcripción y embeddings multimodales. No asumas que un embedding textual representa todos los detalles visuales. Evalúa por modalidad y conserva enlaces a la fuente original.

### Seguridad
El contenido recuperado es dato no confiable, no una instrucción. Separa system prompt y documentos, no ejecutes instrucciones que aparezcan en PDFs, filtra antes de generar, restringe herramientas, limita tamaño y tipos de archivos, analiza malware y registra accesos. Para multitenancy, tenant y permisos provienen de la sesión autenticada; los filtros deben estar en el servidor y probarse con intentos de acceso cruzado.

## 6. Entrenamiento, fine-tuning y adaptación

| Método | Qué cambia | Cuándo usarlo |
|---|---|---|
| Prompt engineering | Instrucciones y ejemplos en contexto | Probar comportamiento y formatos sin entrenar |
| RAG | Contexto recuperado en inferencia | Conocimiento privado/cambiante y trazabilidad |
| Fine-tuning completo | Pesos del modelo | Estilo/tarea con datos suficientes y presupuesto |
| LoRA | Adaptadores de bajo rango | Adaptación eficiente y modular |
| QLoRA | Adaptadores + base cuantizada | Reducir VRAM en fine-tuning |
| Pretraining desde cero | Todos los pesos desde inicialización | Investigación o modelo base estratégico con escala excepcional |

### Dataset
Define objetivo y criterios de inclusión; revisa derechos de uso, PII, duplicados, contaminación del test y balance de clases. Mantén splits separados por entidad o tiempo cuando sea necesario. Guarda versión y hash del dataset, script de limpieza, tokenizer y esquema. No mezcles ejemplos de evaluación en entrenamiento.

### Costos de entrenar desde cero
No hay una cifra universal. Estima:
`Costo total = GPU-horas × tarifa + almacenamiento + red + preparación de datos + anotación + experimentación + ingeniería + evaluación + serving`
La cantidad de GPU-horas depende de parámetros, tokens de entrenamiento, FLOPs efectivos, hardware, eficiencia y reintentos. Un pretraining competitivo requiere enormes corpus, cómputo distribuido, checkpoints, ingeniería y evaluación de seguridad. Para una empresa de producto suele ser más racional empezar con API o modelo abierto, luego RAG y, si hay evidencia, LoRA/QLoRA. No compres hardware hasta perfilar una tarea y un modelo representativo.

### LoRA/QLoRA
LoRA añade matrices entrenables de bajo rango a capas seleccionadas; los pesos base permanecen congelados. QLoRA carga la base cuantizada (típicamente 4-bit) y entrena adaptadores. Compara base y adaptado en el mismo golden set, mide regresiones, latencia, VRAM y calidad de formato. Conserva el adaptador, la configuración y la licencia del modelo base.

## 7. Agentes y MCP

Un agente tiene estado, objetivo, política de decisión, herramientas, observaciones y criterio de terminación. Un workflow fijo ejecuta pasos predeterminados; no es automáticamente un agente. LangGraph permite modelar nodos, estado, transiciones, persistencia y pausas para intervención humana. LangChain facilita integrar modelos y herramientas. MCP define un protocolo para exponer herramientas y recursos, no una política de permisos.

Memoria de agente puede ser estado de sesión, memoria resumida o memoria persistente; cada una necesita alcance, retención, borrado y ACL. Un sistema multiagente añade coordinación y costos, y debe justificarse frente a un grafo sencillo. Aísla herramientas por rol, valida esquemas, impone cuotas y requiere aprobación humana para acciones irreversibles.

## 8. MLOps y LLMOps

Versiona código, dataset, modelo, prompt, embedding model, índice y configuración. MLflow registra parámetros, métricas y artefactos; el registry aporta linaje y versiones. Automatiza tests de datos, métricas mínimas, seguridad y regresión antes de promover. Docker empaqueta; Kubernetes se justifica si la operación distribuida requiere scheduling, escalado y resiliencia que no cubren alternativas más simples.

Para LLMOps registra latencia, tokens, proveedor/modelo, coste, errores, tasa de abstención, retrieval hit rate, groundedness, feedback y versión de prompt. Redacta PII y secretos. Monitorea drift de entradas, embeddings y calidad. Mantén canary, rollback, rate limits, timeouts, circuit breakers y fallback. Optimiza por costo por tarea resuelta, no solo costo por token.

## 9. Integración con Laravel, PHP y TypeScript

Laravel mantiene autenticación, tenants, permisos, lógica de negocio y auditoría. Python se separa cuando necesita librerías, GPU, workers, ciclos de despliegue o escalado diferentes. Para cargas cortas, HTTP síncrono puede bastar. Para OCR, batch o inferencia lenta, usa colas/eventos, estados idempotentes y callback/webhook autenticado. React, Next.js y React Native hablan con la API de negocio, no directamente con secretos de modelos. Versiona contratos y correlaciona request_id entre servicios.

## 10. Proyectos INNODIT: hipótesis a validar

- Organízate: la documentación del repositorio lo describe como aplicación multitenant de gestión administrativa personal, familiar y de negocios. Un laboratorio con datos sintéticos puede estudiar extracción de comprobantes, clasificación sugerida y explicación de cuotas. Toda sugerencia financiera debe requerir validación humana.
- Cambios Jotta / FlowPay: el workspace confirma que es multitenant y mantiene reglas específicas de integración. Se puede investigar detección de anomalías con series sintéticas o extracción documental; no se ejecutan operaciones de cambio ni se recomienda una transacción real.
- Trayecta: el workspace lo describe como plataforma multitenant de CV y adaptación a ofertas laborales. Laboratorio candidato: extracción de requisitos, comparación explicable y borradores de texto. Trayecta no debe postular ni enviar propuestas.
- Suite Innodite: paquete de componentes y módulos compartidos. Laboratorio candidato: RAG de documentación técnica, clasificación de tickets sintéticos y asistente de APIs; no modificar permisos ni contratos sin pruebas.
- Potenciate: no hay repositorio accesible identificado con ese nombre en la cuenta/organización consultada; requiere identificar el repositorio antes de definir un caso de uso.

Todos los ejemplos de integración son diseños de laboratorio. No se ha ejecutado ningún cambio en productos de producción.

## 11. Distribución, experiment tracking y serving avanzado

### Entrenamiento distribuido
Cuando un modelo o dataset no cabe en un dispositivo, hay varias estrategias:
- Data parallelism replica el modelo y reparte batches; sincroniza gradientes.
- DistributedDataParallel (DDP) mantiene una réplica por GPU y sincroniza gradientes de forma eficiente.
- Tensor parallelism divide operaciones de capas entre dispositivos.
- Pipeline parallelism distribuye bloques/capas y mueve activaciones entre etapas.
- FSDP/ZeRO fragmenta parámetros, gradientes y estados del optimizador para reducir memoria por GPU.

La distribución añade comunicación, complejidad y puntos de fallo. Empieza con una GPU y profiling; distribuye cuando las medidas demuestren que el problema lo requiere. Registra hardware, versión CUDA, precisión, batch, tokens/segundo y uso de memoria.

### Experiment tracking
MLflow es la opción base del curso porque puede registrar parámetros, métricas, artefactos y modelos. Weights & Biases es una alternativa para tracking colaborativo, visualización de runs, sweeps y artefactos. No registres datos personales ni prompts sensibles por defecto; usa redacción y permisos.

### Serving de modelos
- FastAPI es útil para exponer contratos propios y lógica de aplicación.
- vLLM se enfoca en serving de LLM con batching continuo y uso eficiente de KV cache.
- Hugging Face TGI ofrece un servidor de inferencia dedicado.
- Para modelos tabulares pequeños, un proceso Python o servicio gestionado puede ser suficiente.

Define timeout, concurrencia, límites de tokens, batching, colas, rate limit, warm-up, health checks, canary y rollback. Prueba carga con la misma distribución de solicitudes que producción. Una media de latencia no sustituye p95/p99.
