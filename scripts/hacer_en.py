"""Genera en.html (inglés) a partir de index.html (español).

Uso, desde la raíz del repositorio:  python3 scripts/hacer_en.py

Cada par es (texto en español, texto en inglés, veces que debe aparecer).
Si un texto en español cambia en index.html y ya no se encuentra, el script
falla y dice cuál: así la versión en inglés nunca queda a medias.
En los textos que van dentro del JavaScript se usa el apóstrofo tipográfico (’)
para no romper las comillas simples.
"""
import io
import sys

U = "https://jazbedoya.github.io/"

PARES = [
    # --- Cabecera ---
    ('<html lang="es">', '<html lang="en">', 1),
    ("<title>Jazmín Bedoya · Portafolio</title>", "<title>Jazmín Bedoya · Portfolio</title>", 1),
    ('<meta name="description" content="Jazmín Bedoya, ingeniera backend y de IA en Málaga. Analizo las tareas que repites en tu negocio y las automatizo con IA: asistentes, pagos y webs que trabajan solos.">',
     '<meta name="description" content="Jazmín Bedoya, backend and AI engineer in Málaga, Spain. I find the tasks you repeat in your business and automate them with AI: assistants, payments and websites that run on their own.">', 1),
    (f'<link rel="canonical" href="{U}">', f'<link rel="canonical" href="{U}en.html">', 1),
    ('<meta property="og:locale" content="es_ES">', '<meta property="og:locale" content="en_US">', 1),
    (f'<meta property="og:url" content="{U}">', f'<meta property="og:url" content="{U}en.html">', 1),
    ('<meta property="og:title" content="Jazmín Bedoya · Ingeniera backend y de IA">', '<meta property="og:title" content="Jazmín Bedoya · Backend and AI engineer">', 1),
    ('<meta property="og:description" content="Analizo las tareas que repites en tu negocio y las automatizo con IA. Mira los proyectos en marcha.">',
     '<meta property="og:description" content="I find the tasks you repeat in your business and automate them with AI. See the live projects.">', 1),
    (f'<meta property="og:image" content="{U}img/og.jpg">', f'<meta property="og:image" content="{U}img/og-en.jpg">', 1),
    ('"jobTitle":"Ingeniera backend y de IA","url":"' + U + '"', '"jobTitle":"Backend and AI engineer","url":"' + U + 'en.html"', 1),

    # --- Navegación ---
    ('<nav class="nav" aria-label="Secciones">', '<nav class="nav" aria-label="Sections">', 1),
    ('<a class="logo" href="#inicio" aria-label="Inicio">JB</a>', '<a class="logo" href="#inicio" aria-label="Home">JB</a>', 1),
    ('<a class="l op" href="#inicio">Inicio</a>', '<a class="l op" href="#inicio">Home</a>', 1),
    ('<a class="l" href="#trabajos">Trabajos</a>', '<a class="l" href="#trabajos">Work</a>', 1),
    ('<a class="l op" href="#sobre-mi">Sobre mí</a>', '<a class="l op" href="#sobre-mi">About</a>', 1),
    ('<a class="l" href="#contacto">Contacto</a>', '<a class="l" href="#contacto">Contact</a>', 1),
    ('<a class="l idioma" href="en.html" hreflang="en" lang="en" aria-label="English version">EN</a>',
     '<a class="l idioma" href="./" hreflang="es" lang="es" aria-label="Versión en español">ES</a>', 1),

    # --- Portada ---
    ('alt="Retrato de Jazmín Bedoya sonriendo"', 'alt="Portrait of Jazmín Bedoya smiling"', 1),
    ('<p class="hola">Hola, soy</p>', '<p class="hola">Hi, I’m</p>', 1),
    ("<span>nombre · ingeniera</span>", "<span>name · engineer</span>", 1),
    ('<p class="rol">Ingeniera backend <span>&amp; de IA</span></p>', '<p class="rol">Backend <span>&amp; AI engineer</span></p>', 1),
    ('<p class="intro">Analizo cómo trabaja tu negocio, encuentro las tareas que repites cada día (contestar los mismos mensajes, copiar datos a mano, revisar pagos y facturas) y las automatizo con IA. Tú ganas tiempo para lo que de verdad hace crecer tu negocio, y yo lo construyo con el cuidado de quien pasó tres años haciendo software para banca. Desde Málaga, en remoto, en español e inglés.</p>',
     '<p class="intro">I look at how your business runs, find the tasks you repeat every day (answering the same messages, copying data by hand, checking payments and invoices) and automate them with AI. You get time back for what actually grows your business, and I build it with the care of someone who spent three years writing software for banks. Based in Málaga, working remotely, in English and Spanish.</p>', 1),
    ('<a class="btn pri" href="#trabajos">Ver trabajos</a>', '<a class="btn pri" href="#trabajos">See my work</a>', 1),
    ('<span class="lg">Escríbeme por</span>WhatsApp', '<span class="lg">Message me on</span>WhatsApp', 1),

    # --- Trabajos ---
    ('<p class="lab">Trabajos seleccionados · 2026</p>', '<p class="lab">Selected work · 2026</p>', 1),
    ('<h2 class="big">Trabajo que<em>funciona.</em></h2>', '<h2 class="big">Built to<em>work.</em></h2>', 1),
    ("<p>Cada tarjeta dice qué problema resuelve, qué hice, con qué stack y dónde verlo. Los enlaces abren la versión pública.</p>",
     "<p>Each card shows the problem, what I did, the stack and where to see it. The links open the public version.</p>", 1),
    ('aria-label="Trabajo anterior"', 'aria-label="Previous project"', 1),
    ('aria-label="Trabajo siguiente"', 'aria-label="Next project"', 1),
    ('aria-label="Trabajos, desliza para ver más"', 'aria-label="Projects, swipe to see more"', 1),
    (">Más en GitHub</p>", ">More on GitHub</p>", 1),
    ("· RAG para preguntar por contratos de alquiler. Python, LangChain, Gemini y Chroma.</p>",
     "· RAG to ask questions about rental contracts. Python, LangChain, Gemini and Chroma.</p>", 1),
    ("· Gestor de tareas: API con JWT y 21 pruebas, Docker y 9 manifiestos de Kubernetes en GKE.</p>",
     "· Task manager: JWT API with 21 tests, Docker and 9 Kubernetes manifests on GKE.</p>", 1),

    # --- Cifras y trayectoria ---
    ('<p class="lab">En números</p>', '<p class="lab">By the numbers</p>', 1),
    ('<h2 class="big">Hecho rápido.<em>En uso de verdad.</em></h2>', '<h2 class="big">Built fast.<em>Used for real.</em></h2>', 1),
    ("<span>pruebas automáticas protegen la plataforma de cursos: 355 unitarias y 245 en navegador.</span>",
     "<span>automated tests protect the course platform: 355 unit tests and 245 in the browser.</span>", 1),
    ("<b>0,002 $</b><span>o menos cuesta cada conversación de AsistIA.</span>", "<b>$0.002</b><span>or less is what each AsistIA conversation costs.</span>", 1),
    ("<b>3 años</b><span>de backend para banca y crédito antes de trabajar por mi cuenta.</span>",
     "<b>3 years</b><span>of backend work for banking and credit before going freelance.</span>", 1),
    ("<span>proyectos con enlace público para que los pruebes tú.</span>", "<span>projects with a public link, so you can try them yourself.</span>", 1),
    ('<aside class="tray" aria-label="Trayectoria">', '<aside class="tray" aria-label="Experience">', 1),
    ('<p class="lab">Trayectoria</p>', '<p class="lab">Experience</p>', 1),
    ("<h3>De la banca a los negocios pequeños</h3>", "<h3>From banking to small businesses</h3>", 1),
    ("<strong>Freelance · 2026 – hoy</strong><small>Asistentes con IA, pagos con Stripe y webs para negocios de España y Latinoamérica.</small>",
     "<strong>Freelance · 2026 – present</strong><small>AI assistants, Stripe payments and websites for businesses in Spain and Latin America.</small>", 1),
    ("<small>Proyecto Crédit Agricole: microservicios FastAPI de notificaciones bancarias en Google Kubernetes Engine.</small>",
     "<small>Crédit Agricole project: FastAPI microservices for banking notifications on Google Kubernetes Engine.</small>", 1),
    ("<strong>Equifax · Desarrolladora</strong><small>Microservicio de puntuación de riesgo de crédito con Flask en Google Cloud.</small>",
     "<strong>Equifax · Developer</strong><small>Credit risk scoring microservice with Flask on Google Cloud.</small>", 1),

    # --- Sobre mí ---
    ('<p class="lab">Sobre mí</p>', '<p class="lab">About me</p>', 1),
    ('<h2 class="big">No solo código.<em>Código que se usa.</em></h2>', '<h2 class="big">Not just code.<em>Code people use.</em></h2>', 1),
    ("<p>Soy Jazmín Bedoya, ingeniera backend y de IA en Málaga. Antes de trabajar por mi cuenta construí servicios para banca y crédito, donde <mark>un error no se arregla con un «perdona»</mark>. Hoy aplico ese cuidado a negocios pequeños: asistentes que contestan por ti, cobros que no fallan en silencio y webs que traen clientes.</p>",
     "<p>I’m Jazmín Bedoya, a backend and AI engineer in Málaga, Spain. Before going freelance I built services for banking and credit, where <mark>a mistake isn’t fixed with a “sorry”</mark>. Today I bring that same care to small businesses: assistants that answer for you, payments that never fail silently and websites that bring in customers.</p>", 1),
    ("<p>Trabajo con agentes de IA para construir rápido, y con pruebas automáticas y copias de seguridad que restauro para comprobarlas, para que lo rápido no se rompa. Hablo español e inglés y trabajo en remoto con España y Latinoamérica. También hago los vídeos y las presentaciones que explican lo que construyo.</p>",
     "<p>I work with AI agents to build fast, and with automated tests and backups that I restore to check them, so that fast doesn’t mean fragile. I speak English and Spanish and work remotely with clients in Spain and Latin America. I also make the videos and presentations that explain what I build.</p>", 1),

    # --- Herramientas ---
    ('<p class="lab">Herramientas</p>', '<p class="lab">Tools</p>', 1),
    (">Con qué construyo</h2>", ">What I build with</h2>", 1),
    ("<dt>IA</dt><dd>Claude, Gemini y OpenAI · RAG con pgvector y búsqueda híbrida · LangChain · llamadas a herramientas · MCP · Claude Code</dd>",
     "<dt>AI</dt><dd>Claude, Gemini and OpenAI · RAG with pgvector and hybrid search · LangChain · tool calling · MCP · Claude Code</dd>", 1),
    ("<dd>Python con FastAPI y Flask · Node.js", "<dd>Python with FastAPI and Flask · Node.js", 1),
    ("WordPress · HTML, CSS y JavaScript</dd>", "WordPress · HTML, CSS and JavaScript</dd>", 1),
    ("<dt>Pagos</dt><dd>Stripe Checkout y webhooks firmados · facturas con IVA por país · Resend</dd>",
     "<dt>Payments</dt><dd>Stripe Checkout and signed webhooks · VAT invoices per country · Resend</dd>", 1),
    ("<dt>Nube</dt><dd>Google Cloud y Kubernetes", "<dt>Cloud</dt><dd>Google Cloud and Kubernetes", 1),
    ("<dt>Calidad</dt><dd>Playwright · Vitest · pruebas en cada cambio · copias de seguridad restauradas y comparadas</dd>",
     "<dt>Quality</dt><dd>Playwright · Vitest · tests on every change · backups restored and compared</dd>", 1),
    ("<dt>Mapas y lectura</dt><dd>Tesseract (OCR) · OpenStreetMap y OSRM", "<dt>Maps and OCR</dt><dd>Tesseract (OCR) · OpenStreetMap and OSRM", 1),
    ("<dt>Contenido</dt><dd>Vídeo con canvas, Playwright y ffmpeg · voces con IA · Google Analytics · Metricool</dd>",
     "<dt>Content</dt><dd>Video with canvas, Playwright and ffmpeg · AI voices · Google Analytics · Metricool</dd>", 1),

    # --- Cómo trabajo ---
    ('<p class="lab">Cómo trabajo</p>', '<p class="lab">How I work</p>', 1),
    (">De tu problema a algo que se usa</h2>", ">From your problem to something people use</h2>", 1),
    ("<strong>Entiendo qué te quita tiempo</strong><span>Y acordamos qué cifra tiene que mejorar: mensajes, horas, ventas o errores.</span>",
     "<strong>I find out what eats your time</strong><span>And we agree on the number that has to improve: messages, hours, sales or errors.</span>", 1),
    ("<strong>Construyo con agentes de IA</strong><span>Rápido, pero con pruebas que fallan antes de arreglar y que se ejecutan en cada cambio.</span>",
     "<strong>I build with AI agents</strong><span>Fast, but with tests that fail before the fix and run on every change.</span>", 1),
    ("<strong>Lo pongo en marcha y lo mido</strong><span>Copia de seguridad antes de cada despliegue y comprobación en producción.</span>",
     "<strong>I launch it and measure it</strong><span>A backup before every deploy, and a check in production.</span>", 1),
    ("<strong>Te dejo el control</strong><span>Nada sale a tus clientes sin tu clic, y te explico cómo leer tus datos.</span>",
     "<strong>You stay in control</strong><span>Nothing reaches your customers without your click, and I show you how to read your data.</span>", 1),

    # --- Lo que ganas ---
    ('<p class="lab">Para tu negocio</p>', '<p class="lab">For your business</p>', 1),
    ('<h2 class="big">Lo que ganas<em>conmigo.</em></h2>', '<h2 class="big">What you get<em>with me.</em></h2>', 1),
    ('<p class="desliza">Desliza para ver los 8 →</p>', '<p class="desliza">Swipe to see all 8 →</p>', 1),
    ("['Clientes atendidos a cualquier hora','Tu asistente contesta en la web y en WhatsApp con tus documentos, también a las 23:40.','Visto en AsistIA']",
     "['Customers answered at any hour','Your assistant replies on your website and on WhatsApp using your documents, even at 11:40 pm.','Seen in AsistIA']", 1),
    ("['Nada sale sin tu clic','Contratos, correos y mensajes esperan a que tú pulses «Enviar».','Visto en Foresca']",
     "['Nothing goes out without your click','Contracts, emails and messages wait until you press “Send”.','Seen in Foresca']", 1),
    ("['Ninguna solicitud perdida','Cada formulario llega a tu correo con lo que el cliente calculó o pidió.','Visto en Enerjet']",
     "['No request gets lost','Every form reaches your inbox with what the customer calculated or asked for.','Seen in Enerjet']", 1),
    ("['Cobros que no fallan en silencio','Pago, acceso, factura con IVA y reembolso automáticos, probados con dinero real.','Visto en la plataforma de cursos']",
     "['Payments that never fail silently','Payment, access, VAT invoice and refund are automatic and tested with real money.','Seen in the course platform']", 1),
    ("['Costes que puedes pagar','Planes gratuitos donde se puede y céntimos por conversación donde no.','Visto en cursos y AsistIA']",
     "['Costs you can afford','Free plans where possible, and cents per conversation where not.','Seen in the course platform and AsistIA']", 1),
    ("['Probado antes de entregar','Pruebas en cada cambio y copias de seguridad que se restauran para comprobarlas.','Visto en AsistIA y cursos']",
     "['Tested before delivery','Tests on every change, and backups that are restored to check them.','Seen in AsistIA and the course platform']", 1),
    ("['Tu producto, explicado','Vídeos, presentaciones y calculadoras que tu cliente entiende en segundos.','Visto en Enerjet']",
     "['Your product, explained','Videos, presentations and calculators your customers understand in seconds.','Seen in Enerjet']", 1),
    ("['Tus datos, tuyos','Servidores en la UE y los datos de cada empresa separados de los demás.','Visto en AsistIA']",
     "['Your data stays yours','Servers in the EU, and each company’s data kept apart from the rest.','Seen in AsistIA']", 1),

    # --- Contacto y pie ---
    ('<p class="lab">Contacto</p>', '<p class="lab">Contact</p>', 1),
    ('<h2 class="big">Trabajemos<em>juntos.</em></h2>', '<h2 class="big">Let’s work<em>together.</em></h2>', 1),
    ('<p class="t">Cuéntame qué te quita tiempo en tu negocio y te digo cómo lo resolvería, en cuánto tiempo y cuánto costaría.</p>',
     '<p class="t">Tell me what eats your time in your business and I’ll tell you how I’d solve it, how long it would take and what it would cost.</p>', 1),
    ('<a class="btn pri" href="https://wa.me/34625771048">Escríbeme por WhatsApp</a>', '<a class="btn pri" href="https://wa.me/34625771048">Message me on WhatsApp</a>', 1),
    ('id="copiar1">Copiar mi correo</button>', 'id="copiar1">Copy my email</button>', 1),
    ("<dt>Correo</dt>", "<dt>Email</dt>", 1),
    ('id="copiar2">Copiar</button>', 'id="copiar2">Copy</button>', 1),
    (">Perfil en Upwork</a>", ">Upwork profile</a>", 1),
    ("<span>© 2026 Jazmín Bedoya · Málaga, España</span><span>Diseñado y construido con agentes de IA</span>",
     "<span>© 2026 Jazmín Bedoya · Málaga, Spain</span><span>Designed and built with AI agents</span>", 1),
    ('<span id="nag">8</span> agentes<span class="ext"> de IA</span> en marcha</span>', '<span id="nag">8</span><span class="ext"> AI</span> agents at work</span>', 1),
    ('<span class="lugar">Málaga · remoto</span><a href="#contacto">Hablemos</a>', '<span class="lugar">Málaga · remote</span><a href="#contacto">Let’s talk</a>', 1),

    # --- Tarjetas de trabajos (datos del script) ---
    ("q:'Asistente con IA para negocios pequeños', st:'En producción',", "q:'AI assistant for small businesses', st:'Live',", 1),
    ("alt:'Web de AsistIA con el chat de ejemplo de una inmobiliaria'", "alt:'AsistIA website with a sample chat for a real estate agency'", 1),
    ("p:'Los negocios pequeños pierden clientes por contestar tarde y repiten las mismas respuestas por WhatsApp todo el día.'",
     "p:'Small businesses lose customers by replying late, and they type the same answers on WhatsApp all day.'", 1),
    ("h:['Contesta en la web y en WhatsApp con los documentos de cada negocio y cita el documento y la página.','Si la respuesta no está en sus documentos, lo dice y avisa a una persona.','Datos de cada empresa aislados, servidores en la UE y copias diarias que se restauran para comprobarlas.','Menos de 0,002 $ por conversación.']",
     "h:['Answers on the website and on WhatsApp using each business’s documents, and cites the document and the page.','If the answer isn’t in the documents, it says so and alerts a person.','Each company’s data is isolated, servers are in the EU, and daily backups are restored to check them.','Less than $0.002 per conversation.']", 1),

    ("{t:'Plataforma de cursos', q:'Vender cursos online con pagos y facturas automáticas', st:'En producción · desde dic. 2026',",
     "{t:'Course platform', q:'Selling online courses with automatic payments and invoices', st:'Live · since Dec. 2026',", 1),
    ("alt:'Página de venta del curso Tu negocio en Google y en ChatGPT en 7 pasos'", "alt:'Sales page of the course Your business on Google and ChatGPT in 7 steps'", 1),
    ("p:'Vender un curso sin pasos manuales: dar acceso al pagar, facturar con IVA y quitar el acceso si hay reembolso.'",
     "p:'Selling a course with no manual steps: grant access on payment, invoice with VAT and remove access after a refund.'", 1),
    ("h:['Página de venta y pago con tarjeta, Apple Pay y Google Pay en Stripe.','Solo el webhook firmado de Stripe da acceso; factura con IVA por país y abono si hay reembolso.','Zona de alumnos con 7 vídeos subtitulados en español e inglés.','600 pruebas automáticas; probada con un pago y un reembolso reales.']",
     "h:['Sales page and checkout with card, Apple Pay and Google Pay on Stripe.','Only Stripe’s signed webhook grants access; VAT invoice per country and a credit note after a refund.','Student area with 7 videos subtitled in Spanish and English.','600 automated tests; verified with a real payment and a real refund.']", 1),

    ("q:'Web, simulador de ahorro, vídeos y presentación para un cliente', st:'Cliente · publicada',",
     "q:'Website, savings simulator, videos and a presentation for a client', st:'Client · live',", 1),
    ("alt:'Portada de enerjet.es: ahorra combustible diésel sin modificar sus motores'", "alt:'Home page of enerjet.es: save diesel fuel without modifying your engines'", 1),
    ("p:'Explicar un ahorro técnico de diésel a jefes de flota que quieren números, y que ninguna solicitud de prueba se pierda.'",
     "p:'Explaining a technical diesel saving to fleet managers who want numbers, and making sure no trial request gets lost.'", 1),
    ("h:['Simulador con 6 tipos de equipo: beneficio del primer año y a 5 años, litros y CO2 evitados.','Los certificados CAE explicados en tres pasos y calculados con los datos del cliente.','3 formularios que llegan al correo del dueño con lo que calculó cada cliente, en español e inglés.','Reels para España, Paraguay, Argentina y en inglés, y una presentación interactiva con QR para reuniones.']",
     "h:['Simulator with 6 types of equipment: first-year and 5-year profit, liters saved and CO2 avoided.','Spain’s CAE energy-saving certificates explained in three steps and calculated with the customer’s data.','3 forms that reach the owner’s inbox with what each customer calculated, in Spanish and English.','Reels for Spain, Paraguay, Argentina and in English, plus an interactive presentation with a QR code for meetings.']", 1),

    ("q:'App de rutas para repartidores', st:'Publicada',", "q:'Route app for delivery drivers', st:'Live',", 1),
    ("alt:'Tres pantallas de RutaReparto: escanear albaranes, siguiente entrega e informe del día'", "alt:'Three RutaReparto screens: scanning delivery notes, next delivery and the daily report'", 1),
    ("p:'El repartidor ordena los albaranes a mano y, al acabar el día, nadie sabe bien qué se entregó y qué no.'",
     "p:'Drivers sort their delivery notes by hand and, at the end of the day, nobody really knows what was delivered and what wasn’t.'", 1),
    ("h:['Fotografía los albaranes y la app lee las direcciones y ordena la ruta con horas estimadas por turno.','Pantalla de conductor: siguiente entrega, navegar con Google Maps y marcar entregada o no entregada con motivo.','Informe del día en PDF para enviar por WhatsApp, sin nombres ni teléfonos de clientes.','El servidor no guarda fotos, direcciones ni teléfonos.']",
     "h:['The driver photographs the delivery notes; the app reads the addresses and orders the route with estimated times per shift.','Driver screen: next delivery, navigation with Google Maps, and marking each one delivered or not delivered with a reason.','Daily report as a PDF to send on WhatsApp, with no customer names or phone numbers.','The server stores no photos, addresses or phone numbers.']", 1),

    ("q:'App solidaria y gratuita para emergencias por inundaciones', st:'Publicada · gratis',", "q:'Free community app for flood emergencies', st:'Live · free',", 1),
    ("alt:'Tres pantallas de Paraguay Nos Ayudamos: inicio con teléfonos de emergencia, foro y ofrecer ayuda'", "alt:'Three Paraguay Nos Ayudamos screens: home with emergency numbers, forum and offering help'", 1),
    ("p:'En una emergencia la información está dispersa: teléfonos, refugios, noticias y quién necesita qué.'",
     "p:'In an emergency, information is scattered: phone numbers, shelters, news and who needs what.'", 1),
    ("h:['Teléfonos de emergencia, noticias con fuente y hora, y mapa de refugios, salud y centros de acopio.','Formularios para pedir y ofrecer ayuda, y un foro de avisos que se borran a las 48 horas.','Guías que funcionan sin conexión y sin pedir contraseñas ni datos bancarios.']",
     "h:['Emergency numbers, news with source and time, and a map of shelters, health centers and donation points.','Forms to ask for and offer help, and a notice board where posts are deleted after 48 hours.','Guides that work offline, and no passwords or bank details are ever asked for.']", 1),
    ("s:['HTML, CSS y JavaScript','Supabase','Service worker (sin conexión)','GitHub Pages']", "s:['HTML, CSS and JavaScript','Supabase','Service worker (offline)','GitHub Pages']", 1),

    ("q:'Contratos de alquiler y un chat con sus propios datos', st:'Cliente · en uso desde nov. 2026',", "q:'Rental contracts and a chat over their own data', st:'Client · in use since Nov. 2026',", 1),
    ("p:'Renovar contratos de alquiler a mano con su plantilla y buscar tarifas entre muchos documentos.'",
     "p:'Renewing rental contracts by hand from their template, and searching for rates across many documents.'", 1),
    ("h:['AsistIA prepara el contrato renovado con su plantilla y el correo para firmarlo.','Nada se envía hasta que alguien del equipo pulsa «Enviar».','El equipo pregunta por tarifas y habitaciones y la respuesta sale de sus documentos.']",
     "h:['AsistIA prepares the renewed contract from their template, and the email to sign it.','Nothing is sent until someone on the team presses “Send”.','The team asks about rates and rooms, and the answer comes from their documents.']", 1),
    ("priv:'Panel privado del cliente'", "priv:'Client’s private dashboard'", 1),

    ("q:'Web para vender lotes de terreno', st:'Propuesta · datos de ejemplo',", "q:'Website for selling plots of land', st:'Proposal · sample data',", 1),
    ("alt:'Lotes de colores dibujados sobre la foto de dron de una finca'", "alt:'Colored plots drawn over a drone photo of an estate'", 1),
    ("p:'Vender lotes por WhatsApp con fotos sueltas: el comprador no ve dónde está cada lote ni cuánto cuesta.'",
     "p:'Selling plots on WhatsApp with loose photos: buyers can’t see where each plot is or what it costs.'", 1),
    ("h:['Plano interactivo con los 79 lotes: un toque muestra medidas, precio y si está libre, reservado o vendido.','Vista 360° desde el terreno, con carteles en los lotes libres.','Cómo llegar, cómo comprar en cuotas y visita coordinada por WhatsApp.']",
     "h:['Interactive map with all 79 plots: one tap shows the size, the price and whether it’s available, reserved or sold.','360° view from the land, with signs on the available plots.','Directions, how to buy in installments, and visits arranged on WhatsApp. The demo is in Spanish.']", 1),
    ("s:['JavaScript','Canvas','Imágenes de satélite y dron','Vista 360°','Vercel']", "s:['JavaScript','Canvas','Satellite and drone imagery','360° view','Vercel']", 1),

    ("{t:'Vídeos con IA', q:'Reels y un vídeo para inversores', st:'Publicados en Instagram',", "{t:'AI videos', q:'Reels and a video for investors', st:'Published on Instagram',", 1),
    ("alt:'Portadas de los vídeos de Enerjet, Agro Digital y AsistIA'", "alt:'Covers of the Enerjet, Agro Digital and AsistIA videos'", 1),
    ("p:'Explicar un producto en 30 a 90 segundos a quien hace scroll, en su idioma y en su moneda.'",
     "p:'Explaining a product in 30 to 90 seconds to someone who is scrolling, in their language and their currency.'", 1),
    ("h:['Enerjet en cuatro versiones: España, inglés, Paraguay en guaraníes y Argentina en pesos.','Vídeo para inversores de Agro Digital, un marketplace mayorista.','Reels de AsistIA, RutaReparto y Paraguay Nos Ayudamos con voz IA y subtítulos palabra a palabra.']",
     "h:['Enerjet in four versions: Spain, English, Paraguay in guaraníes and Argentina in pesos.','Investor video for Agro Digital, a wholesale marketplace.','Reels for AsistIA, RutaReparto and Paraguay Nos Ayudamos with an AI voice and word-by-word subtitles.']", 1),
    ("'@hola.asistia en Instagram'", "'@hola.asistia on Instagram'", 1),
    ("'Voces con IA'", "'AI voices'", 2),

    # --- Recreación del panel de Foresca ---
    ('<div class="q">Renueva el contrato de la habitación 4, un año más.</div><div class="a">Hecho con vuestra plantilla. Te dejo el contrato y el correo de firma para revisarlos.</div><div class="doc"><span>Contrato · Habitación 4 · borrador</span><b>Enviar</b></div><small>Recreación con datos de ejemplo: el panel real es privado.</small>',
     '<div class="q">Renew the contract for room 4 for one more year.</div><div class="a">Done with your template. Here are the contract and the signing email for you to review.</div><div class="doc"><span>Contract · Room 4 · draft</span><b>Send</b></div><small>Recreated with sample data: the real dashboard is private.</small>', 1),

    # --- Plantilla de la tarjeta y textos del script ---
    ("<dt>El problema</dt>", "<dt>The problem</dt>", 1),
    ("<dt>Lo que hice</dt>", "<dt>What I did</dt>", 1),
    ("b.textContent = 'Copiado';", "b.textContent = 'Copied';", 1),
    ("b.textContent = 'Seleccionado: cópialo';", "b.textContent = 'Selected: copy it';", 1),
    ("['Pruebas','#d8c1b0']", "['Tests','#d8c1b0']", 1),
    ("['Copias','#e6c9bd']", "['Backups','#e6c9bd']", 1),
    ("['Voz IA','#cdb3a2']", "['AI voice','#cdb3a2']", 1),
    ("['Despliegue','#efc6b6']", "['Deploy','#efc6b6']", 1),
]


def main():
    s = io.open("index.html", encoding="utf-8").read()
    fallos = []
    for es, en, veces in PARES:
        n = s.count(es)
        if n != veces:
            fallos.append(f"  esperaba {veces}, hay {n}: {es[:90]}")
            continue
        s = s.replace(es, en)
    if fallos:
        print("No se generó en.html. Textos que no coinciden con index.html:")
        print("\n".join(fallos))
        sys.exit(1)
    io.open("en.html", "w", encoding="utf-8", newline="").write(s)
    print(f"en.html generado ({len(PARES)} textos traducidos)")


if __name__ == "__main__":
    main()
