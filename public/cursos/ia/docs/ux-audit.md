# Auditoría UX/UI y rediseño — INNODIT AI Academy

Fecha: 04-12-2026  
Alcance: public/cursos/ia/ en la rama curso-ia-innodit.  
Método: inspección de HTML/CSS/JS y captura de la experiencia original en Chromium a 1440 × 1000; revisión de estados de aprendizaje y páginas académicas.

## Hallazgos de la experiencia original

1. **Jerarquía visual:** el hero, las tarjetas de datos y la lección competían por atención. Las estadísticas eran principalmente etiquetas de catálogo, no indicadores de avance.
2. **Densidad de navegación:** los 16 módulos se presentaban en una lista larga con etiquetas pequeñas; el estado activo necesitaba más contraste y una señal de progreso más clara.
3. **Responsive:** el HTML no ofrecía un control explícito para abrir/cerrar la navegación en móvil ni un fondo de cierre.
4. **Accesibilidad:** faltaba un enlace para saltar al contenido; las pestañas no declaraban roles ARIA ni aria-selected; el cierre de navegación no tenía un patrón de teclado.
5. **Reproductor:** el manejo de errores de audio podía dejar un evento timeupdate intentando leer el estado de un audio ya descartado.
6. **Contenido:** se verificaron 4 niveles, 16 módulos y 32 lecciones. La evaluación final, el informe, el certificado y la verificación ya existían y debían conservarse.

## Dirección de diseño aplicada

- Identidad oscura premium: azul tinta, superficies azul pizarra, acentos cian y violeta, tipografía Manrope/DM Sans con fallback local.
- Dashboard con progreso calculado desde las lecciones completadas, módulos aprobados y lecciones finalizadas.
- Sidebar persistente en escritorio y drawer móvil con backdrop, aria-expanded, cierre con Escape y retorno del foco.
- Área de lección con jerarquía reforzada para metadatos, escena didáctica, subtítulos, controles de audio y pestañas.
- Estados visuales coherentes para navegación activa, contenido completado, evaluación y recursos.
- Estilos responsive para 390, 768, 1024 y 1440 px; foco visible y respeto a prefers-reduced-motion.
- Informe y certificado con estilos compartidos, manteniendo sus reglas de elegibilidad y emisión existentes.

## Conservación de funcionalidades

No se modificó course.json ni se eliminó contenido. Se mantienen las 32 lecciones, ejemplos, diagramas, comprobaciones por módulo, retos prácticos, persistencia local, evaluación final, informe, certificado y verificación.

Se corrigió el ciclo de vida del reproductor para ignorar eventos tardíos de una pista ya cerrada y gestionar de forma segura el fallo de carga.

## Limitación heredada de recursos multimedia

La carpeta audio/ contiene instrucciones, pero no contiene los 32 MP3 ni archivos VTT temporizados. El reproductor y sus controles se mantienen y presentan un estado de error honesto cuando falta el MP3; el texto de narración puede mostrarse como subtítulo de respaldo. Este rediseño no inventa ni simula archivos de audio.

## Verificación

- Pruebas Python de integridad del currículo.
- Pruebas de navegador para dashboard, 16 módulos, pestañas, evaluación de lección, progreso y persistencia, navegación móvil, responsive y páginas de evaluación/informe/certificado/verificación.
- Prueba del error de audio sin excepciones JavaScript tras corregir el evento tardío.
- Axe WCAG 2.1 AA: cero violaciones detectadas en aula, evaluación, informe, certificado y verificación en móvil; cero violaciones en aula de escritorio.
- Capturas visuales revisadas a escritorio y móvil; sin overflow horizontal en anchos probados.
