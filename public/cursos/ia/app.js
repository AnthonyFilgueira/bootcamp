const $ = (s) => document.querySelector(s);
let course,
    current = null,
    audio = null,
    captionTimer = null,
    completed = new Set(),
    quizPassed = new Set(),
    activeTab = "explain",
    positions = {},
    captionCues = [];
const questions = {
    "01": {
        q: "¿Qué representa el gradiente de una función?",
        a: [
            "La dirección de mayor incremento local",
            "El número de filas del dataset",
            "La etiqueta objetivo",
        ],
        correct: 0,
        why: "El descenso por gradiente actualiza los parámetros en dirección opuesta al gradiente.",
    },
    "02": {
        q: "¿Cuándo se ajustan imputadores y escaladores?",
        a: [
            "Antes de dividir los datos",
            "Solo con el conjunto de entrenamiento",
            "Con todo el dataset para aprovecharlo",
        ],
        correct: 1,
        why: "Ajustarlos con validación o prueba produce fuga de información.",
    },
    "03": {
        q: "¿Qué métrica conviene cuando los falsos negativos son especialmente costosos?",
        a: ["Recall", "Solo accuracy", "R²"],
        correct: 0,
        why: "Recall mide la proporción de positivos reales recuperados.",
    },
    "04": {
        q: "¿Qué calcula autograd durante backpropagation?",
        a: [
            "La exactitud del dataset",
            "Gradientes de la función de pérdida",
            "El número de parámetros congelados",
        ],
        correct: 1,
        why: "Autograd calcula derivadas que los optimizadores usan para actualizar parámetros.",
    },
    "05": {
        q: "¿Qué predice un modelo autoregresivo como un LLM?",
        a: [
            "El siguiente token condicionado al contexto",
            "La clase de cada imagen",
            "El embedding de cada documento únicamente",
        ],
        correct: 0,
        why: "La generación autoregresiva produce tokens sucesivos según una distribución condicionada.",
    },
    "06": {
        q: "¿RAG actualiza los pesos del modelo?",
        a: [
            "Sí, siempre",
            "No; recupera contexto en tiempo de consulta",
            "Solo cuando se usa reranking",
        ],
        correct: 1,
        why: "RAG recupera evidencia externa y la incluye en el contexto; no es entrenamiento.",
    },
    "07": {
        q: "¿Qué control debe preceder a la recuperación multitenant?",
        a: [
            "Un tenant_id escrito por el prompt",
            "Autorización derivada de identidad autenticada",
            "Un filtro aplicado solo en frontend",
        ],
        correct: 1,
        why: "La identidad y los permisos se verifican en el servidor antes de recuperar documentos.",
    },
    "08": {
        q: "¿Qué hace LoRA?",
        a: [
            "Entrena matrices adaptadoras de bajo rango y mantiene congelada la base",
            "Reemplaza RAG",
            "Entrena un modelo desde cero",
        ],
        correct: 0,
        why: "LoRA reduce parámetros entrenables al añadir adaptadores de bajo rango.",
    },
    "09": {
        q: "¿Qué distingue un agente de un flujo fijo?",
        a: [
            "El agente decide acciones en función del estado y observaciones",
            "Un flujo fijo siempre usa más tokens",
            "Un agente no necesita permisos",
        ],
        correct: 0,
        why: "Un agente elige entre acciones dentro de una política y límites explícitos.",
    },
    10: {
        q: "¿Qué aporta MLflow Tracking?",
        a: [
            "Solo un endpoint de inferencia",
            "Registro de parámetros, métricas y artefactos",
            "Entrenamiento automático desde cero",
        ],
        correct: 1,
        why: "Tracking permite comparar experimentos y conservar artefactos.",
    },
    11: {
        q: "¿Dónde debe residir la autorización de tenant?",
        a: ["En el prompt", "En la UI React", "En el backend autenticado"],
        correct: 2,
        why: "La autorización es un control de aplicación; el modelo no es una frontera de seguridad.",
    },
    12: {
        q: "¿Qué regla aplica a los casos de uso propuestos para los productos?",
        a: [
            "Asumir que ya existen",
            "Tratar como hipótesis y validar contra el código",
            "Usar datos de producción sin consentimiento",
        ],
        correct: 1,
        why: "Las oportunidades deben verificarse contra repositorios y políticas de datos.",
    },
    13: {
        q: "¿Qué debe incluir una evaluación de RAG?",
        a: [
            "Solo una opinión general",
            "Métricas de retrieval y calidad de respuesta",
            "Solo latencia del modelo",
        ],
        correct: 1,
        why: "Retrieval y generación son etapas diferentes y requieren métricas distintas.",
    },
    14: {
        q: "¿Qué valida un test de aislamiento?",
        a: [
            "Que tenant A no recupere datos de tenant B",
            "Que todos los tenants vean todo",
            "Que el prompt incluya el nombre del tenant",
        ],
        correct: 0,
        why: "El acceso cruzado debe bloquearse y probarse de forma negativa.",
    },
    15: {
        q: "¿Qué comparación es necesaria para valorar fine-tuning?",
        a: [
            "Modelo adaptado frente al modelo base en el mismo golden set",
            "Solo mirar la pérdida de entrenamiento",
            "Cambiar el test después de entrenar",
        ],
        correct: 0,
        why: "La comparación justa usa el mismo conjunto de evaluación independiente.",
    },
    16: {
        q: "¿Qué hace más sólido un portfolio profesional?",
        a: [
            "Capturas sin código",
            "Proyectos reproducibles con métricas y trade-offs",
            "Afirmar que se entrenó un modelo sin evidencias",
        ],
        correct: 1,
        why: "El portfolio debe demostrar decisiones, reproducibilidad y resultados verificables.",
    },
};
function save() {
    localStorage.setItem(
        "innodit-ai-progress-v1",
        JSON.stringify({
            completed: [...completed],
            quizPassed: [...quizPassed],
            current: current?.id || null,
        }),
    );
    $("#saveState").textContent = "Guardado local ✓";
    renderProgress();
}
function loadProgress() {
    try {
        const p = JSON.parse(
            localStorage.getItem("innodit-ai-progress-v1") || "{}",
        );
        completed = new Set(p.completed || []);
        quizPassed = new Set(p.quizPassed || []);
        positions = JSON.parse(
            localStorage.getItem("innodit-ai-positions-v1") || "{}",
        );
        if (!localStorage.getItem("innodit-ai-started-v1"))
            localStorage.setItem(
                "innodit-ai-started-v1",
                new Date().toISOString(),
            );
        return p.current || null;
    } catch {
        return null;
    }
}
function allLessons() {
    return course.modules.flatMap((m) =>
        m.lessons.map((l) => ({
            ...l,
            moduleId: m.id,
            moduleTitle: m.title,
            level: m.level,
        })),
    );
}
function renderProgress() {
    const all = allLessons(),
        pct = Math.round((completed.size / all.length) * 100);
    $("#overallBar").style.width = pct + "%";
    $("#overallPercent").textContent = pct + "%";
    $("#completedCount").textContent =
        completed.size + " / " + all.length + " lecciones";
    const finishedModules = course.modules.filter((m) =>
        m.lessons.every((lesson) => completed.has(lesson.id)),
    ).length;
    $("#dashboardProgress").textContent = pct + "%";
    $("#dashboardModules").textContent = finishedModules + " / " + course.modules.length;
    $("#dashboardLessons").textContent = completed.size + " / " + all.length;
    if (current) {
        const m = course.modules.find((x) => x.id === current.moduleId);
        const n = m.lessons.filter((l) => completed.has(l.id)).length;
        $("#moduleBar").style.width = (n / m.lessons.length) * 100 + "%";
        $("#modulePercent").textContent =
            Math.round((n / m.lessons.length) * 100) + "%";
        $("#moduleCount").textContent = n + " / " + m.lessons.length;
    }
}
function renderNav() {
    const nav = $("#moduleNav");
    nav.innerHTML = "";
    let last = "";
    course.modules.forEach((m) => {
        if (m.level !== last) {
            last = m.level;
            const h = document.createElement("div");
            h.className = "level-label";
            h.textContent = last;
            nav.append(h);
        }
        const b = document.createElement("button");
        b.className = "module-link";
        b.innerHTML =
            '<span class="num">' + m.id + "</span><span>" + m.title + "</span>";
        if (m.lessons.every((l) => completed.has(l.id)))
            b.classList.add("done");
        if (current?.moduleId === m.id) {
            b.classList.add("active");
            b.setAttribute("aria-current", "step");
        }
        b.onclick = () => {
            selectLesson(m.lessons[0].id);
            closeMobileNav();
        };
        nav.append(b);
    });
}
function closeMobileNav() {
    const wasOpen = document.body.classList.contains("nav-open");
    document.body.classList.remove("nav-open");
    const toggle = $("#mobileNavToggle");
    if (toggle) {
        toggle.setAttribute("aria-expanded", "false");
        toggle.setAttribute("aria-label", "Abrir navegación del curso");
        if (wasOpen && window.matchMedia("(max-width: 720px)").matches)
            toggle.focus();
    }
}
function diagramFor(id) {
    const maps = {
        "01": ["Datos X", "Modelo fθ", "Predicción", "Pérdida"],
        "02": ["CSV / API", "Validar", "Transformar", "Dataset"],
        "03": ["Features", "Algoritmo", "Predicción", "Métricas"],
        "04": ["Entrada", "Capas ocultas", "Activación", "Gradientes"],
        "05": ["Tokens", "Embeddings", "Atención", "Siguiente token"],
        "06": ["Chunking", "Embeddings", "Retrieval", "Reranking", "Respuesta"],
        "07": ["PostgreSQL", "Qdrant", "Weaviate", "Chroma"],
        "08": ["Dataset", "Base congelada", "Adaptador LoRA", "Evaluación"],
        "09": ["Observación", "Plan", "Herramienta", "Resultado"],
        10: ["Experimento", "Registro", "Serving", "Monitoreo"],
        11: ["Laravel", "API interna", "FastAPI", "Modelo"],
        12: ["Datos sintéticos", "Caso de uso", "Baseline", "Validación"],
        13: ["Golden set", "Ejecución", "Métricas", "Release gate"],
        14: ["Ingesta", "Índice", "ACL + retrieval", "Citas"],
        15: ["Modelo base", "SFT + LoRA", "Golden set", "Comparación"],
        16: ["AI Engineer", "ML Engineer", "LLM Engineer", "MLOps"],
    };
    const labels = maps[id] || ["Entrada", "Proceso", "Salida"];
    return (
        '<div class="diagram" aria-label="Diagrama conceptual">' +
        labels
            .map(
                (x, i) =>
                    '<div class="diagram-node" style="--delay:' +
                    i +
                    '">' +
                    escapeHtml(x) +
                    "</div>",
            )
            .join('<span class="diagram-arrow">→</span>') +
        '</div><small class="diagram-note">Diagrama conceptual · no representa una ejecución real</small>'
    );
}
function parseTimestamp(value) {
    const parts = value.split(":").map(Number);
    if (parts.length === 3) return parts[0] * 3600 + parts[1] * 60 + parts[2];
    if (parts.length === 2) return parts[0] * 60 + parts[1];
    return 0;
}
function parseVtt(text) {
    return text
        .split(/\n{2,}/)
        .slice(1)
        .map((block) => {
            const lines = block.trim().split(/\n/);
            const index = lines.findIndex((line) => line.includes("-->"));
            if (index < 0) return null;
            const times = lines[index]
                .split("-->")
                .map((value) => value.trim().split(/\s+/)[0]);
            return {
                start: parseTimestamp(times[0]),
                end: parseTimestamp(times[1]),
                text: lines.slice(index + 1).join(" "),
            };
        })
        .filter(Boolean);
}
async function loadCaptions(id) {
    captionCues = [];
    try {
        const response = await fetch("./audio/" + id + ".vtt");
        if (response.ok) captionCues = parseVtt(await response.text());
    } catch {}
}
function renderScene(l) {
    $("#scene").innerHTML =
        '<div class="scene-icon">✳</div><h3>' +
        escapeHtml(l.title) +
        "</h3><p>" +
        escapeHtml(l.visual) +
        "</p>" +
        diagramFor(l.moduleId);
    $("#caption").textContent = $("#captionsToggle").checked ? l.narration : "";
}
function escapeHtml(s) {
    return String(s).replace(
        /[&<>"']/g,
        (c) =>
            ({
                "&": "&amp;",
                "<": "&lt;",
                ">": "&gt;",
                '"': "&quot;",
                "'": "&#39;",
            })[c],
    );
}
function selectLesson(id) {
    stopPlayback();
    current = allLessons().find((l) => l.id === id);
    if (!current) return;
    loadCaptions(current.id);
    $("#lessonTitle").textContent = current.title;
    $("#lessonMeta").textContent = current.level + " · lección " + current.id;
    $("#tab-explain").innerHTML =
        "<p>" +
        escapeHtml(current.narration) +
        "</p><h3>Representación visual</h3><p>" +
        escapeHtml(current.visual) +
        '</p><p class="muted">La escena es una representación didáctica. Los resultados de ejecución deben consultarse en los laboratorios, no inferirse de la animación.</p>';
    $("#codeBlock").textContent = current.code;
    renderScene(current);
    renderPractice();
    renderNav();
    renderProgress();
    localStorage.setItem("innodit-ai-current", id);
    $("#seek").value = 0;
    $("#currentTime").textContent = "00:00";
    $("#duration").textContent = "--:--";
    $("#audioStatus").textContent = "Buscando audio MP3 de esta lección…";
    if (activeTab === "code") showTab("code");
    else showTab("explain");
}
function renderPractice() {
    const q = questions[current.moduleId];
    const passed = quizPassed.has(current.id);
    $("#practiceBlock").innerHTML =
        '<div class="question"><b>Comprobación de comprensión</b><p>' +
        escapeHtml(q.q) +
        "</p>" +
        q.a
            .map(
                (a, i) =>
                    '<label class="answer"><input type="radio" name="answer" value="' +
                    i +
                    '" ' +
                    (passed ? "disabled" : "") +
                    "> " +
                    escapeHtml(a) +
                    "</label>",
            )
            .join("") +
        '<button id="checkAnswer" class="ghost" ' +
        (passed ? "disabled" : "") +
        '>Comprobar respuesta</button><div id="feedback" class="feedback">' +
        (passed ? "Aprobado anteriormente. " + escapeHtml(q.why) : "") +
        '</div></div><div class="question"><b>Reto práctico</b><p>Ejecuta y modifica el ejemplo de esta lección en el laboratorio correspondiente. Registra el resultado y una decisión técnica que hayas tomado.</p><label class="answer"><input type="checkbox" id="challengeDone"> Confirmo que ejecuté y documenté el reto</label><button id="markComplete" class="complete" ' +
        (completed.has(current.id) ? "disabled" : "") +
        ">" +
        (completed.has(current.id)
            ? "Lección completada ✓"
            : "Completar lección") +
        '</button><div id="completeFeedback" class="feedback"></div></div>';
    $("#checkAnswer")?.addEventListener("click", () => {
        const selected = document.querySelector("input[name=answer]:checked");
        const fb = $("#feedback");
        if (!selected) {
            fb.textContent = "Selecciona una respuesta.";
            return;
        }
        if (Number(selected.value) === q.correct) {
            quizPassed.add(current.id);
            fb.textContent = "Correcto. " + q.why;
            save();
            renderPractice();
        } else
            fb.textContent =
                "No es correcto. Revisa la explicación y vuelve a intentarlo.";
    });
    $("#markComplete")?.addEventListener("click", () => {
        const ok = quizPassed.has(current.id) || $("#challengeDone").checked;
        if (!ok) {
            $("#completeFeedback").textContent =
                "Aprueba la comprobación o confirma que completaste el reto práctico.";
            return;
        }
        completed.add(current.id);
        save();
        renderNav();
        renderPractice();
        $("#completeFeedback").textContent = "Progreso registrado.";
    });
}
function showTab(name) {
    activeTab = name;
    document.querySelectorAll(".tab").forEach((b) => {
        const selected = b.dataset.tab === name;
        b.classList.toggle("active", selected);
        b.setAttribute("aria-selected", String(selected));
    });
    document
        .querySelectorAll(".tab-panel")
        .forEach((p) => p.classList.toggle("hidden", p.id !== "tab-" + name));
}
function stopPlayback() {
    if (audio) {
        if (current) positions[current.id] = audio.currentTime;
        localStorage.setItem(
            "innodit-ai-positions-v1",
            JSON.stringify(positions),
        );
        audio.pause();
        audio = null;
    }
    if (captionTimer) {
        clearInterval(captionTimer);
        captionTimer = null;
    }
    $("#playBtn").textContent = "▶";
}
function startPlayback() {
    if (!current) return;
    stopPlayback();
    const path = "./audio/" + current.id + ".mp3";
    const track = new Audio(path);
    audio = track;
    track.volume = Number($("#volume").value);
    track.playbackRate = Number($("#speed").value);
    track.addEventListener("loadedmetadata", () => {
        if (audio !== track || !current) return;
        $("#duration").textContent = fmt(track.duration);
        $("#audioStatus").textContent = "Narración MP3 cargada";
        const saved = Number(positions[current.id] || 0);
        track.currentTime = saved < track.duration ? saved : 0;
    });
    track.addEventListener("timeupdate", () => {
        if (audio !== track || !current) return;
        const t = track.currentTime, d = track.duration || 1;
        positions[current.id] = t;
        localStorage.setItem("innodit-ai-positions-v1", JSON.stringify(positions));
        $("#seek").value = (t / d) * 100;
        $("#currentTime").textContent = fmt(t);
        if ($("#captionsToggle").checked) {
            const cue = captionCues.find((item) => t >= item.start && t < item.end);
            if (cue) $("#caption").textContent = cue.text;
            else if (!captionCues.length) {
                const sentences = current.narration.split(/(?<=[.!?])\s+/).filter(Boolean);
                const idx = Math.min(sentences.length - 1, Math.floor((t / d) * sentences.length));
                $("#caption").textContent = sentences[idx] || "";
            }
        }
    });
    track.addEventListener("ended", () => {
        if (audio !== track) return;
        stopPlayback();
        const all = allLessons(), i = all.findIndex((l) => l.id === current.id);
        if (i < all.length - 1) selectLesson(all[i + 1].id);
        else $("#audioStatus").textContent = "Fin de la ruta de clases. Completa la evaluación final.";
    });
    track.addEventListener("error", () => {
        if (audio !== track) return;
        $("#audioStatus").textContent = "Audio aún no generado: consulta audio/README.md";
        stopPlayback();
    });
    track.play()
        .then(() => { if (audio === track) $("#playBtn").textContent = "Ⅱ"; })
        .catch(() => {
            if (audio !== track) return;
            $("#audioStatus").textContent = "No se pudo iniciar el audio. Genera el MP3 local con Piper.";
            stopPlayback();
        });
}
function fmt(s) {
    if (!Number.isFinite(s)) return "--:--";
    return (
        String(Math.floor(s / 60)).padStart(2, "0") +
        ":" +
        String(Math.floor(s % 60)).padStart(2, "0")
    );
}
async function init() {
    const res = await fetch("./course.json");
    course = await res.json();
    loadProgress();
    renderNav();
    renderProgress();
    const all = allLessons();
    const id = localStorage.getItem("innodit-ai-current");
    selectLesson(id && all.some((l) => l.id === id) ? id : all[0].id);
    document
        .querySelectorAll(".tab")
        .forEach((b) => (b.onclick = () => showTab(b.dataset.tab)));
    $("#mobileNavToggle").onclick = () => {
        const open = document.body.classList.toggle("nav-open");
        $("#mobileNavToggle").setAttribute("aria-expanded", String(open));
        $("#mobileNavToggle").setAttribute(
            "aria-label",
            open ? "Cerrar navegación del curso" : "Abrir navegación del curso",
        );
        if (open) $("#moduleNav .module-link")?.focus();
    };
    $("#sidebarBackdrop").onclick = closeMobileNav;
    document.addEventListener("keydown", (event) => {
        if (event.key === "Escape") closeMobileNav();
    });
    $("#playBtn").onclick = () =>
        audio && !audio.paused
            ? (audio.pause(), ($("#playBtn").textContent = "▶"))
            : startPlayback();
    $("#prevBtn").onclick = () => {
        const a = allLessons(),
            i = a.findIndex((l) => l.id === current.id);
        selectLesson(a[Math.max(0, i - 1)].id);
    };
    $("#nextBtn").onclick = () => {
        const a = allLessons(),
            i = a.findIndex((l) => l.id === current.id);
        selectLesson(a[Math.min(a.length - 1, i + 1)].id);
    };
    $("#repeatBtn").onclick = () => {
        positions[current.id] = 0;
        localStorage.setItem(
            "innodit-ai-positions-v1",
            JSON.stringify(positions),
        );
        startPlayback();
    };
    $("#seek").oninput = () => {
        if (audio && audio.duration)
            audio.currentTime =
                (Number($("#seek").value) / 100) * audio.duration;
    };
    $("#speed").onchange = () => {
        if (audio) audio.playbackRate = Number($("#speed").value);
    };
    $("#volume").oninput = () => {
        if (audio) audio.volume = Number($("#volume").value);
    };
    $("#captionsToggle").onchange = () => {
        if (!$("#captionsToggle").checked) $("#caption").textContent = "";
        else {
            const t = audio ? audio.currentTime : 0;
            const cue = captionCues.find(
                (item) => t >= item.start && t < item.end,
            );
            $("#caption").textContent = cue ? cue.text : current.narration;
        }
    };
    $("#continueBtn").onclick = () => {
        const next = all.find((l) => !completed.has(l.id)) || all[0];
        selectLesson(next.id);
        document
            .querySelector(".workspace")
            .scrollIntoView({ behavior: "smooth" });
    };
    $("#copyCode").onclick = () =>
        navigator.clipboard?.writeText($("#codeBlock").textContent);
    $("#resetProgress").onclick = () => {
        if (confirm("¿Borrar el progreso guardado en este navegador?")) {
            completed.clear();
            quizPassed.clear();
            save();
            renderNav();
            renderPractice();
        }
    };
}
init().catch((e) => {
    console.error(e);
    $("#lessonTitle").textContent = "No se pudo cargar course.json";
    $("#audioStatus").textContent =
        "Revisa la ubicación de los archivos del curso.";
});
