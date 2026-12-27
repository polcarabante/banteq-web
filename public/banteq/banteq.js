// Origen observado al llegar a una página, sin identificadores ni almacenamiento del navegador.
(() => {
  const rutaGuias = /^\/guias(?:\/[a-z0-9-]+)?\/?$/;
  const canales = new Set(["paid", "email", "campaign", "ai", "google", "search", "internal", "referral", "unknown"]);
  const query = new URLSearchParams(location.search);
  let anterior;
  try { anterior = new URL(document.referrer); } catch { /* Puede faltar la referencia. */ }

  function detectarCanal() {
    const medio = (query.get("utm_medium") || "").trim().toLowerCase();
    if (["gclid", "dclid", "msclkid", "gbraid", "wbraid"].some(key => query.has(key)) ||
        ["cpc", "ppc", "paid", "paid_search", "paid_social", "display", "cpm"].includes(medio)) return "paid";
    if (["email", "e-mail", "newsletter"].includes(medio)) return "email";
    if (medio && medio !== "organic" && medio !== "referral") return "campaign";
    if ((query.get("utm_source") || "").toLowerCase() === "chatgpt.com") return "ai";
    if (!anterior) return medio === "referral" ? "campaign" : "unknown";
    const host = anterior.hostname.toLowerCase();
    const de = domain => host === domain || host.endsWith("." + domain);
    if (host === location.hostname || de("banteq.com")) return "internal";
    if (["chatgpt.com", "chat.openai.com", "perplexity.ai", "claude.ai", "gemini.google.com", "copilot.microsoft.com"].some(de)) return "ai";
    if (["google.es", "google.com", "google.cat"].some(domain => host === domain || host === "www." + domain)) return "google";
    if (["bing.com", "duckduckgo.com", "search.yahoo.com", "search.brave.com", "ecosia.org"].some(de)) return "search";
    return "referral";
  }

  let sourceSignal = detectarCanal();
  let entryPath = location.pathname;
  const paso = location.hash.match(/^#hablemos~bq-([a-z]+)$/);
  if (paso && canales.has(paso[1])) {
    if (sourceSignal === "internal" && anterior?.origin === location.origin && rutaGuias.test(anterior.pathname)) {
      sourceSignal = paso[1];
      entryPath = anterior.pathname;
    }
    history.replaceState(history.state, "", location.pathname + location.search + "#hablemos");
  }
  window.BANTEQ_ENTRADA = { sourceSignal, entryPath };

  // Solo el contacto desde una guía necesita pasar el canal entre documentos.
  if (rutaGuias.test(location.pathname)) {
    document.addEventListener("click", event => {
      if (event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.altKey || event.shiftKey) return;
      const enlace = event.target.closest?.("a[data-bq-contacto-guia]");
      if (!enlace) return;
      const destino = new URL(enlace.href);
      if (destino.origin !== location.origin || destino.hash !== "#hablemos") return;
      event.preventDefault();
      destino.hash = "hablemos~bq-" + sourceSignal;
      location.assign(destino.href);
    });
  }
})();

// Ajustes de Banteq sobre el runtime de Framer.
(() => {
  // Los formularios de Framer envían a la API de Framer. Aquí se redirigen al
  // endpoint propio (/api/leads), que guarda el contacto y avisa al equipo.
  const nativeFetch = window.fetch.bind(window);

  const contextoSolicitud = () => ({
    ...window.BANTEQ_ENTRADA,
    page: window.location.origin + window.location.pathname, pageTitle: document.title,
  });

  const readHeader = (headers, name) => {
    if (!headers) return undefined;
    if (typeof headers.get === "function") return headers.get(name);
    return headers[name];
  };

  // Envío en curso (lo fija la validación de más abajo al dejar pasar un envío).
  let envio = null;
  const respuesta = (status, body) => new Response(JSON.stringify(body), { status, headers: { "Content-Type": "application/json" } });

  window.fetch = (input, init = {}) => {
    const isFramerForm = readHeader(init.headers, "Framer-POW") || readHeader(init.headers, "Framer-Form-Fields");
    if (!isFramerForm || !(init.body instanceof FormData)) return nativeFetch(input, init);
    return enviarSolicitud(Object.fromEntries(init.body.entries()), envio && envio.form);
  };

  // Envía la solicitud a /api/leads y deja el resultado a la vista. La usa Framer (primer intento,
  // a través de fetch) y, tras un error, la validación de más abajo: Framer se queda en su estado
  // de error y ya no reenvía, así que los reintentos se mandan desde aquí.
  const enviarSolicitud = (fields, form) => {
    const pick = (...keys) => keys.map((key) => fields[key]).find(Boolean) || "";
    // Campos trampa de Framer: si alguno viene relleno, es un bot y no se envía nada.
    const honeypots = ["website", "subject", "title", "description", "feedback", "notes", "details", "remarks", "comments"];
    if (honeypots.some((key) => fields[key])) return Promise.resolve(respuesta(200, {}));
    const payload = {
      formType: "Contacto web",
      origin: window.location.pathname,
      name: pick("Name", "name", "Nombre"),
      company: pick("Company", "company", "Empresa"),
      email: pick("Email", "email"),
      message: pick("Message", "message", "Mensaje"),
    };
    // Método de contacto elegido (selector de más abajo): el cliente da el teléfono o el correo,
    // no los dos. Sin selector (si no llegó a montarse) el formulario sigue siendo el de correo.
    if (fields.ContactMethod === "whatsapp") {
      const prefix = String(fields.PhonePrefix || "34").replace(/\D/g, "");
      let number = String(fields.Phone || "").replace(/\D/g, "");
      // El 0 inicial de los números nacionales (06…, 07…) no forma parte del número internacional;
      // en Italia sí.
      if (prefix !== "39") number = number.replace(/^0+/, "");
      payload.contactPreference = "WhatsApp";
      payload.phone = number ? `+${prefix}${number}` : "";
      payload.email = "";
    } else if (fields.ContactMethod === "email") {
      payload.contactPreference = "Correo electrónico";
    }
    const clave = JSON.stringify(payload);
    // La misma solicitud ya se envió bien desde esta página: no se manda otra vez.
    if (form && form.dataset.bqEnviado === clave) {
      terminarEnvio(form, "ok", "Ya hemos recibido esta solicitud. Te escribiremos pronto.");
      return Promise.resolve(respuesta(200, { ok: true }));
    }
    Object.assign(payload, contextoSolicitud());
    payload.elapsedMs = form ? Date.now() - Number(form.dataset.bqInicio || 0) : undefined;

    return nativeFetch("/api/leads", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    }).then(
      async (res) => {
        let data = {};
        try {
          data = await res.clone().json();
        } catch {}
        if (res.ok && data.ok) {
          if (form) {
            form.dataset.bqEnviado = clave;
            delete form.dataset.bqFallo;
          }
          const destino = payload.contactPreference === "WhatsApp"
            ? `Te escribiremos por WhatsApp al ${payload.phone}.`
            : `Te responderemos a ${payload.email}${data.confirmation ? " y te hemos enviado una confirmación" : ""}.`;
          terminarEnvio(form, "ok", `Solicitud recibida. ${destino}`);
          return res;
        }
        // Cualquier otra respuesta es un error: nunca se da por enviada.
        if (form) form.dataset.bqFallo = "1";
        if (form && data.fields) marcarErroresServidor(form, data.fields);
        terminarEnvio(form, "error", data.code === "validation" || data.code === "rate_limit"
          ? data.error
          : "No hemos podido enviar tu solicitud. Inténtalo de nuevo en unos minutos.");
        return res.ok ? respuesta(502, { error: { message: data.error || "Envío no confirmado" } }) : res;
      },
      (error) => {
        if (form) form.dataset.bqFallo = "1";
        terminarEnvio(form, "error", "No hemos podido enviar tu solicitud. Revisa tu conexión e inténtalo de nuevo.");
        throw error;
      },
    );
  };

  // Tiras en bucle (tiras de herramientas, carrusel de palabras, logos del hero). Cada tira es una
  // animación de compositor sobre su <ul>; aquí solo se pausa fuera de pantalla (con margen para que
  // ya esté en marcha al entrar), con la pestaña oculta y con «reducir movimiento». Sin React.
  const reduceMotion = matchMedia("(prefers-reduced-motion: reduce)");
  const tickers = new Map(); // <ul> → visible
  const isLoop = (a) => a.effect && a.effect.getTiming().iterations === Infinity && a.effect.target && a.effect.target.tagName === "UL";
  const applyTicker = (ul) => {
    const run = tickers.get(ul) && !document.hidden && !reduceMotion.matches;
    for (const a of ul.getAnimations()) {
      if (!isLoop(a)) continue;
      if (run && a.playState === "paused") a.play();
      else if (!run && a.playState === "running") a.pause();
    }
  };
  const tickerIO = new IntersectionObserver(
    (entries) => {
      for (const entry of entries) {
        const ul = entry.target.querySelector(":scope > ul");
        if (!ul || !tickers.has(ul)) continue;
        tickers.set(ul, entry.isIntersecting);
        applyTicker(ul);
      }
    },
    { rootMargin: "200px 0px" },
  );
  const scanTickers = () => {
    if (document.hidden) return;
    for (const [ul] of tickers) {
      if (!ul.isConnected) {
        tickerIO.unobserve(ul.parentElement);
        tickers.delete(ul);
      }
    }
    for (const a of document.getAnimations()) {
      if (!isLoop(a)) continue;
      const ul = a.effect.target;
      if (!tickers.has(ul)) {
        tickers.set(ul, true);
        tickerIO.observe(ul.parentElement);
      }
    }
    // Framer vuelve a crear la animación al cambiar de tamaño: se reaplica el estado conocido.
    for (const [ul] of tickers) applyTicker(ul);
    mountCuadroVideo();
  };

  // «Quiénes somos»: si el cuadrado central tiene vídeo (tools/contenido.py → CUADRO_CENTRAL), se
  // coloca encima del logo y solo se reproduce mientras se ve.
  const cuadro = window.BANTEQ_CUADRO;
  const mountCuadroVideo = () => {
    if (!cuadro || !cuadro.video) return;
    const inner = document.querySelector('#banteq [data-framer-name="Video Inner"]');
    if (!inner || inner.querySelector(".bq-cuadro-video")) return;
    const video = document.createElement("video");
    video.className = "bq-cuadro-video";
    video.muted = true;
    video.loop = true;
    video.playsInline = true;
    video.preload = "none";
    video.setAttribute("aria-hidden", "true");
    if (cuadro.poster) video.poster = cuadro.poster;
    video.src = cuadro.video;
    inner.appendChild(video);
    new IntersectionObserver(([entry]) => {
      if (entry.isIntersecting && !document.hidden && !reduceMotion.matches) video.play().catch(() => {});
      else video.pause();
    }).observe(inner);
  };
  // ---------------------------------------------------------------------------------------------
  // Tarjetas de proyecto con demo: una grabación real de la web del cliente se reproduce encima de
  // la imagen de la tarjeta, que es su primer fotograma (tools/demo_margon.mjs). Con ratón, mientras
  // el cursor está sobre la tarjeta, y al salir vuelve a la imagen fija; sin ratón (móvil, tableta),
  // mientras la tarjeta se ve en pantalla. El vídeo no se descarga hasta que la tarjeta está cerca.
  // ---------------------------------------------------------------------------------------------
  const demos = window.BANTEQ_DEMOS || {};
  const DEMO_IMG = Object.keys(demos).map((name) => `img[src*="${name}"]`).join(",");
  const conRaton = window.matchMedia("(hover: hover) and (pointer: fine)");
  const ahorroDatos = () => !!(navigator.connection && navigator.connection.saveData);
  const mountDemo = (img) => {
    const marco = img.closest('[data-framer-name="Image"]');
    const tarjeta = marco && marco.closest(".framer-fesYP");
    if (!tarjeta || marco.querySelector(".bq-demo")) return;
    const src = demos[Object.keys(demos).find((name) => img.src.includes(name))];
    const video = document.createElement("video");
    video.className = "bq-demo";
    video.muted = true;
    video.loop = true;
    video.playsInline = true;
    video.preload = "none";
    video.setAttribute("aria-hidden", "true");
    marco.appendChild(video);
    let dentro = false; // el cursor está sobre la tarjeta
    let visible = false; // la tarjeta se ve (casi) entera
    const cargar = (modo) => {
      if (!video.src) {
        video.preload = modo;
        video.src = src;
      }
    };
    const sync = () => {
      const activo = !document.hidden && !reduceMotion.matches && (conRaton.matches ? dentro : visible && !ahorroDatos());
      if (activo) {
        cargar("auto");
        video.play().catch(() => {});
      } else {
        video.pause();
        video.classList.remove("bq-demo-on");
        // Con ratón, la próxima vez empieza desde el principio (cuando ya se ha fundido con la imagen).
        if (conRaton.matches && video.src) setTimeout(() => !dentro && (video.currentTime = 0), 220);
      }
    };
    // Solo se enseña cuando ya hay fotogramas: hasta entonces se sigue viendo la imagen fija.
    video.addEventListener("playing", () => video.classList.add("bq-demo-on"));
    // En el carrusel, la banda de las flechas cruza la tarjeta por el centro y no es hija suya: el
    // cursor «sale» de la tarjeta al pasar por ahí. Se escucha en el carrusel y se mira la posición.
    const zona = tarjeta.closest(".framer-HWODK") || tarjeta;
    const sobre = (event) => {
      const r = tarjeta.getBoundingClientRect();
      const ahora = event.pointerType === "mouse" && event.clientX >= r.left && event.clientX <= r.right && event.clientY >= r.top && event.clientY <= r.bottom;
      if (ahora !== dentro) {
        dentro = ahora;
        sync();
      }
    };
    zona.addEventListener("pointermove", sobre, { passive: true });
    zona.addEventListener("pointerleave", () => {
      if (dentro) {
        dentro = false;
        sync();
      }
    });
    new IntersectionObserver(([entry]) => {
      visible = entry.isIntersecting;
      sync();
    }, { threshold: 0.6 }).observe(marco);
    // Al acercarse la tarjeta: con ratón basta la cabecera del vídeo; sin él, se va a reproducir.
    const cerca = new IntersectionObserver(([entry]) => {
      if (!entry.isIntersecting || reduceMotion.matches || ahorroDatos()) return;
      cargar(conRaton.matches ? "metadata" : "auto");
      cerca.disconnect();
    }, { rootMargin: "300px" });
    cerca.observe(marco);
    document.addEventListener("visibilitychange", sync);
  };
  const scanDemos = () => DEMO_IMG && document.querySelectorAll(DEMO_IMG).forEach(mountDemo);


  // ---------------------------------------------------------------------------------------------
  // Demostraciones de la sección «Automatización e inteligencia artificial» (HTML en
  // tools/demos.py). Cada una es una línea de tiempo de pasos (data-pasos, en ms): un elemento con
  // data-en="k" aparece en el paso k y con data-hasta="m" desaparece en el m; data-marca="k" lo
  // resalta (botón pulsado, mesa elegida…); data-escribe teclea su texto. Solo corre la que se ve:
  // fuera de pantalla, con la pestaña oculta o en pausa no hay temporizadores. Con «reducir
  // movimiento» no arranca sola y enseña el resultado final. La barra de progreso es una animación
  // del compositor (Web Animations); los pasos cambian clases y el CSS hace las transiciones.
  // ---------------------------------------------------------------------------------------------
  const ICO_PAUSA = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M5 3.5v9M11 3.5v9"/></svg>';
  const ICO_PLAY = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M5 3.2v9.6L12.8 8z" fill="currentColor"/></svg>';
  const ICO_OTRA = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8a5 5 0 1 0 1.5-3.6M3 2.8v2.6h2.6"/></svg>';
  const mmss = (ms) => {
    const s = Math.max(0, Math.round(ms / 1000));
    return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`;
  };
  const demosActivas = new Set();
  let relojDemos = 0;
  const tickDemos = () => {
    for (const d of demosActivas) d.tick();
    if (!demosActivas.size) {
      clearInterval(relojDemos);
      relojDemos = 0;
    }
  };
  const montarDemo = (video) => {
    if (video.dataset.bqListo) return;
    video.dataset.bqListo = "1";
    const pasos = video.dataset.pasos.split(",").map(Number);
    const inicio = [];
    let total = 0;
    for (const p of pasos) {
      inicio.push(total);
      total += p;
    }
    const titulo = video.getAttribute("aria-label") || "Demostración";
    const ctrl = document.createElement("div");
    ctrl.className = "bq-dm-ctrl";
    ctrl.innerHTML =
      `<button type="button" class="bq-dm-play" aria-label="Reproducir ${titulo}">${ICO_PLAY}</button>` +
      `<span class="bq-dm-tiempo">0:00 / ${mmss(total)}</span><span class="bq-dm-barra"><i></i></span>` +
      `<button type="button" class="bq-dm-otra" aria-label="Volver a empezar ${titulo}">${ICO_OTRA}</button>`;
    video.appendChild(ctrl);
    const boton = ctrl.querySelector(".bq-dm-play");
    const tiempo = ctrl.querySelector(".bq-dm-tiempo");
    const barra = ctrl.querySelector(".bq-dm-barra i");
    const items = [...video.querySelectorAll("[data-en]")];
    const marcas = [...video.querySelectorAll("[data-marca]")];
    const fases = [...video.querySelectorAll(".bq-dm-fases li")];
    const escribir = [...video.querySelectorAll("[data-escribe]")];
    // En las páginas traducidas (window.BQT, banteq-i18n.js) el texto a teclear es el traducido.
    for (const el of escribir) el.dataset.texto = window.BQT ? window.BQT(el.textContent) : el.textContent;
    const anim = barra.animate([{ transform: "scaleX(0)" }, { transform: "scaleX(1)" }], { duration: total, fill: "both" });
    anim.pause();
    let paso = -1;
    let visible = false;
    let pausadaPorUsuario = false;
    const tecleos = new Map();
    const pararTecleos = () => {
      for (const id of tecleos.values()) clearInterval(id);
      tecleos.clear();
    };
    const teclear = (el) => {
      const texto = el.dataset.texto;
      if (reduceMotion.matches) return (el.textContent = texto);
      let n = Number(el.dataset.n || 0);
      el.classList.add("bq-tecleando");
      const id = setInterval(() => {
        n += 1;
        el.dataset.n = String(n);
        el.textContent = texto.slice(0, n);
        if (n >= texto.length) {
          clearInterval(id);
          tecleos.delete(el);
          el.classList.remove("bq-tecleando");
        }
      }, Math.max(18, Math.min(55, 900 / texto.length)));
      tecleos.set(el, id);
    };
    const aplicar = (k) => {
      if (k === paso) return;
      const atras = k < paso;
      paso = k;
      video.dataset.paso = String(k);
      for (const el of items) {
        const fuera = Boolean(el.dataset.hasta) && k >= Number(el.dataset.hasta);
        el.classList.toggle("on", k >= Number(el.dataset.en) && !fuera);
        el.classList.toggle("fuera", fuera);
      }
      for (const el of marcas) el.classList.toggle("marcado", k >= Number(el.dataset.marca));
      let actual = -1;
      fases.forEach((li, i) => {
        if (k >= Number(li.dataset.desde)) actual = i;
      });
      fases.forEach((li, i) => {
        li.classList.toggle("activa", i === actual);
        li.classList.toggle("hecha", i < actual);
      });
      for (const el of escribir) {
        const visibleEl = el.classList.contains("on") || !el.hasAttribute("data-en");
        const tocaEscribir = el.closest("[data-en]") ? el.closest("[data-en]").classList.contains("on") : true;
        if (atras || !visibleEl || !tocaEscribir) {
          if (tecleos.has(el)) {
            clearInterval(tecleos.get(el));
            tecleos.delete(el);
          }
          if (atras || !tocaEscribir) {
            el.dataset.n = "0";
            el.textContent = "";
          }
          continue;
        }
        if (Number(el.dataset.n || 0) < el.dataset.texto.length && !tecleos.has(el)) teclear(el);
      }
    };
    const pasoEn = (ms) => {
      let k = 0;
      for (let i = 0; i < inicio.length; i++) if (ms >= inicio[i]) k = i + 1;
      return k;
    };
    const ponerBoton = (reproduce) => {
      boton.innerHTML = reproduce ? ICO_PAUSA : ICO_PLAY;
      boton.setAttribute("aria-label", `${reproduce ? "Pausar" : "Reproducir"} ${titulo}`);
      video.classList.toggle("reproduce", reproduce);
    };
    const estado = {
      tick() {
        const ms = anim.currentTime || 0;
        aplicar(pasoEn(ms));
        tiempo.textContent = `${mmss(ms)} / ${mmss(total)}`;
      },
    };
    // Para revisar la demostración en un momento concreto (pruebas): video.bqIr(ms).
    video.bqIr = (ms) => {
      anim.currentTime = ms;
      paso = -1;
      estado.tick();
    };
    const reproducir = () => {
      if (anim.playState === "finished") reiniciar(false);
      // Los tecleos a medias siguen donde se quedaron.
      paso = -1;
      estado.tick();
      anim.play();
      ponerBoton(true);
      demosActivas.add(estado);
      if (!relojDemos) relojDemos = setInterval(tickDemos, 150);
    };
    const pausar = () => {
      anim.pause();
      pararTecleos();
      for (const el of escribir) el.classList.remove("bq-tecleando");
      ponerBoton(false);
      demosActivas.delete(estado);
    };
    const reiniciar = (seguir) => {
      pararTecleos();
      for (const el of escribir) {
        el.dataset.n = "0";
        el.textContent = "";
      }
      anim.currentTime = 0;
      aplicar(0);
      tiempo.textContent = `0:00 / ${mmss(total)}`;
      if (seguir) reproducir();
    };
    // Al acabar: un momento con el resultado a la vista, fundido y otra vez desde el principio.
    anim.onfinish = () => {
      demosActivas.delete(estado);
      estado.tick();
      ponerBoton(false);
      if (pausadaPorUsuario || !visible || reduceMotion.matches) return;
      video.classList.add("bq-dm-fundido");
      setTimeout(() => {
        video.classList.remove("bq-dm-fundido");
        if (visible && !pausadaPorUsuario && !document.hidden) reiniciar(true);
      }, 450);
    };
    const decidir = () => {
      const debe = visible && !pausadaPorUsuario && !document.hidden && !reduceMotion.matches;
      if (debe && anim.playState !== "running") reproducir();
      else if (!debe && anim.playState === "running") pausar();
    };
    boton.addEventListener("click", () => {
      if (anim.playState === "running") {
        pausadaPorUsuario = true;
        pausar();
      } else {
        pausadaPorUsuario = false;
        reproducir();
      }
    });
    ctrl.querySelector(".bq-dm-otra").addEventListener("click", () => {
      pausadaPorUsuario = false;
      reiniciar(true);
    });
    // Clic en la propia demostración = pausa / sigue, como en un vídeo.
    video.querySelector(".bq-dm-escena").addEventListener("click", () => boton.click());
    new IntersectionObserver(([entrada]) => {
      visible = entrada.isIntersecting;
      decidir();
    }, { threshold: 0.45 }).observe(video);
    document.addEventListener("visibilitychange", decidir);
    reduceMotion.addEventListener("change", decidir);
    // Estado inicial: en blanco para empezar a contar la historia; con «reducir movimiento», el
    // resultado final.
    if (reduceMotion.matches) {
      anim.currentTime = total;
      aplicar(pasos.length);
      for (const el of escribir) el.textContent = el.dataset.texto;
      tiempo.textContent = `${mmss(total)} / ${mmss(total)}`;
    } else aplicar(0);
  };
  const montarDemos = () => document.querySelectorAll(".bq-dm-video:not([data-bq-listo])").forEach(montarDemo);

  // Garantía de 60 días (tarjeta bajo las demostraciones): fundido corto la primera vez que entra
  // en pantalla. Si ya está a la vista, con movimiento reducido o sin IntersectionObserver, se
  // queda como está (visible). Solo cambian opacidad y desplazamiento (banteq.css).
  const montarGarantia = () => document.querySelectorAll(".bq-garantia:not([data-bq-listo])").forEach((g) => {
    g.dataset.bqListo = "1";
    if (reduceMotion.matches || !("IntersectionObserver" in window)) return;
    if (g.getBoundingClientRect().top < window.innerHeight * 0.9) return;
    g.classList.add("bq-garantia-espera");
    const io = new IntersectionObserver((entradas) => {
      if (!entradas.some((e) => e.isIntersecting)) return;
      io.disconnect();
      requestAnimationFrame(() => g.classList.remove("bq-garantia-espera"));
    }, { rootMargin: "0px 0px -12% 0px" });
    io.observe(g);
  });

  // ---------------------------------------------------------------------------------------------
  // Formulario de contacto: el cliente elige cómo prefiere que le contactemos, WhatsApp (por
  // defecto) o correo, y solo tiene que dar ese dato. El formulario es el de Framer; aquí se le
  // añaden el selector, el aviso y el campo de teléfono con prefijo, y se activa como obligatorio
  // solo el campo del método elegido. El aspecto está en banteq.css («Formulario de contacto»).
  // Nunca se abre WhatsApp: el dato viaja con el resto del formulario a /api/leads.
  // ---------------------------------------------------------------------------------------------
  const PREFIJOS =
    "España|34,Andorra|376,Portugal|351,Francia|33,Italia|39,Alemania|49,Reino Unido|44,Irlanda|353," +
    "Países Bajos|31,Bélgica|32,Luxemburgo|352,Suiza|41,Austria|43,Dinamarca|45,Suecia|46,Noruega|47," +
    "Finlandia|358,Islandia|354,Polonia|48,Chequia|420,Eslovaquia|421,Hungría|36,Rumanía|40,Bulgaria|359," +
    "Grecia|30,Croacia|385,Eslovenia|386,Serbia|381,Estonia|372,Letonia|371,Lituania|370,Ucrania|380," +
    "Malta|356,Chipre|357,Turquía|90,Marruecos|212,Argelia|213,Túnez|216,Egipto|20,Senegal|221," +
    "Guinea Ecuatorial|240,Nigeria|234,Sudáfrica|27,Estados Unidos y Canadá|1,México|52,Argentina|54," +
    "Bolivia|591,Brasil|55,Chile|56,Colombia|57,Costa Rica|506,Cuba|53,Ecuador|593,El Salvador|503," +
    "Guatemala|502,Honduras|504,Nicaragua|505,Panamá|507,Paraguay|595,Perú|51,Uruguay|598,Venezuela|58," +
    "Arabia Saudí|966,Catar|974,Emiratos Árabes Unidos|971,Israel|972,India|91,Pakistán|92,China|86," +
    "Hong Kong|852,Japón|81,Corea del Sur|82,Filipinas|63,Indonesia|62,Singapur|65,Tailandia|66," +
    "Vietnam|84,Australia|61,Nueva Zelanda|64";
  const ICONO_WHATSAPP =
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.16-.17.2-.35.22-.64.08-.3-.15-1.26-.46-2.4-1.48-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.6.13-.14.3-.35.44-.52.15-.18.2-.3.3-.5.1-.2.05-.37-.03-.52-.07-.15-.66-1.61-.91-2.2-.24-.58-.49-.5-.67-.51l-.57-.01c-.2 0-.52.07-.8.37-.27.3-1.04 1.02-1.04 2.48s1.07 2.88 1.21 3.07c.15.2 2.1 3.2 5.08 4.49.71.3 1.26.49 1.7.63.71.22 1.36.19 1.87.11.57-.08 1.76-.72 2-1.41.25-.7.25-1.29.18-1.42-.08-.12-.27-.2-.57-.35M12.05 21.79h-.01a9.87 9.87 0 0 1-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.86 9.86 0 0 1-1.51-5.26c0-5.45 4.44-9.88 9.89-9.88a9.83 9.83 0 0 1 6.99 2.9 9.82 9.82 0 0 1 2.9 6.99c-.01 5.45-4.44 9.88-9.89 9.88m8.41-18.3A11.82 11.82 0 0 0 12.05 0C5.5 0 .16 5.34.16 11.89c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.88 11.88 0 0 0 5.68 1.45h.01c6.55 0 11.89-5.34 11.89-11.89a11.82 11.82 0 0 0-3.48-8.42"/></svg>';
  const ICONO_CORREO =
    '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="2.75" y="4.75" width="18.5" height="14.5" rx="3"/><path d="m3.5 7 8.5 6.25L20.5 7"/></svg>';
  const FLECHA = '<svg viewBox="0 0 10 10" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="m2 3.75 3 3 3-3"/></svg>';

  const enhanceContactForm = (form) => {
    if (form.dataset.bqContacto) return;
    const emailInput = form.querySelector('input[name="Email"]');
    const emailLabel = emailInput && emailInput.closest("label");
    if (!emailLabel || emailLabel.parentElement !== form) return;
    form.dataset.bqContacto = "1";

    const selector = document.createElement("div");
    selector.className = "bq-metodo";
    selector.setAttribute("role", "radiogroup");
    selector.setAttribute("aria-label", "¿Cómo prefieres que te contactemos?");
    selector.innerHTML =
      '<label class="bq-metodo-opcion"><input type="radio" name="ContactMethod" value="whatsapp" checked>' +
      `<span class="bq-metodo-cara">${ICONO_WHATSAPP}<span>WhatsApp</span></span>` +
      '<span class="bq-metodo-sello">Recomendado</span></label>' +
      '<label class="bq-metodo-opcion"><input type="radio" name="ContactMethod" value="email">' +
      `<span class="bq-metodo-cara">${ICONO_CORREO}<span>Correo electrónico</span></span></label>`;

    const note = document.createElement("p");
    note.className = "bq-metodo-nota";
    note.textContent = "Recomendamos WhatsApp para una comunicación más rápida y directa.";

    // El campo de teléfono es una copia del de correo: mismas clases de Framer, mismo aspecto.
    const telLabel = emailLabel.cloneNode(true);
    const telInput = telLabel.querySelector("input");
    telLabel.dataset.bqCampo = "tel";
    emailLabel.dataset.bqCampo = "email";
    telInput.removeAttribute("id");
    telInput.name = "Phone";
    telInput.type = "tel";
    telInput.value = "";
    telInput.placeholder = "Número de WhatsApp*";
    telInput.inputMode = "tel";
    telInput.autocomplete = "tel-national";
    telInput.setAttribute("aria-label", "Número de WhatsApp");
    // El prefijo va después del <input> en el HTML (y delante a la vista, con order: -1): así, al
    // tocar el hueco del campo, el <label> lleva el foco al número y no abre la lista de países.
    const prefix = document.createElement("span");
    prefix.className = "bq-prefijo";
    prefix.innerHTML = `<span class="bq-prefijo-valor">+34</span>${FLECHA}<select name="PhonePrefix" aria-label="Prefijo del país"></select>`;
    const select = prefix.querySelector("select");
    for (const item of PREFIJOS.split(",")) {
      const [country, code] = item.split("|");
      select.add(new Option(`${country} (+${code})`, code, code === "34", code === "34"));
    }
    telInput.after(prefix);

    emailLabel.before(selector, note, telLabel);

    const validateTel = () => {
      const digits = telInput.value.replace(/\D/g, "");
      const ok = select.value === "34" ? /^[6-9]\d{8}$/.test(digits) : digits.length >= 6 && digits.length <= 14;
      telInput.setCustomValidity(telInput.disabled || !digits || ok ? "" : "Introduce un número de teléfono válido.");
    };
    const sync = () => {
      const whatsapp = (form.querySelector('input[name="ContactMethod"]:checked') || {}).value !== "email";
      form.dataset.bqMetodo = whatsapp ? "whatsapp" : "email";
      // Solo cuenta (obligatorio, validado y enviado) el campo del método elegido.
      telInput.disabled = select.disabled = !whatsapp;
      telInput.required = whatsapp;
      emailInput.disabled = whatsapp;
      emailInput.required = !whatsapp;
      prefix.querySelector(".bq-prefijo-valor").textContent = `+${select.value}`;
      telInput.classList.toggle("framer-form-input-empty", !telInput.value);
      validateTel();
    };
    selector.addEventListener("change", sync);
    select.addEventListener("change", sync);
    telInput.addEventListener("input", sync);
    form.addEventListener("reset", () => setTimeout(sync, 0));
    sync();
    // Los avisos los pone la validación propia (debajo de cada campo), no el navegador.
    form.noValidate = true;
    form.dataset.bqInicio = String(Date.now());
    form.addEventListener("input", (event) => {
      if (event.target.matches && event.target.matches("[aria-invalid]")) desmarcar(event.target);
    });
    selector.addEventListener("change", () => {
      for (const input of form.querySelectorAll("[aria-invalid]")) desmarcar(input);
    });
  };
  // ---------------------------------------------------------------------------------------------
  // Validación del formulario de contacto, con el error debajo de cada campo, y estado del envío
  // (enviando, recibido o error) debajo del botón. Corre antes que Framer: si hay errores, o si ya
  // hay un envío en curso, Framer no llega a enviar nada.
  // ---------------------------------------------------------------------------------------------
  const TEXTOS = {
    Name: "Escribe tu nombre.",
    Company: "Escribe el nombre de tu empresa.",
    Message: "Cuéntanos qué te gustaría mejorar.",
    Phone: "Escribe tu número de WhatsApp.",
    PhoneMal34: "Revisa el número: en España son 9 cifras (por ejemplo, 612 345 678).",
    PhoneMal: "Revisa el número de teléfono (sin el prefijo del país).",
    Email: "Escribe tu correo electrónico.",
    EmailMal: "Revisa el correo: parece incompleto (por ejemplo, nombre@empresa.com).",
  };
  const DEL_SERVIDOR = { name: "Name", company: "Company", message: "Message", phone: "Phone", email: "Email" };
  const campo = (form, nombre) => form.querySelector(`[name="${nombre}"]`);
  const errorDe = (input, crear) => {
    const caja = input.closest("label") || input;
    let error = caja.nextElementSibling;
    if (error && error.classList.contains("bq-error")) return error;
    if (!crear) return null;
    error = document.createElement("p");
    error.className = "bq-error";
    error.id = `bq-error-${input.name}`;
    error.setAttribute("role", "alert");
    caja.after(error);
    return error;
  };
  const marcar = (input, texto) => {
    const caja = input.closest("label") || input;
    errorDe(input, true).textContent = texto;
    caja.dataset.bqInvalido = "1";
    input.setAttribute("aria-invalid", "true");
    input.setAttribute("aria-describedby", `bq-error-${input.name}`);
  };
  const desmarcar = (input) => {
    const caja = input.closest("label") || input;
    const error = errorDe(input, false);
    if (error) error.remove();
    delete caja.dataset.bqInvalido;
    input.removeAttribute("aria-invalid");
    input.removeAttribute("aria-describedby");
  };
  const validar = (form) => {
    const errores = [];
    const whatsapp = form.dataset.bqMetodo !== "email";
    for (const nombre of ["Name", "Company"]) {
      const input = campo(form, nombre);
      if (input && !input.value.trim()) errores.push([input, TEXTOS[nombre]]);
    }
    if (whatsapp) {
      const tel = campo(form, "Phone");
      const prefijo = (campo(form, "PhonePrefix") || {}).value || "34";
      const cifras = tel ? tel.value.replace(/\D/g, "").replace(prefijo === "39" ? /^$/ : /^0+/, "") : "";
      if (tel && !cifras) errores.push([tel, TEXTOS.Phone]);
      else if (tel && prefijo === "34" && !/^[6-9]\d{8}$/.test(cifras)) errores.push([tel, TEXTOS.PhoneMal34]);
      else if (tel && (cifras.length < 6 || cifras.length + prefijo.length > 15)) errores.push([tel, TEXTOS.PhoneMal]);
    } else {
      const email = campo(form, "Email");
      const valor = email ? email.value.trim() : "";
      if (email && !valor) errores.push([email, TEXTOS.Email]);
      else if (email && !/^[^\s@]+@[^\s@.]+(\.[^\s@.]+)*\.[a-z]{2,}$/i.test(valor)) errores.push([email, TEXTOS.EmailMal]);
    }
    const mensaje = form.querySelector('textarea[name="Message"], [name="Message"]');
    if (mensaje && !mensaje.value.trim()) errores.push([mensaje, TEXTOS.Message]);
    return errores;
  };
  const marcarErroresServidor = (form, fields) => {
    for (const [clave, texto] of Object.entries(fields)) {
      const input = DEL_SERVIDOR[clave] && campo(form, DEL_SERVIDOR[clave]);
      if (input) marcar(input, texto);
    }
  };
  const estadoDe = (form) => {
    let estado = form.querySelector(".bq-estado");
    if (estado) return estado;
    const boton = form.querySelector('[type="submit"]');
    const fila = boton && [...form.children].find((c) => c.contains(boton));
    estado = document.createElement("p");
    estado.className = "bq-estado";
    estado.setAttribute("aria-live", "polite");
    (fila || form.lastElementChild).after(estado);
    return estado;
  };
  const mostrarEstado = (form, tipo, texto) => {
    const estado = estadoDe(form);
    estado.dataset.tipo = tipo;
    estado.textContent = texto;
  };
  function terminarEnvio(form, tipo, texto) {
    if (!form) return;
    delete form.dataset.bqEnviando;
    clearTimeout(Number(form.dataset.bqGuarda || 0));
    if (envio && envio.form === form) envio = null;
    mostrarEstado(form, tipo, texto);
  }
  document.addEventListener(
    "submit",
    (event) => {
      const form = event.target;
      if (!(form instanceof HTMLFormElement) || !form.dataset.bqContacto) return;
      const parar = () => {
        event.preventDefault();
        event.stopImmediatePropagation();
      };
      // Un envío a la vez: los clics repetidos mientras se envía no hacen nada.
      if (form.dataset.bqEnviando) return parar();
      for (const input of form.querySelectorAll("[aria-invalid]")) desmarcar(input);
      const errores = validar(form);
      if (errores.length) {
        parar();
        for (const [input, texto] of errores) marcar(input, texto);
        errores[0][0].focus({ preventScroll: false });
        mostrarEstado(form, "error", errores.length > 1 ? "Revisa los campos marcados." : "Revisa el campo marcado.");
        return;
      }
      form.dataset.bqEnviando = "1";
      envio = { form };
      mostrarEstado(form, "enviando", "Enviando tu solicitud…");
      // Reintento tras un error: lo envía este script (Framer ya no lo haría).
      if (form.dataset.bqFallo) {
        parar();
        enviarSolicitud(Object.fromEntries(new FormData(form).entries()), form).catch(() => {});
      }
      // Si en 30 s no hubiera respuesta, se libera el formulario para poder reintentar.
      form.dataset.bqGuarda = String(setTimeout(() => {
        if (form.dataset.bqEnviando) terminarEnvio(form, "error", "No hemos podido confirmar el envío. Inténtalo de nuevo.");
      }, 30000));
    },
    true,
  );

  function enlazarWebNueva(root) {
    if (!["/", "/desarrollo-web", "/desarrollo-web/"].includes(location.pathname)) return;
    const entries = root.matches?.(".bq-formula-entrada") ? [root] : root.querySelectorAll(".bq-formula-entrada");
    for (const entry of entries) {
      if (entry.querySelector("[data-web-nueva]")) continue;
      const link = document.createElement("a");
      link.href = "/desarrollo-web/cuestionario";
      link.dataset.webNueva = "true";
      link.className = "bq-formula-boton";
      link.style.cssText = "padding:12px 18px;white-space:normal;text-align:center";
      link.textContent = "¿No tienes web? Pide tu primera web";
      const note = document.createElement("span");
      note.textContent = "Desarrollo gratis si dos clientes que nos recomiendes contratan en 12 meses. Con uno, 100 €. Sin ninguno, 200 €. Cuota mínima de mantenimiento de 35 €/mes con 12 meses de permanencia. Precios sin IVA.";
      note.style.cssText = "font:15px/1.45 Geist,sans-serif;color:inherit;max-width:36em;text-align:center";
      entry.style.flexWrap = "wrap";
      entry.style.alignItems = "center";
      entry.style.gap = "10px";
      entry.append(link,note);
    }
  }
  function enlazarDiagnostico(root) {
    const links = root.querySelectorAll ? root.querySelectorAll("a") : [];
    for (const link of links) {
      if (/^(?:solicitar diagn[oó]stico|realizar diagn[oó]stico avanzado|quiero mejorar)(?:\s*(?:solicitar diagn[oó]stico|realizar diagn[oó]stico avanzado|quiero mejorar))?$/i.test(link.textContent.trim())) link.setAttribute("href", "/diagnostico");
    }
  }
  // Respaldo para las variantes de Framer al cambiar de página o de tamaño. «Quiero mejorar» abre la
  // ventana con las dos opciones (contar su idea o hacer el diagnóstico avanzado); «Solicitar
  // diagnóstico» y «Realizar diagnóstico avanzado» (botón de la tarjeta «Primero entendemos cómo
  // trabajas») van directo al cuestionario. El enlace sigue apuntando a /diagnostico (sin JS, o
  // abierto en otra pestaña con Cmd/Ctrl).
  document.addEventListener("click", event => {
    const link = event.target.closest?.("a");
    if (link && /^(?:solicitar diagn[oó]stico|realizar diagn[oó]stico avanzado|quiero mejorar)(?:\s*(?:solicitar diagn[oó]stico|realizar diagn[oó]stico avanzado|quiero mejorar))?$/i.test(link.textContent.trim())) {
      link.setAttribute("href", "/diagnostico");
      if (!event.ctrlKey && !event.metaKey && !event.shiftKey && event.button === 0) {
        event.preventDefault(); event.stopImmediatePropagation();
        if (/^quiero mejorar/i.test(link.textContent.trim())) abrirMejorar(link);
        else window.location.assign("/diagnostico");
      }
    }
  }, true);
  const scanForms = () => {
    document.querySelectorAll("form:not([data-bq-contacto]):not([data-bq-propio])").forEach(enhanceContactForm);
    anclaPie();
    enlazarDiagnostico(document);
    enlazarWebNueva(document);
  };
  // En cuanto Framer monta un formulario o una tarjeta con demo (al cargar, al cambiar de página o
  // al rehacer la página en móvil), antes de que se pinte: solo se miran los nodos recién añadidos.
  new MutationObserver((mutations) => {
    let forms = false;
    let cards = false;
    let demos = false;
    for (const mutation of mutations) {
      for (const node of mutation.addedNodes) {
        if (node.nodeType !== 1) continue;
        enlazarDiagnostico(node);
        enlazarWebNueva(node);
        if (node.tagName === "A" && /^(?:solicitar diagn[oó]stico|realizar diagn[oó]stico avanzado|quiero mejorar)(?:\s*(?:solicitar diagn[oó]stico|realizar diagn[oó]stico avanzado|quiero mejorar))?$/i.test(node.textContent.trim())) node.setAttribute("href", "/diagnostico");
        forms = forms || node.tagName === "FORM" || !!node.querySelector("form");
        cards = cards || (!!DEMO_IMG && (node.matches(DEMO_IMG) || !!node.querySelector(DEMO_IMG)));
        demos = demos || node.classList.contains("bq-demos") || !!node.querySelector(".bq-dm-video");
      }
    }
    if (forms) scanForms();
    if (cards) scanDemos();
    if (demos) {
      montarDemos();
      montarGarantia();
    }
  }).observe(document.documentElement, { childList: true, subtree: true });
  scanForms();
  scanDemos();
  montarDemos();
  montarGarantia();

  setInterval(scanTickers, 1500);
  window.addEventListener("load", scanTickers);
  // Framer reanuda sus tiras al volver a la pestaña; después se vuelve a pausar lo que no se ve.
  document.addEventListener("visibilitychange", () => setTimeout(scanTickers, 0));
  reduceMotion.addEventListener("change", scanTickers);


  // ---------------------------------------------------------------------------------------------
  // Formulario del pie como destino de «Hablemos», «Solicitar diagnóstico» y «Cuéntanos tu caso»
  // (ya no hay página de contacto): enlaces a #hablemos. Baja suave hasta el formulario de la misma
  // página; con ratón, deja el cursor en el primer campo (en el móvil no, para no abrir el teclado).
  // ---------------------------------------------------------------------------------------------
  function anclaPie() {
    const caja = document.querySelector(".framer-cc1k0w-container");
    if (caja && !caja.id) caja.id = "hablemos";
    return caja;
  }
  // Mensaje ya escrito por «Calcular mi caso completo» de las demostraciones interactivas
  // (assets-banteq/demos-interactivas/comun/ahorro.js). Se lee una sola vez y se vuelve a poner
  // durante unos segundos: Framer monta el formulario de nuevo al hidratar y lo dejaría vacío. Si
  // el visitante ya ha escrito algo, no se toca.
  let mensajePendiente;
  const rellenarMensaje = () => {
    if (mensajePendiente === undefined) {
      try {
        mensajePendiente = sessionStorage.getItem("bq-hablemos-mensaje");
        sessionStorage.removeItem("bq-hablemos-mensaje");
      } catch (e) {
        mensajePendiente = null;
      }
    }
    const texto = mensajePendiente;
    if (!texto) return;
    mensajePendiente = null;
    let vueltas = 0;
    const poner = () => {
      const caja = anclaPie();
      const area = caja && caja.querySelector('textarea[name="Message"], textarea');
      if (area && area.value.trim() && area.value !== texto) return; // ya ha escrito algo
      if (area && area.value !== texto) {
        Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, "value").set.call(area, texto);
        area.dispatchEvent(new Event("input", { bubbles: true }));
      }
      if (++vueltas < 32) setTimeout(poner, 250);
    };
    poner();
  };
  const irAlFormulario = (suave) => {
    const caja = anclaPie();
    if (!caja) return false;
    rellenarMensaje();
    caja.scrollIntoView({ behavior: suave && !reduceMotion.matches ? "smooth" : "auto", block: "start" });
    if (conRaton.matches) {
      const primero = caja.querySelector("input:not([type=hidden]):not([type=radio]):not(:disabled), textarea");
      if (primero) setTimeout(() => primero.focus({ preventScroll: true }), suave ? 650 : 0);
    }
    return true;
  };

  // ---------------------------------------------------------------------------------------------
  // Fórmula Banteq: ventana con la oferta y un formulario mínimo (empresa, web actual, cuota
  // mensual actual y WhatsApp o correo). Se abre desde los botones «Fórmula Banteq» (enlaces a #formula-banteq, en
  // la sección Desarrollo web de la home y en /desarrollo-web) o con esa dirección. Se envía a
  // /api/leads como «Fórmula Banteq». Condiciones (contenido.py → FORMULA_*, y el apartado 5 del
  // aviso legal): creación o rediseño con descuento por recomendaciones; cuota de mantenimiento con un
  // 25 % de descuento sobre la actual, hasta 50 €/mes, y nunca por debajo de 35 €/mes. Sin IVA.
  // ---------------------------------------------------------------------------------------------
  const ICONO_CERRAR = '<svg viewBox="0 0 20 20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><path d="M5 5l10 10M15 5 5 15"/></svg>';
  const ICONO_OK = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>';
  const FORMULA_HTML =
    '<div class="bq-fx-panel">' +
    `<button type="button" class="bq-fx-cerrar" aria-label="Cerrar">${ICONO_CERRAR}</button>` +
    '<div class="bq-fx-contenido">' +
    '<section class="bq-fx-oferta">' +
    '<p class="bq-fx-sello">Fórmula Banteq</p>' +
    '<h2 class="bq-fx-titulo" id="bq-fx-titulo">Tu web, nueva o renovada. <span>Desarrollo gratis con dos clientes.</span></h2>' +
    '<p class="bq-fx-intro">Creamos tu web informativa desde cero o rediseñamos la que tienes. El desarrollo te sale gratis si dos clientes nuevos contratan un servicio por recomendación tuya en los primeros 12 meses. Con uno cuesta 100 € y sin ninguno, 200 €. Cuota mínima de mantenimiento de 35 €/mes con 12 meses de permanencia. Precios sin IVA.</p>' +
    '<a href="/desarrollo-web/cuestionario" style="display:inline-block;margin-top:16px;align-self:start;border-radius:2em;background:#d5e2ff;color:#10141d;padding:10px 16px;text-decoration:none;font-weight:650">¿No tienes web? Pide tu primera web</a>' +
    '<ul class="bq-fx-cifras">' +
    '<li><strong>0 €</strong><span>con dos clientes que contraten en 12 meses</span></li>' +
    '<li><strong><small>hasta</small> 25 %</strong><span>de descuento al cambiar de proveedor</span></li>' +
    '<li><strong><small>hasta</small> 50 €</strong><span>de ahorro al mes</span></li>' +
    "</ul>" +
    '<button type="button" class="bq-fx-ir">Ya tengo web. Comparar cuotas</button>' +
    '<p class="bq-fx-intro">Desde el tercer cliente que contrate por recomendación tuya, descontamos tres meses de mantenimiento por cada uno, incluso después del primer año. Incluimos un formulario de contacto. Tiendas, reservas e integraciones se presupuestan aparte.</p>' +
    '<p class="bq-fx-letra"> <a href="/aviso-legal">Condiciones completas</a></p>' +
    "</section>" +
    '<section class="bq-fx-pedir" aria-labelledby="bq-fx-pedir-titulo">' +
    '<div class="bq-fx-formulario">' +
    '<h3 class="bq-fx-subtitulo" id="bq-fx-pedir-titulo">¿Ya tienes web?</h3>' +
    '<p class="bq-fx-nota">Compara tu cuota actual. Para tu primera web no necesitas factura previa.</p>' +
    '<form class="bq-fx-form" data-bq-propio="formula" novalidate>' +
    '<div class="bq-fx-campo"><label for="bq-fx-empresa">Empresa</label>' +
    '<input id="bq-fx-empresa" name="company" type="text" autocomplete="organization" maxlength="160" placeholder="Nombre de tu empresa"></div>' +
    '<div class="bq-fx-campo"><label for="bq-fx-web">Tu web actual</label>' +
    '<input id="bq-fx-web" name="currentWebsite" type="text" inputmode="url" autocomplete="url" autocapitalize="off" spellcheck="false" maxlength="300" placeholder="tuempresa.com"></div>' +
    '<div class="bq-fx-campo"><label for="bq-fx-cuota">¿Cuánto pagas al mes por el mantenimiento de tu web? (sin IVA)</label>' +
    '<div class="bq-fx-caja bq-fx-euros"><input id="bq-fx-cuota" name="monthlyFee" type="text" inputmode="decimal" autocomplete="off" maxlength="12" placeholder="Por ejemplo, 120"><span aria-hidden="true">€/mes</span></div>' +
    '<p class="bq-fx-ahorro" aria-live="polite"></p></div>' +
    '<div class="bq-fx-campo"><span class="bq-fx-etiqueta" id="bq-fx-metodo-etiqueta">¿Por dónde te enviamos la propuesta?</span>' +
    '<div class="bq-metodo" role="radiogroup" aria-labelledby="bq-fx-metodo-etiqueta">' +
    '<label class="bq-metodo-opcion"><input type="radio" name="ContactMethod" value="whatsapp" checked>' +
    `<span class="bq-metodo-cara">${ICONO_WHATSAPP}<span>WhatsApp</span></span><span class="bq-metodo-sello">Recomendado</span></label>` +
    '<label class="bq-metodo-opcion"><input type="radio" name="ContactMethod" value="email">' +
    `<span class="bq-metodo-cara">${ICONO_CORREO}<span>Correo electrónico</span></span></label></div></div>` +
    '<div class="bq-fx-campo" data-bq-campo="tel"><label class="bq-fx-caja bq-fx-tel">' +
    '<input name="Phone" type="tel" inputmode="tel" autocomplete="tel-national" placeholder="Número de WhatsApp" aria-label="Número de WhatsApp">' +
    `<span class="bq-prefijo"><span class="bq-prefijo-valor">+34</span>${FLECHA}<select name="PhonePrefix" aria-label="Prefijo del país"></select></span></label></div>` +
    '<div class="bq-fx-campo" data-bq-campo="email"><input name="Email" type="email" autocomplete="email" maxlength="254" placeholder="Tu correo electrónico" aria-label="Correo electrónico"></div>' +
    '<input class="bq-fx-trampa" name="website" type="text" tabindex="-1" autocomplete="off" aria-hidden="true">' +
    '<button type="submit" class="bq-fx-enviar">Quiero mi propuesta</button>' +
    '<p class="bq-fx-estado" aria-live="polite"></p>' +
    '<p class="bq-fx-legal">Usaremos estos datos solo para preparar y enviarte la propuesta. <a href="/privacidad">Política de privacidad</a></p>' +
    "</form></div>" +
    '<div class="bq-fx-hecho" hidden tabindex="-1">' +
    `<span class="bq-fx-hecho-icono">${ICONO_OK}</span>` +
    '<h3 class="bq-fx-subtitulo">Solicitud recibida</h3>' +
    '<p class="bq-fx-hecho-texto"></p>' +
    '<button type="button" class="bq-fx-enviar bq-fx-listo">Cerrar</button>' +
    "</div></section></div></div>";

  const FX_TEXTOS = {
    company: "Escribe el nombre de tu empresa.",
    web: "Escribe la dirección de tu web actual.",
    webMal: "Revisa la dirección: por ejemplo, tuempresa.com.",
    cuota: "Indica cuánto pagas al mes, aunque sea aproximado.",
    cuotaMal: "Escribe el importe en euros, por ejemplo 120.",
  };
  // «120», «120,50», «1.200», «1.200,50 €» → número (o NaN).
  const leerEuros = (texto) => {
    let v = String(texto || "").replace(/[\s€]/g, "").replace(/(eur(os)?|\/mes|al?mes)$/i, "");
    if (!v) return NaN;
    if (v.includes(",") && v.includes(".")) v = v.replace(/\./g, "").replace(",", ".");
    else if (v.includes(",")) v = v.replace(",", ".");
    else if (/^\d{1,3}(\.\d{3})+$/.test(v)) v = v.replace(/\./g, "");
    return /^\d+(\.\d{1,2})?$/.test(v) ? Number(v) : NaN;
  };
  // «tuempresa.com», «www.tuempresa.com/inicio» o con https:// → «https://…» (o "" si no parece una web).
  const leerWeb = (texto) => {
    let v = String(texto || "").trim().replace(/\s+/g, "");
    if (!v) return "";
    if (!/^https?:\/\//i.test(v)) v = "https://" + v.replace(/^\/+/, "");
    try {
      const u = new URL(v);
      return /^[a-z0-9-]+(\.[a-z0-9-]+)*\.[a-z]{2,}$/i.test(u.hostname) ? u.href : "";
    } catch {
      return "";
    }
  };
  const euros = (n) => {
    const r = Math.round(n * 100) / 100;
    return new Intl.NumberFormat("es-ES", { minimumFractionDigits: r % 1 ? 2 : 0, maximumFractionDigits: 2 }).format(r);
  };
  // Descuento de la Fórmula: el menor de 25 % de la cuota actual, 50 €/mes y lo que pase de 35 €/mes.
  const FX_DESCUENTO = 0.25;
  const FX_AHORRO_MAX = 50;
  const FX_CUOTA_MIN = 35;
  const cuotaFormula = (actual) => {
    const rebaja = Math.max(0, Math.min(actual * FX_DESCUENTO, FX_AHORRO_MAX, actual - FX_CUOTA_MIN));
    return { nueva: Math.max(actual - rebaja, FX_CUOTA_MIN), rebaja };
  };

  let formula = null; // { dialog, form, … } una vez montada
  let formulaOrigen = null; // botón que la abrió (vuelve ahí el foco al cerrar)

  const montarFormula = () => {
    if (formula) return formula;
    const dialog = document.createElement("dialog");
    dialog.className = "bq-fx";
    dialog.setAttribute("aria-labelledby", "bq-fx-titulo");
    dialog.innerHTML = FORMULA_HTML;
    document.body.appendChild(dialog);
    const form = dialog.querySelector("form");
    const select = form.querySelector('select[name="PhonePrefix"]');
    for (const item of PREFIJOS.split(",")) {
      const [country, code] = item.split("|");
      select.add(new Option(`${country} (+${code})`, code, code === "34", code === "34"));
    }
    const cuota = form.querySelector('[name="monthlyFee"]');
    const ahorro = form.querySelector(".bq-fx-ahorro");
    const hecho = dialog.querySelector(".bq-fx-hecho");
    const caja = dialog.querySelector(".bq-fx-formulario");
    const sync = () => {
      const whatsapp = (form.querySelector('input[name="ContactMethod"]:checked') || {}).value !== "email";
      form.dataset.bqMetodo = whatsapp ? "whatsapp" : "email";
      form.querySelector(".bq-prefijo-valor").textContent = `+${select.value}`;
    };
    // Cuota orientativa con Banteq según lo que paga hoy (se confirma al revisar su mantenimiento).
    const calcular = () => {
      const n = leerEuros(cuota.value);
      ahorro.dataset.tipo = "";
      if (!cuota.value.trim() || !(n > 0)) ahorro.textContent = "";
      else {
        const { nueva, rebaja } = cuotaFormula(n);
        if (rebaja > 0) {
          if (rebaja >= FX_AHORRO_MAX) ahorro.dataset.tipo = "max";
          ahorro.innerHTML = `Con ${euros(n)} €/mes, tu cuota con Banteq sería de <b>${euros(nueva)} €/mes</b>: ${euros(rebaja)} € menos al mes. Te la confirmamos al revisar tu mantenimiento actual.`;
        } else ahorro.textContent = `La cuota mínima de mantenimiento con Banteq es de ${FX_CUOTA_MIN} €/mes, así que con ${euros(n)} €/mes no habría descuento.`;
      }
    };
    form.addEventListener("change", sync);
    cuota.addEventListener("input", calcular);
    form.addEventListener("input", (event) => {
      if (event.target.matches && event.target.matches("[aria-invalid]")) fxDesmarcar(event.target);
    });
    form.querySelector(".bq-metodo").addEventListener("change", () => {
      for (const input of form.querySelectorAll("[aria-invalid]")) fxDesmarcar(input);
    });
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      enviarFormula();
    });
    dialog.querySelector(".bq-fx-cerrar").addEventListener("click", () => cerrarFormula());
    dialog.querySelector(".bq-fx-listo").addEventListener("click", () => cerrarFormula());
    // Móvil: la oferta va primero y el formulario debajo; este botón baja hasta él.
    dialog.querySelector(".bq-fx-ir").addEventListener("click", () => {
      dialog.querySelector(".bq-fx-pedir").scrollIntoView({ behavior: reduceMotion.matches ? "auto" : "smooth", block: "start" });
    });
    // Clic fuera del panel (en el fondo oscurecido) = cerrar. Esc lo gestiona el navegador.
    dialog.addEventListener("click", (event) => {
      if (event.target === dialog) cerrarFormula();
    });
    dialog.addEventListener("cancel", (event) => {
      event.preventDefault();
      cerrarFormula();
    });
    dialog.addEventListener("close", () => {
      document.documentElement.classList.remove("bq-fx-abierta");
      if (location.hash === "#formula-banteq") history.replaceState(history.state, "", location.pathname + location.search);
      if (formulaOrigen && formulaOrigen.isConnected) formulaOrigen.focus({ preventScroll: true });
      formulaOrigen = null;
    });
    sync();
    formula = { dialog, form, ahorro, hecho, caja, enviando: false, enviado: "", inicio: 0 };
    return formula;
  };

  const abrirFormula = (origen) => {
    const f = montarFormula();
    if (f.dialog.open) return;
    formulaOrigen = origen || null;
    if (!f.inicio) f.inicio = Date.now();
    f.dialog.classList.remove("bq-fx-cerrando");
    document.documentElement.classList.add("bq-fx-abierta");
    f.dialog.showModal();
    // El foco va al panel (no a un campo: en el móvil abriría el teclado tapando la oferta).
    f.dialog.querySelector(".bq-fx-contenido").scrollTop = 0;
    f.dialog.querySelector(".bq-fx-cerrar").focus({ preventScroll: true });
  };
  const cerrarFormula = () => {
    if (!formula || !formula.dialog.open) return;
    const { dialog } = formula;
    if (reduceMotion.matches) return dialog.close();
    dialog.classList.add("bq-fx-cerrando");
    setTimeout(() => {
      dialog.classList.remove("bq-fx-cerrando");
      dialog.close();
    }, 180);
  };

  // Una id por ventana: las dos tienen campos «Phone» y «Email».
  const fxErrorId = (input) => `bq-${input.closest(".bq-qm") ? "qm" : "fx"}-error-${input.name}`;
  const fxError = (input, crear) => {
    const campo = input.closest(".bq-fx-campo");
    let error = campo && campo.querySelector(".bq-error");
    if (error || !crear || !campo) return error;
    error = document.createElement("p");
    error.className = "bq-error";
    error.id = fxErrorId(input);
    error.setAttribute("role", "alert");
    campo.appendChild(error);
    return error;
  };
  const fxMarcar = (input, texto) => {
    fxError(input, true).textContent = texto;
    input.setAttribute("aria-invalid", "true");
    input.setAttribute("aria-describedby", fxErrorId(input));
  };
  const fxDesmarcar = (input) => {
    const error = fxError(input, false);
    if (error) error.remove();
    input.removeAttribute("aria-invalid");
    input.removeAttribute("aria-describedby");
  };
  const fxEstado = (tipo, texto) => {
    const estado = formula.form.querySelector(".bq-fx-estado");
    estado.dataset.tipo = tipo;
    estado.textContent = texto;
  };

  const enviarFormula = () => {
    const f = formula;
    const { form } = f;
    if (f.enviando) return;
    for (const input of form.querySelectorAll("[aria-invalid]")) fxDesmarcar(input);
    const errores = [];
    const company = form.querySelector('[name="company"]');
    const cuota = form.querySelector('[name="monthlyFee"]');
    const tel = form.querySelector('[name="Phone"]');
    const email = form.querySelector('[name="Email"]');
    const prefijo = form.querySelector('[name="PhonePrefix"]').value || "34";
    const whatsapp = form.dataset.bqMetodo !== "email";
    if (!company.value.trim()) errores.push([company, FX_TEXTOS.company]);
    const webInput = form.querySelector('[name="currentWebsite"]');
    const web = leerWeb(webInput.value);
    if (!webInput.value.trim()) errores.push([webInput, FX_TEXTOS.web]);
    else if (!web) errores.push([webInput, FX_TEXTOS.webMal]);
    const importe = leerEuros(cuota.value);
    if (!cuota.value.trim()) errores.push([cuota, FX_TEXTOS.cuota]);
    else if (!(importe > 0) || importe > 100000) errores.push([cuota, FX_TEXTOS.cuotaMal]);
    let cifras = "";
    if (whatsapp) {
      cifras = tel.value.replace(/\D/g, "");
      if (prefijo !== "39") cifras = cifras.replace(/^0+/, "");
      if (!cifras) errores.push([tel, TEXTOS.Phone]);
      else if (prefijo === "34" && !/^[6-9]\d{8}$/.test(cifras)) errores.push([tel, TEXTOS.PhoneMal34]);
      else if (cifras.length < 6 || cifras.length + prefijo.length > 15) errores.push([tel, TEXTOS.PhoneMal]);
    } else {
      const valor = email.value.trim();
      if (!valor) errores.push([email, TEXTOS.Email]);
      else if (!/^[^\s@]+@[^\s@.]+(\.[^\s@.]+)*\.[a-z]{2,}$/i.test(valor)) errores.push([email, TEXTOS.EmailMal]);
    }
    if (errores.length) {
      for (const [input, texto] of errores) fxMarcar(input, texto);
      errores[0][0].focus();
      fxEstado("error", errores.length > 1 ? "Revisa los campos marcados." : "Revisa el campo marcado.");
      return;
    }
    const payload = {
      formType: "Fórmula Banteq",
      origin: window.location.pathname,
      company: company.value.trim(),
      currentWebsite: web,
      monthlyFee: importe,
      contactPreference: whatsapp ? "WhatsApp" : "Correo electrónico",
      phone: whatsapp ? `+${prefijo}${cifras}` : "",
      email: whatsapp ? "" : email.value.trim(),
    };
    const clave = JSON.stringify(payload);
    const destino = whatsapp ? `por WhatsApp al ${payload.phone}` : `a ${payload.email}`;
    const terminar = (confirmacion) => {
      f.caja.hidden = true;
      f.hecho.hidden = false;
      f.hecho.querySelector(".bq-fx-hecho-texto").textContent =
        `Te responderemos en menos de 48 h ${destino} con la propuesta de tu web remodelada y la oferta de mantenimiento.` +
        (confirmacion ? " Te hemos enviado una confirmación a tu correo." : "");
      f.hecho.focus({ preventScroll: true });
    };
    // La misma solicitud ya llegó: no se envía otra vez.
    if (f.enviado === clave) return terminar(false);
    Object.assign(payload, contextoSolicitud());
    payload.elapsedMs = Date.now() - f.inicio;
    payload.hp = form.querySelector('[name="website"]').value;
    f.enviando = true;
    form.dataset.bqEnviando = "1";
    fxEstado("enviando", "Enviando tu solicitud…");
    const guarda = setTimeout(() => {
      if (!f.enviando) return;
      f.enviando = false;
      delete form.dataset.bqEnviando;
      fxEstado("error", "No hemos podido confirmar el envío. Inténtalo de nuevo.");
    }, 30000);
    nativeFetch("/api/leads", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(payload) })
      .then(async (res) => {
        let data = {};
        try {
          data = await res.json();
        } catch {}
        return { res, data };
      })
      .then(
        ({ res, data }) => {
          clearTimeout(guarda);
          f.enviando = false;
          delete form.dataset.bqEnviando;
          if (res.ok && data.ok) {
            f.enviado = clave;
            fxEstado("ok", "");
            return terminar(Boolean(data.confirmation));
          }
          const campos = { company: "company", currentWebsite: "currentWebsite", monthlyFee: "monthlyFee", phone: "Phone", email: "Email" };
          for (const [k, texto] of Object.entries(data.fields || {})) {
            const input = campos[k] && form.querySelector(`[name="${campos[k]}"]`);
            if (input) fxMarcar(input, texto);
          }
          fxEstado("error", data.code === "validation" || data.code === "rate_limit"
            ? data.error
            : "No hemos podido enviar tu solicitud. Inténtalo de nuevo en unos minutos.");
        },
        () => {
          clearTimeout(guarda);
          f.enviando = false;
          delete form.dataset.bqEnviando;
          fxEstado("error", "No hemos podido enviar tu solicitud. Revisa tu conexión e inténtalo de nuevo.");
        },
      );
  };

  // ---------------------------------------------------------------------------------------------
  // «Quiero mejorar» (rehecha a petición de Pol el 2026-11-25): ventana con dos opciones según el
  // tamaño del negocio. Arriba, negocios que facturan menos de 1 M€: diagnóstico inicial totalmente
  // gratuito; cuentan qué quieren mejorar (o, si no lo tienen claro, a qué se dedica su negocio) y
  // dejan nombre, empresa y WhatsApp o correo (/api/leads, «Diagnóstico inicial gratuito»). Al
  // enviarlo, segundo paso en la misma ventana: reservar una videollamada con Pol en los tres
  // próximos días hábiles (calendario de las demostraciones, /api/reservas) o «Prefiero no hacer
  // videollamada» (Pol les envía el diagnóstico por escrito con mejoras y precio). Debajo, empresas
  // de más de 1 M€: diagnóstico avanzado (de pago), que lleva al cuestionario de /diagnostico. Se
  // abre desde los botones «Quiero mejorar» (home) o con …#quiero-mejorar. Armazón de la Fórmula.
  // ---------------------------------------------------------------------------------------------
  const ICONO_PUNTO = '<svg viewBox="0 0 16 16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="m3.5 8.5 3 3 6-7"/></svg>';
  const MEJORAR_HTML =
    '<div class="bq-fx-panel">' +
    `<button type="button" class="bq-fx-cerrar" aria-label="Cerrar">${ICONO_CERRAR}</button>` +
    '<div class="bq-fx-contenido">' +
    '<section class="bq-qm-idea" aria-labelledby="bq-qm-titulo">' +
    '<div class="bq-qm-idea-cabeza"><p class="bq-fx-sello">Diagnóstico gratuito</p><p class="bq-qm-pago">Facturación de menos de 1 millón de euros</p></div>' +
    '<h2 class="bq-qm-titulo" id="bq-qm-titulo">¿Tu negocio factura menos de 1 millón de euros al año?</h2>' +
    '<p class="bq-qm-intro">Te hacemos el diagnóstico totalmente gratis. Cuéntanos qué quieres mejorar, automatizar o desarrollar. Si no lo tienes claro, simplemente explícanos de qué se trata tu negocio y haremos el diagnóstico.</p>' +
    // Móvil: el diagnóstico avanzado queda lejos, abajo; este enlace baja hasta él.
    '<button type="button" class="bq-qm-saltar">¿Facturáis más de 1 millón de euros? <span>Ver el diagnóstico avanzado</span></button>' +
    '<div class="bq-qm-formulario">' +
    '<form class="bq-fx-form bq-qm-form" data-bq-propio="idea" novalidate>' +
    '<div class="bq-fx-campo"><label class="bq-qm-oculto" for="bq-qm-mensaje">Qué quieres mejorar o a qué se dedica tu negocio</label>' +
    '<textarea id="bq-qm-mensaje" name="Message" rows="4" maxlength="5000" placeholder="Qué quieres mejorar o automatizar… o, si no lo tienes claro, a qué se dedica tu negocio."></textarea></div>' +
    '<div class="bq-qm-fila">' +
    '<div class="bq-fx-campo"><label for="bq-qm-nombre">Nombre</label>' +
    '<input id="bq-qm-nombre" name="Name" type="text" autocomplete="name" maxlength="120" placeholder="Tu nombre"></div>' +
    '<div class="bq-fx-campo"><label for="bq-qm-empresa">Empresa</label>' +
    '<input id="bq-qm-empresa" name="Company" type="text" autocomplete="organization" maxlength="160" placeholder="Tu empresa"></div>' +
    "</div>" +
    '<div class="bq-fx-campo"><span class="bq-fx-etiqueta" id="bq-qm-metodo-etiqueta">¿Cómo prefieres que te contactemos?</span>' +
    '<div class="bq-metodo" role="radiogroup" aria-labelledby="bq-qm-metodo-etiqueta">' +
    '<label class="bq-metodo-opcion"><input type="radio" name="ContactMethod" value="whatsapp" checked>' +
    `<span class="bq-metodo-cara">${ICONO_WHATSAPP}<span>WhatsApp</span></span></label>` +
    '<label class="bq-metodo-opcion"><input type="radio" name="ContactMethod" value="email">' +
    `<span class="bq-metodo-cara">${ICONO_CORREO}<span>Correo electrónico</span></span></label></div></div>` +
    '<div class="bq-fx-campo" data-bq-campo="tel"><label class="bq-fx-caja bq-fx-tel">' +
    '<input name="Phone" type="tel" inputmode="tel" autocomplete="tel-national" placeholder="Número de WhatsApp" aria-label="Número de WhatsApp">' +
    `<span class="bq-prefijo"><span class="bq-prefijo-valor">+34</span>${FLECHA}<select name="PhonePrefix" aria-label="Prefijo del país"></select></span></label></div>` +
    '<div class="bq-fx-campo" data-bq-campo="email"><input name="Email" type="email" autocomplete="email" maxlength="254" placeholder="Tu correo electrónico" aria-label="Correo electrónico"></div>' +
    '<input class="bq-fx-trampa" name="website" type="text" tabindex="-1" autocomplete="off" aria-hidden="true">' +
    '<button type="submit" class="bq-fx-enviar">Pedir mi diagnóstico gratuito</button>' +
    '<p class="bq-fx-estado" aria-live="polite"></p>' +
    '<p class="bq-fx-legal">Usaremos estos datos solo para responderte. <a href="/privacidad">Política de privacidad</a></p>' +
    "</form></div>" +
    // Segundo paso (pasoCita): lo rellena el JavaScript en el idioma de la página.
    '<div class="bq-fx-hecho bq-qm-hecho" hidden tabindex="-1">' +
    `<span class="bq-fx-hecho-icono">${ICONO_OK}</span>` +
    '<h3 class="bq-fx-subtitulo"></h3>' +
    '<p class="bq-fx-hecho-texto"></p>' +
    '<div class="bq-qm-cita"></div>' +
    "</div>" +
    "</section>" +
    '<div class="bq-qm-o" aria-hidden="true"><span>o bien</span></div>' +
    '<section class="bq-qm-diag" aria-labelledby="bq-qm-diag-titulo">' +
    '<div class="bq-qm-diag-cabeza"><p class="bq-fx-sello">Diagnóstico avanzado</p><p class="bq-qm-pago">Servicio de pago</p></div>' +
    '<h3 class="bq-qm-diag-titulo" id="bq-qm-diag-titulo">¿Tu empresa factura más de 1 millón de euros?</h3>' +
    '<p class="bq-qm-diag-texto">Las empresas con una estructura más grande y consolidada necesitan un análisis a fondo. Con el diagnóstico avanzado analizamos cómo trabajáis, detectamos los procesos que podéis automatizar y preparamos propuestas de mejora adaptadas a vuestra empresa.</p>' +
    '<ul class="bq-qm-puntos">' +
    `<li>${ICONO_PUNTO}<span><b>Avanzado y personalizado:</b> se adapta a tu empresa y a tu forma de trabajar.</span></li>` +
    `<li>${ICONO_PUNTO}<span><b>Analizamos tus procesos</b> y las herramientas que usáis.</span></li>` +
    `<li>${ICONO_PUNTO}<span><b>Identificamos oportunidades concretas</b> de automatización.</span></li>` +
    `<li>${ICONO_PUNTO}<span><b>Preparamos un mapa conceptual</b> de cómo funciona tu negocio.</span></li>` +
    `<li>${ICONO_PUNTO}<span><b>Revisamos tus respuestas</b> y te contactamos para presentarte el diagnóstico y las oportunidades detectadas.</span></li>` +
    "</ul>" +
    '<p class="bq-qm-lema">Para estructuras grandes, analizamos tu organización a fondo y encontramos las oportunidades.</p>' +
    '<a class="bq-qm-diag-boton" href="/diagnostico"><span>Realizar diagnóstico avanzado</span><span class="bq-qm-flecha" aria-hidden="true"></span></a>' +
    '<p class="bq-qm-precio">El diagnóstico avanzado es un servicio de pago. Responder el cuestionario no supone contratarlo: cuando te presentemos el diagnóstico te explicaremos los honorarios y las condiciones de entrega.</p>' +
    "</section></div></div>";

  // Textos del segundo paso y del calendario, en el idioma de la página (no pasan por la capa de
  // traducción: llevan datos dentro). Las claves «cal.*» y «fecha.hora» son las del calendario de las
  // demostraciones (assets-banteq/demos-interactivas/comun/calendario.js).
  const QM_TEXTOS = {
    es: {
      titulo: "Hemos recibido tu solicitud", gracias: "Gracias, {nombre}. Ahora elige cómo quieres que te presentemos tu diagnóstico gratuito.",
      confirmacion: "Te hemos enviado una confirmación a tu correo.",
      citaTitulo: "¿Te lo explico en una videollamada?",
      citaTexto: "Elige un hueco de 30 minutos en los próximos 3 días hábiles. Te explicaré qué haríamos en tu negocio y cuánto costaría, para que en una sola llamada sepas si te interesa.",
      email: "Tu correo, para enviarte la confirmación y el enlace", reservar: "Reservar videollamada", sin: "Prefiero no hacer videollamada",
      sinNota: "Sin videollamada, te enviaremos el diagnóstico por escrito con lo que puedes mejorar y a qué precio.",
      elegido: "Has elegido: {fecha}", faltaHora: "Elige primero un día y una hora.", emailMal: "Revisa el correo: por ejemplo, nombre@empresa.com.",
      reservando: "Reservando…", enviando: "Enviando…", error: "No hemos podido completarlo. Inténtalo de nuevo en unos minutos.",
      okCita: "Videollamada reservada para el {fecha}. Te hemos enviado la confirmación a {email} y una hora antes te llegará un recordatorio.",
      okSin: "De acuerdo. Te enviaremos el diagnóstico por escrito, con lo que puedes mejorar y a qué precio, {destino}.",
      porWhatsapp: "por WhatsApp al {tel}", porCorreo: "a {email}",
      "cal.dias": "Elige un día", "cal.horas": "Elige una hora", "cal.manana": "Mañana", "cal.tarde": "Tarde", "cal.libres": "{n} libres", "cal.ocupado": "ocupado",
      "cal.cargando": "Cargando los huecos libres…", "cal.error": "No hemos podido cargar los huecos. Vuelve a intentarlo en unos minutos.", "cal.reintentar": "Reintentar",
      "cal.inactivo": "La reserva en línea no está disponible ahora mismo: te escribiremos para proponerte hora.", "cal.zona": "Hora peninsular española · llamadas de 30 minutos",
      "fecha.hora": "{fecha} a las {hora}",
    },
    ca: {
      titulo: "Hem rebut la teva sol·licitud", gracias: "Gràcies, {nombre}. Ara tria com vols que et presentem el teu diagnòstic gratuït.",
      confirmacion: "T'hem enviat una confirmació al teu correu.",
      citaTitulo: "T'ho explico en una videotrucada?",
      citaTexto: "Tria una hora de 30 minuts en els propers 3 dies feiners. T'explicaré què faríem al teu negoci i quant costaria, perquè en una sola trucada sàpigues si t'interessa.",
      email: "El teu correu, per enviar-te la confirmació i l'enllaç", reservar: "Reservar videotrucada", sin: "Prefereixo no fer videotrucada",
      sinNota: "Sense videotrucada, t'enviarem el diagnòstic per escrit amb el que pots millorar i a quin preu.",
      elegido: "Has triat: {fecha}", faltaHora: "Tria primer un dia i una hora.", emailMal: "Revisa el correu: per exemple, nom@empresa.com.",
      reservando: "Reservant…", enviando: "Enviant…", error: "No ho hem pogut completar. Torna-ho a provar d'aquí a uns minuts.",
      okCita: "Videotrucada reservada per al {fecha}. T'hem enviat la confirmació a {email} i una hora abans et rebràs un recordatori.",
      okSin: "D'acord. T'enviarem el diagnòstic per escrit, amb el que pots millorar i a quin preu, {destino}.",
      porWhatsapp: "per WhatsApp al {tel}", porCorreo: "a {email}",
      "cal.dias": "Tria un dia", "cal.horas": "Tria una hora", "cal.manana": "Matí", "cal.tarde": "Tarda", "cal.libres": "{n} lliures", "cal.ocupado": "ocupat",
      "cal.cargando": "Carregant les hores lliures…", "cal.error": "No hem pogut carregar les hores. Torna-ho a provar d'aquí a uns minuts.", "cal.reintentar": "Tornar-ho a provar",
      "cal.inactivo": "La reserva en línia no està disponible ara mateix: t'escriurem per proposar-te hora.", "cal.zona": "Hora peninsular espanyola · trucades de 30 minuts",
      "fecha.hora": "{fecha} a les {hora}",
    },
    en: {
      titulo: "We've received your request", gracias: "Thank you, {nombre}. Now choose how you'd like us to present your free diagnostic.",
      confirmacion: "We've sent a confirmation to your email.",
      citaTitulo: "Shall I walk you through it on a video call?",
      citaTexto: "Pick a 30-minute slot in the next 3 working days. I'll explain what we would do in your business and what it would cost, so you'll know after a single call whether it's for you.",
      email: "Your email, so we can send you the confirmation and the link", reservar: "Book video call", sin: "I'd rather not have a video call",
      sinNota: "Without a video call, we'll send you the diagnostic in writing with what you can improve and at what price.",
      elegido: "You've chosen: {fecha}", faltaHora: "Choose a day and time first.", emailMal: "Check the email: for example, name@company.com.",
      reservando: "Booking…", enviando: "Sending…", error: "We couldn't complete it. Please try again in a few minutes.",
      okCita: "Video call booked for {fecha}. We've sent the confirmation to {email} and you'll get a reminder one hour before.",
      okSin: "All right. We'll send you the diagnostic in writing, with what you can improve and at what price, {destino}.",
      porWhatsapp: "via WhatsApp to {tel}", porCorreo: "to {email}",
      "cal.dias": "Choose a day", "cal.horas": "Choose a time", "cal.manana": "Morning", "cal.tarde": "Afternoon", "cal.libres": "{n} free", "cal.ocupado": "taken",
      "cal.cargando": "Loading free slots…", "cal.error": "We couldn't load the free slots. Please try again in a few minutes.", "cal.reintentar": "Try again",
      "cal.inactivo": "Online booking isn't available right now: we'll write to you to suggest a time.", "cal.zona": "Spanish mainland time · 30-minute calls",
      "fecha.hora": "{fecha} at {hora}",
    },
  };
  const qmIdioma = () => (["ca", "en"].includes(document.documentElement.lang) ? document.documentElement.lang : "es");
  const qmT = (clave, vars = {}) => String(QM_TEXTOS[qmIdioma()][clave] ?? clave).replace(/\{(\w+)\}/g, (m, k) => (k in vars ? String(vars[k]) : m));
  const qmEsc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
  const QM_EMAIL = /^[^\s@]+@[^\s@.]+(\.[^\s@.]+)*\.[a-z]{2,}$/i;

  // Segundo paso tras enviar: calendario para la videollamada o recibir el diagnóstico por escrito.
  const pasoCita = (m, solicitud, confirmacion) => {
    const h = m.hecho;
    h.querySelector(".bq-fx-subtitulo").textContent = qmT("titulo");
    h.querySelector(".bq-fx-hecho-texto").textContent = `${qmT("gracias", { nombre: solicitud.name })}${confirmacion ? ` ${qmT("confirmacion")}` : ""}`;
    const cita = h.querySelector(".bq-qm-cita");
    cita.hidden = false;
    cita.innerHTML =
      `<h4 class="bq-qm-cita-titulo">${qmEsc(qmT("citaTitulo"))}</h4><p class="bq-qm-cita-texto">${qmEsc(qmT("citaTexto"))}</p>` +
      '<div class="bq-qm-cal"></div>' +
      (solicitud.email ? "" : `<div class="bq-fx-campo bq-qm-cita-email"><label for="bq-qm-cita-email">${qmEsc(qmT("email"))}</label><input id="bq-qm-cita-email" type="email" autocomplete="email" inputmode="email" maxlength="254"></div>`) +
      '<p class="bq-qm-elegido" aria-live="polite"></p>' +
      `<div class="bq-qm-cita-acciones"><button type="button" class="bq-fx-enviar bq-qm-reservar">${qmEsc(qmT("reservar"))}</button>` +
      `<button type="button" class="bq-qm-sin">${qmEsc(qmT("sin"))}</button></div>` +
      `<p class="bq-qm-sin-nota">${qmEsc(qmT("sinNota"))}</p><p class="bq-fx-estado bq-qm-cita-estado" aria-live="polite"></p>`;
    const estado = cita.querySelector(".bq-qm-cita-estado");
    const elegido = cita.querySelector(".bq-qm-elegido");
    const reservar = cita.querySelector(".bq-qm-reservar");
    const sin = cita.querySelector(".bq-qm-sin");
    const aviso = (tipo, texto) => {
      estado.dataset.tipo = tipo;
      estado.textContent = texto;
    };
    const acabar = (texto) => {
      cita.innerHTML = `<p class="bq-qm-final" tabindex="-1">${qmEsc(texto)}</p>`;
      cita.querySelector(".bq-qm-final").focus({ preventScroll: true });
    };
    let calendario = null;
    import("/demos/comun/calendario.js")
      .then(({ montarCalendario }) => {
        calendario = montarCalendario(cita.querySelector(".bq-qm-cal"), {
          t: qmT, idioma: qmIdioma(),
          alElegir: (s) => { elegido.textContent = s ? qmT("elegido", { fecha: s.etiqueta }) : ""; },
        });
      })
      .catch(() => { cita.querySelector(".bq-qm-cal").textContent = qmT("cal.error"); });
    const comun = () => ({
      nombre: solicitud.name, empresa: solicitud.company, telefono: solicitud.phone, mensaje: solicitud.message,
      idioma: qmIdioma(), origen: "quiero-mejorar", elapsedMs: Date.now() - m.inicio, hp: "", ...contextoSolicitud(),
    });
    let ocupado = false;
    const pedir = (cuerpo, boton, enCurso) => {
      ocupado = true;
      reservar.disabled = sin.disabled = true;
      const texto = boton.textContent;
      boton.textContent = enCurso;
      aviso("enviando", "");
      return nativeFetch("/api/reservas", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(cuerpo) })
        .then(async (res) => ({ res, data: await res.json().catch(() => ({})) }))
        .catch(() => ({ res: { ok: false }, data: {} }))
        .finally(() => {
          ocupado = false;
          reservar.disabled = sin.disabled = false;
          boton.textContent = texto;
        });
    };
    reservar.addEventListener("click", async () => {
      if (ocupado) return;
      const s = calendario && calendario.seleccion();
      if (!s) return aviso("error", qmT("faltaHora"));
      const campoEmail = cita.querySelector("#bq-qm-cita-email");
      const email = solicitud.email || (campoEmail ? campoEmail.value.trim() : "");
      if (!QM_EMAIL.test(email)) {
        if (campoEmail) campoEmail.focus();
        return aviso("error", qmT("emailMal"));
      }
      const { res, data } = await pedir({ ...comun(), email, inicio: s.inicio }, reservar, qmT("reservando"));
      if (res.ok && data.ok) return acabar(qmT("okCita", { fecha: s.etiqueta, email }));
      aviso("error", (data.fields && Object.values(data.fields)[0]) || data.error || qmT("error"));
      if (data.code === "ocupado" || data.code === "hueco") calendario.recargar();
    });
    sin.addEventListener("click", async () => {
      if (ocupado) return;
      const email = solicitud.email || "";
      const { res, data } = await pedir({ ...comun(), email, accion: "sin-videollamada" }, sin, qmT("enviando"));
      if (!(res.ok && data.ok)) return aviso("error", data.error || qmT("error"));
      acabar(qmT("okSin", { destino: email ? qmT("porCorreo", { email }) : qmT("porWhatsapp", { tel: solicitud.phone }) }));
    });
  };

  let mejorar = null; // { dialog, form, … } una vez montada
  let mejorarOrigen = null; // botón que la abrió (vuelve ahí el foco al cerrar)

  const montarMejorar = () => {
    if (mejorar) return mejorar;
    const dialog = document.createElement("dialog");
    dialog.className = "bq-fx bq-qm";
    dialog.setAttribute("aria-labelledby", "bq-qm-titulo");
    dialog.innerHTML = MEJORAR_HTML;
    document.body.appendChild(dialog);
    const form = dialog.querySelector("form");
    const select = form.querySelector('select[name="PhonePrefix"]');
    for (const item of PREFIJOS.split(",")) {
      const [country, code] = item.split("|");
      select.add(new Option(`${country} (+${code})`, code, code === "34", code === "34"));
    }
    const sync = () => {
      const whatsapp = (form.querySelector('input[name="ContactMethod"]:checked') || {}).value !== "email";
      form.dataset.bqMetodo = whatsapp ? "whatsapp" : "email";
      form.querySelector(".bq-prefijo-valor").textContent = `+${select.value}`;
    };
    form.addEventListener("change", sync);
    form.addEventListener("input", (event) => {
      if (event.target.matches && event.target.matches("[aria-invalid]")) fxDesmarcar(event.target);
    });
    form.querySelector(".bq-metodo").addEventListener("change", () => {
      for (const input of form.querySelectorAll('[name="Phone"], [name="Email"]')) fxDesmarcar(input);
    });
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      enviarMejorar();
    });
    dialog.querySelector(".bq-fx-cerrar").addEventListener("click", () => cerrarMejorar());
    dialog.querySelector(".bq-qm-saltar").addEventListener("click", () => {
      dialog.querySelector(".bq-qm-diag").scrollIntoView({ behavior: reduceMotion.matches ? "auto" : "smooth", block: "start" });
    });
    // Clic fuera del panel (en el fondo oscurecido) = cerrar. Esc lo gestiona el navegador.
    dialog.addEventListener("click", (event) => {
      if (event.target === dialog) cerrarMejorar();
    });
    dialog.addEventListener("cancel", (event) => {
      event.preventDefault();
      cerrarMejorar();
    });
    dialog.addEventListener("close", () => {
      document.documentElement.classList.remove("bq-fx-abierta");
      if (location.hash === "#quiero-mejorar") history.replaceState(history.state, "", location.pathname + location.search);
      if (mejorarOrigen && mejorarOrigen.isConnected) mejorarOrigen.focus({ preventScroll: true });
      mejorarOrigen = null;
    });
    sync();
    mejorar = {
      dialog,
      form,
      caja: dialog.querySelector(".bq-qm-formulario"),
      hecho: dialog.querySelector(".bq-qm-hecho"),
      enviando: false,
      enviado: "",
      inicio: 0,
    };
    return mejorar;
  };

  const abrirMejorar = (origen) => {
    const m = montarMejorar();
    if (m.dialog.open) return;
    mejorarOrigen = origen || null;
    if (!m.inicio) m.inicio = Date.now();
    m.dialog.classList.remove("bq-fx-cerrando");
    document.documentElement.classList.add("bq-fx-abierta");
    m.dialog.showModal();
    m.dialog.querySelector(".bq-fx-contenido").scrollTop = 0;
    // Con ratón, el cursor ya en el texto; en el móvil no (el teclado taparía la ventana).
    if (conRaton.matches && !m.enviado) m.form.querySelector("textarea").focus({ preventScroll: true });
    else m.dialog.querySelector(".bq-fx-cerrar").focus({ preventScroll: true });
  };
  const cerrarMejorar = () => {
    if (!mejorar || !mejorar.dialog.open) return;
    const { dialog } = mejorar;
    if (reduceMotion.matches) return dialog.close();
    dialog.classList.add("bq-fx-cerrando");
    setTimeout(() => {
      dialog.classList.remove("bq-fx-cerrando");
      dialog.close();
    }, 180);
  };
  const qmEstado = (tipo, texto) => {
    const estado = mejorar.form.querySelector(".bq-fx-estado");
    estado.dataset.tipo = tipo;
    estado.textContent = texto;
  };

  const enviarMejorar = () => {
    const m = mejorar;
    const { form } = m;
    if (m.enviando) return;
    for (const input of form.querySelectorAll("[aria-invalid]")) fxDesmarcar(input);
    const errores = [];
    const mensaje = form.querySelector('[name="Message"]');
    const nombre = form.querySelector('[name="Name"]');
    const empresa = form.querySelector('[name="Company"]');
    const tel = form.querySelector('[name="Phone"]');
    const email = form.querySelector('[name="Email"]');
    const prefijo = form.querySelector('[name="PhonePrefix"]').value || "34";
    const whatsapp = form.dataset.bqMetodo !== "email";
    if (!mensaje.value.trim()) errores.push([mensaje, "Cuéntanos qué quieres mejorar o a qué se dedica tu negocio."]);
    if (!nombre.value.trim()) errores.push([nombre, TEXTOS.Name]);
    if (!empresa.value.trim()) errores.push([empresa, TEXTOS.Company]);
    let cifras = "";
    if (whatsapp) {
      cifras = tel.value.replace(/\D/g, "");
      if (prefijo !== "39") cifras = cifras.replace(/^0+/, "");
      if (!cifras) errores.push([tel, TEXTOS.Phone]);
      else if (prefijo === "34" && !/^[6-9]\d{8}$/.test(cifras)) errores.push([tel, TEXTOS.PhoneMal34]);
      else if (cifras.length < 6 || cifras.length + prefijo.length > 15) errores.push([tel, TEXTOS.PhoneMal]);
    } else {
      const valor = email.value.trim();
      if (!valor) errores.push([email, TEXTOS.Email]);
      else if (!/^[^\s@]+@[^\s@.]+(\.[^\s@.]+)*\.[a-z]{2,}$/i.test(valor)) errores.push([email, TEXTOS.EmailMal]);
    }
    if (errores.length) {
      for (const [input, texto] of errores) fxMarcar(input, texto);
      errores[0][0].focus();
      qmEstado("error", errores.length > 1 ? "Revisa los campos marcados." : "Revisa el campo marcado.");
      return;
    }
    const payload = {
      formType: "Diagnóstico inicial gratuito",
      origin: window.location.pathname,
      message: mensaje.value.trim(),
      name: nombre.value.trim(),
      company: empresa.value.trim(),
      contactPreference: whatsapp ? "WhatsApp" : "Correo electrónico",
      phone: whatsapp ? `+${prefijo}${cifras}` : "",
      email: whatsapp ? "" : email.value.trim(),
    };
    const clave = JSON.stringify(payload);
    const terminar = (confirmacion) => {
      m.caja.hidden = true;
      m.hecho.hidden = false;
      pasoCita(m, payload, confirmacion);
      m.hecho.focus({ preventScroll: true });
    };
    // La misma solicitud ya llegó: no se envía otra vez.
    if (m.enviado === clave) return terminar(false);
    Object.assign(payload, contextoSolicitud());
    payload.elapsedMs = Date.now() - m.inicio;
    payload.hp = form.querySelector('[name="website"]').value;
    m.enviando = true;
    form.dataset.bqEnviando = "1";
    qmEstado("enviando", "Enviando tu solicitud…");
    const guarda = setTimeout(() => {
      if (!m.enviando) return;
      m.enviando = false;
      delete form.dataset.bqEnviando;
      qmEstado("error", "No hemos podido confirmar el envío. Inténtalo de nuevo.");
    }, 30000);
    const fallo = (texto) => {
      clearTimeout(guarda);
      m.enviando = false;
      delete form.dataset.bqEnviando;
      qmEstado("error", texto);
    };
    nativeFetch("/api/leads", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(payload) })
      .then(async (res) => {
        let data = {};
        try {
          data = await res.json();
        } catch {}
        return { res, data };
      })
      .then(
        ({ res, data }) => {
          // Solo se confirma si el servidor dice que la ha guardado y avisado.
          if (res.ok && data.ok) {
            clearTimeout(guarda);
            m.enviando = false;
            delete form.dataset.bqEnviando;
            m.enviado = clave;
            qmEstado("ok", "");
            return terminar(Boolean(data.confirmation));
          }
          const campos = { message: "Message", name: "Name", company: "Company", phone: "Phone", email: "Email" };
          for (const [k, texto] of Object.entries(data.fields || {})) {
            const input = campos[k] && form.querySelector(`[name="${campos[k]}"]`);
            if (input) fxMarcar(input, texto);
          }
          fallo(data.code === "validation" || data.code === "rate_limit"
            ? data.error
            : "No hemos podido enviar tu solicitud. Inténtalo de nuevo en unos minutos.");
        },
        () => fallo("No hemos podido enviar tu solicitud. Revisa tu conexión e inténtalo de nuevo."),
      );
  };

  // Clics en los enlaces a #formula-banteq y #hablemos (antes que el router de Framer).
  document.addEventListener(
    "click",
    (event) => {
      const link = event.target.closest && event.target.closest('a[href$="#formula-banteq"], a[href$="#hablemos"]');
      if (!link || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      const url = new URL(link.href, window.location.href);
      if (url.origin !== window.location.origin) return;
      if (url.hash === "#formula-banteq") {
        event.preventDefault();
        event.stopPropagation();
        abrirFormula(link);
      } else if (
        // Framer escribe «#hablemos» como «./#hablemos», que fuera de la home apuntaría a la home:
        // siempre es el formulario de la misma página.
        (/^(\.\/)?#hablemos$/.test(link.getAttribute("href") || "") || url.pathname.replace(/\/+$/, "") === window.location.pathname.replace(/\/+$/, "")) &&
        irAlFormulario(true)
      ) {
        // El menú, si estaba abierto, lo cierra el manejador de enlaces de más abajo.
        event.preventDefault();
        event.stopPropagation();
      }
    },
    true,
  );
  // Llegada con la dirección …#formula-banteq o …#hablemos (p. ej. desde /contacto, que redirige).
  const alLlegar = () => {
    if (location.hash === "#formula-banteq") abrirFormula(null);
    else if (location.hash === "#quiero-mejorar") abrirMejorar(null);
    else if (location.hash === "#hablemos") {
      let intentos = 0;
      const probar = () => {
        if (irAlFormulario(false) || ++intentos > 40) return;
        setTimeout(probar, 150);
      };
      setTimeout(probar, 300);
    }
  };
  if (document.readyState === "complete") alLlegar();
  else window.addEventListener("load", alLlegar, { once: true });
  window.addEventListener("hashchange", () => {
    if (location.hash === "#formula-banteq") abrirFormula(null);
    else if (location.hash === "#quiero-mejorar") abrirMejorar(null);
  });

  // ---------------------------------------------------------------------------------------------
  // Selector de idioma (arriba a la derecha): castellano, catalán, inglés. Cada opción es un enlace
  // de verdad a la misma página en ese idioma (build.py pone la tabla de direcciones en
  // RUTAS_IDIOMAS: [castellano, catalán, inglés] de cada página). Va fuera del árbol de React.
  // ---------------------------------------------------------------------------------------------
  const RUTAS_IDIOMAS = [["/", "/ca", "/en"], ["/proyectos", "/ca/projectes", "/en/projects"], ["/aviso-legal", "/ca/avis-legal", "/en/legal-notice"], ["/privacidad", "/ca/privacitat", "/en/privacy"], ["/proyectos/margon", "/ca/projectes/margon", "/en/projects/margon"], ["/proyectos/rentup-capital", "/ca/projectes/rentup-capital", "/en/projects/rentup-capital"], ["/automatizacion-procesos", "/ca/automatitzacio-processos", "/en/process-automation"], ["/software-a-medida", "/ca/programari-a-mida", "/en/custom-software"], ["/inteligencia-artificial", "/ca/intelligencia-artificial", "/en/artificial-intelligence"], ["/automatizacion-n8n", "/ca/automatitzacio-n8n", "/en/n8n-automation"], ["/desarrollo-web", "/ca/desenvolupament-web", "/en/web-development"], ["/mantenimiento-web", "/ca/manteniment-web", "/en/web-maintenance"], ["/automatizaciones/facturas", "/ca/automatitzacions/factures", "/en/automations/invoices"], ["/automatizaciones/asistente", "/ca/automatitzacions/assistent", "/en/automations/assistant"], ["/automatizaciones/crm", "/ca/automatitzacions/crm", "/en/automations/crm"], ["/automatizaciones/informes", "/ca/automatitzacions/informes", "/en/automations/reports"], ["/automatizaciones/reservas", "/ca/automatitzacions/reserves", "/en/automations/bookings"]];
  const IDIOMAS = [
    ["es", "ES", "Español"],
    ["ca", "CA", "Català"],
    ["en", "EN", "English"],
  ];
  const idiomaActual = () => (document.documentElement.lang || "es").slice(0, 2);
  const direccionEn = (destino) => {
    const ruta = window.location.pathname.replace(/\/+$/, "") || "/";
    const grupo = RUTAS_IDIOMAS.find((g) => g.includes(ruta));
    const k = IDIOMAS.findIndex(([codigo]) => codigo === destino);
    if (!grupo) return RUTAS_IDIOMAS[0][k]; // sin equivalente (p. ej. la página 404): la portada
    return grupo[k] + (grupo.includes(ruta) ? window.location.search + window.location.hash : "");
  };
  const montarIdioma = () => {
    if (!RUTAS_IDIOMAS.length || document.querySelector(".bq-idioma")) return;
    const actual = idiomaActual();
    const etiqueta = { es: "Idioma", ca: "Idioma", en: "Language" }[actual] || "Language";
    const caja = document.createElement("div");
    caja.className = "bq-idioma";
    caja.innerHTML =
      `<button type="button" class="bq-idioma-boton" aria-haspopup="true" aria-expanded="false" aria-label="${etiqueta}">` +
      '<svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="6.2"/><path d="M1.8 8h12.4M8 1.8c1.8 1.7 2.7 3.8 2.7 6.2S9.8 12.5 8 14.2M8 1.8C6.2 3.5 5.3 5.6 5.3 8s.9 4.5 2.7 6.2"/></svg>' +
      `<span>${(IDIOMAS.find(([c]) => c === actual) || IDIOMAS[0])[1]}</span>` +
      '<svg class="bq-idioma-flecha" viewBox="0 0 10 10" aria-hidden="true"><path d="m2 3.6 3 3 3-3"/></svg></button>' +
      '<ul class="bq-idioma-menu">' +
      IDIOMAS.map(
        ([c, , nombre]) =>
          `<li><a href="#" lang="${c}" hreflang="${c}"${c === actual ? ' aria-current="true"' : ""}>${nombre}</a></li>`,
      ).join("") +
      "</ul>";
    const boton = caja.querySelector("button");
    const abrir = (si) => {
      caja.classList.toggle("bq-idioma-abierto", si);
      boton.setAttribute("aria-expanded", String(si));
    };
    boton.addEventListener("click", () => abrir(!caja.classList.contains("bq-idioma-abierto")));
    document.addEventListener("click", (e) => caja.contains(e.target) || abrir(false));
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && caja.classList.contains("bq-idioma-abierto")) {
        abrir(false);
        boton.focus();
      }
    });
    caja.addEventListener("focusout", (e) => e.relatedTarget && !caja.contains(e.relatedTarget) && abrir(false));
    document.body.appendChild(caja);
    actualizarIdioma();
  };
  const actualizarIdioma = () => {
    document.querySelectorAll(".bq-idioma-menu a").forEach((a) => a.setAttribute("href", direccionEn(a.lang)));
  };
  if (document.body) montarIdioma();
  else document.addEventListener("DOMContentLoaded", montarIdioma);

  // Home o subpágina (data-bq-pagina en <html>): el HTML de cada subpágina ya lo trae; el router de
  // Framer cambia de página sin recargar, así que se actualiza en cada cambio de dirección. La
  // portada de cada idioma (/, /ca, /en) es la home.
  const marcarPagina = () => {
    const sub = !["", "/ca", "/en"].includes(window.location.pathname.replace(/\/+$/, ""));
    if (sub) document.documentElement.dataset.bqPagina = "sub";
    else delete document.documentElement.dataset.bqPagina;
    actualizarIdioma();
  };
  for (const metodo of ["pushState", "replaceState"]) {
    const original = history[metodo];
    history[metodo] = function (...args) {
      const r = original.apply(this, args);
      marcarPagina();
      return r;
    };
  }
  window.addEventListener("popstate", marcarPagina);
  marcarPagina();

  // Menú de la cabecera: al elegir un enlace, la página cambiaba (o bajaba hasta la sección, como
  // «Servicios» en la home) pero el menú seguía abierto encima: el router de Framer mantiene la
  // cabecera montada entre páginas. Se cierra como al pulsar «×» (el botón responde a onTap de
  // Framer: pointerdown + pointerup).
  const MENU_ABIERTO = '.framer-KFp9B[data-framer-name="Open"]';
  const pulsarMenu = (toggle) => {
    const opts = { bubbles: true, cancelable: true, composed: true, isPrimary: true, pointerId: 1, pointerType: "mouse", button: 0 };
    toggle.dispatchEvent(new PointerEvent("pointerdown", { ...opts, buttons: 1 }));
    toggle.dispatchEvent(new PointerEvent("pointerup", { ...opts, buttons: 0 }));
  };
  const closeMenuAfter = (link) => {
    const nav = link.closest(MENU_ABIERTO);
    const toggle = nav && nav.querySelector('[data-highlight][data-framer-name="Open"]');
    if (!toggle) return;
    requestAnimationFrame(() => pulsarMenu(toggle));
  };

  // Escape cierra el menú de la cabecera y devuelve el foco al botón «Menú». Si hay un diálogo
  // abierto (Fórmula Banteq, «Quiero mejorar»…) o el selector de idioma, Escape es de ellos.
  document.addEventListener("keydown", (event) => {
    if (event.key !== "Escape" || event.defaultPrevented || event.isComposing) return;
    if (document.querySelector("dialog[open], [aria-modal='true']") || document.querySelector(".bq-idioma-abierto")) return;
    const nav = document.querySelector(MENU_ABIERTO);
    const toggle = nav && nav.querySelector('[data-highlight][data-framer-name="Open"]');
    if (!toggle) return;
    pulsarMenu(toggle);
    let intentos = 0;
    const devolverFoco = () => {
      // Framer vuelve a pintar el botón al cambiar de variante: se busca el de ahora.
      const boton = document.querySelector('.framer-KFp9B:not([data-framer-name="Open"]) [data-highlight][data-framer-name="Close"]');
      if (boton) boton.focus({ preventScroll: true });
      else if (++intentos < 30) requestAnimationFrame(devolverFoco);
    };
    requestAnimationFrame(devolverFoco);
  });

  // Enlaces a otras webs en pestaña nueva; los propios, en la misma.
  document.addEventListener(
    "click",
    (event) => {
      const link = event.target.closest && event.target.closest("a[href]");
      if (!link) return;
      if (new URL(link.href, window.location.href).origin !== window.location.origin) {
        link.target = "_blank";
        link.rel = "noopener noreferrer";
      } else {
        if (link.target === "_blank" && !link.closest(".bqc")) link.removeAttribute("target");
        closeMenuAfter(link);
      }
    },
    true,
  );
})();


// bq-hablemos-anchor: hace direccionable el formulario común desde los CTA #hablemos.
(() => {
  let desplazado = false;
  const aplicar = () => {
    const formulario = document.querySelector('form[data-bq-contacto="1"]');
    if (!formulario) return false;
    if (!document.getElementById("hablemos")) formulario.id = "hablemos";
    if (!desplazado && window.location.hash === "#hablemos") {
      desplazado = true;
      requestAnimationFrame(() => formulario.scrollIntoView({ block: "start" }));
    }
    return true;
  };
  if (!aplicar()) {
    const observador = new MutationObserver(() => {
      if (aplicar()) observador.disconnect();
    });
    observador.observe(document.documentElement, { childList: true, subtree: true });
  }
})();


// Carrusel en abanico de «Desarrollo web» (tools/carrusel_web.py; aspecto en banteq.css, .bqc).
// Una posición continua (pos) que persigue a su destino: se puede interrumpir, arrastrar y dar la vuelta.
(() => {
  const quieto = matchMedia("(prefers-reduced-motion: reduce)");
  const estrecho = matchMedia("(max-width: 809.98px)");
  // Distancia al centro → desplazamiento (en anchos de tarjeta), giro y escala.
  const ANCHO = { x: [0, 0.57, 0.93, 1.12], g: [0, 30, 34, 36], e: [1, 0.82, 0.7, 0.6] };
  const MOVIL = { x: [0, 0.31, 0.43, 0.46], g: [0, 34, 38, 40], e: [1, 0.86, 0.74, 0.64] };
  const tramo = (v, a) => {
    const k = Math.min(2, Math.floor(a));
    return v[k] + (v[k + 1] - v[k]) * Math.min(1, a - k);
  };
  const montados = new WeakSet();

  const montar = (raiz) => {
    if (montados.has(raiz)) return;
    montados.add(raiz);
    const escena = raiz.querySelector(".bqc-escena");
    const tarjetas = [...escena.children];
    const barra = raiz.querySelector(".bqc-nav");
    const enlaceBarra = barra.querySelector("a");
    const voz = raiz.querySelector(".bqc-voz");
    const n = tarjetas.length;
    const modulo = (i) => ((i % n) + n) % n;
    let pos = 0;
    let destino = 0;
    let activa = 0;
    let cuadro = 0;
    let antes = 0;
    let visible = false;

    const idioma = document.documentElement.lang.slice(0, 2);
    for (const t of tarjetas) {
      const a = t.firstElementChild;
      if (a.dataset[idioma]) a.href = a.dataset[idioma];
    }

    const pintar = () => {
      const m = estrecho.matches ? MOVIL : ANCHO;
      tarjetas.forEach((t, i) => {
        let d = modulo(i - pos);
        if (d > n / 2) d -= n;
        const a = Math.min(3, Math.abs(d));
        const s = Math.sign(d);
        const st = t.style;
        st.visibility = a > 2.7 ? "hidden" : "visible";
        st.zIndex = String(100 - Math.round(a * 10));
        st.opacity = String(Math.max(0, Math.min(1, (2.7 - a) / 0.7)));
        st.transform = a < 0.001 ? "none" : `translateX(${(s * tramo(m.x, a) * 100).toFixed(2)}%) perspective(1500px) rotateY(${(-s * tramo(m.g, a)).toFixed(2)}deg) scale(${tramo(m.e, a).toFixed(4)})`;
        st.setProperty("--lejos", Math.min(1, a).toFixed(3));
        t.classList.toggle("bqc-der", d > 0);
      });
    };

    const videos = () => {
      tarjetas.forEach((t, i) => {
        const v = t.querySelector("video");
        if (!v) return;
        if (visible && i === activa && !quieto.matches && !document.hidden) {
          if (!v.src) {
            v.addEventListener("playing", () => v.classList.add("bqc-listo"), { once: true });
            v.src = v.dataset.src;
          }
          v.muted = true;
          const p = v.play();
          if (p) p.catch(() => {});
        } else if (!v.paused) v.pause();
      });
    };

    const marcar = (anunciar) => {
      tarjetas.forEach((t, i) => {
        const on = i === activa;
        t.classList.toggle("bqc-on", on);
        t.toggleAttribute("aria-hidden", !on);
        if (!on) t.setAttribute("aria-hidden", "true");
        if (on) t.firstElementChild.removeAttribute("tabindex");
        else t.firstElementChild.tabIndex = -1;
      });
      const a = tarjetas[activa].firstElementChild;
      const url = new URL(a.href);
      const propia = url.origin === location.origin;
      enlaceBarra.href = a.href;
      enlaceBarra.querySelector("b").textContent = a.dataset.proyecto;
      barra.querySelector(".bqc-url > span").textContent = ((propia ? "banteq.com" : url.host.replace(/^www\./, "")) + url.pathname + url.hash).replace(/\/$/, "");
      barra.classList.toggle("bqc-sin-https", !propia && url.protocol !== "https:");
      if (anunciar) voz.textContent = `${activa + 1} / ${n}: ${a.querySelector("strong").textContent}`;
      videos();
    };

    const paso = (ahora) => {
      const dt = Math.min(48, ahora - antes);
      antes = ahora;
      pos += (destino - pos) * (1 - Math.exp(-dt / 115));
      if (Math.abs(destino - pos) < 0.002) pos = destino;
      pintar();
      cuadro = pos === destino ? 0 : requestAnimationFrame(paso);
    };
    const ir = (nuevo) => {
      destino = nuevo;
      const i = modulo(Math.round(destino));
      if (i !== activa) {
        const conFoco = escena.contains(document.activeElement);
        activa = i;
        marcar(true);
        if (conFoco) tarjetas[activa].firstElementChild.focus({ preventScroll: true });
      }
      if (quieto.matches) {
        pos = destino;
        pintar();
      } else if (!cuadro) {
        antes = performance.now();
        cuadro = requestAnimationFrame(paso);
      }
    };
    const mover = (k) => ir(Math.round(destino) + k);

    raiz.querySelectorAll("[data-bqc-paso]").forEach((b) => b.addEventListener("click", () => mover(Number(b.dataset.bqcPaso))));

    // Arrastre con el dedo o el ratón. El gesto vertical sigue siendo scroll (touch-action: pan-y).
    let toque = null;
    let arrastrado = false;
    escena.addEventListener("dragstart", (e) => e.preventDefault());
    escena.addEventListener("pointerdown", (e) => {
      arrastrado = false;
      if (e.button === 0 && e.isPrimary) toque = { id: e.pointerId, x: e.clientX, ux: e.clientX, ut: e.timeStamp, v: 0, p: pos, mueve: false };
    });
    escena.addEventListener("pointermove", (e) => {
      if (!toque || e.pointerId !== toque.id) return;
      const dx = e.clientX - toque.x;
      if (!toque.mueve) {
        if (Math.abs(dx) < 7) return;
        toque.mueve = arrastrado = true;
        escena.setPointerCapture(e.pointerId);
        cancelAnimationFrame(cuadro);
        cuadro = 0;
        toque.p = pos;
        toque.x = e.clientX;
        return;
      }
      const dt = e.timeStamp - toque.ut;
      if (dt > 0) toque.v = 0.6 * toque.v + 0.4 * ((e.clientX - toque.ux) / dt);
      toque.ux = e.clientX;
      toque.ut = e.timeStamp;
      pos = toque.p - dx / (tarjetas[0].offsetWidth * 0.7);
      pintar();
    });
    const soltar = (e) => {
      if (!toque || e.pointerId !== toque.id) return;
      const { mueve, v, p } = toque;
      toque = null;
      if (!mueve) return;
      const avance = pos - p;
      const rapido = Math.abs(v) > 0.35 && Math.sign(v) === -Math.sign(avance);
      ir(rapido || Math.abs(avance) > 0.18 ? (avance > 0 ? Math.max(Math.round(pos), Math.round(p) + 1) : Math.min(Math.round(pos), Math.round(p) - 1)) : Math.round(p));
    };
    escena.addEventListener("pointerup", soltar);
    escena.addEventListener("pointercancel", soltar);

    // La central abre su web; una lateral, la primera vez, pasa al centro.
    escena.addEventListener("click", (e) => {
      if (arrastrado) {
        arrastrado = false;
        e.preventDefault();
        return;
      }
      const i = tarjetas.indexOf(e.target.closest(".bqc-tarjeta"));
      if (i < 0 || i === activa) return;
      e.preventDefault();
      let d = modulo(i - Math.round(destino));
      if (d > n / 2) d -= n;
      mover(d);
    });

    // Gesto horizontal del trackpad: un paso por gesto.
    let rueda = 0;
    let ultima = 0;
    escena.addEventListener("wheel", (e) => {
      if (Math.abs(e.deltaX) <= Math.abs(e.deltaY)) return;
      e.preventDefault();
      if (e.timeStamp - ultima > 140) rueda = 0;
      ultima = e.timeStamp;
      if (rueda === null) return;
      rueda += e.deltaX;
      if (Math.abs(rueda) > 40) {
        mover(Math.sign(rueda));
        rueda = null;
      }
    }, { passive: false });

    // Flechas del teclado: con el foco dentro, o sin foco en otra parte cuando el carrusel se ve.
    document.addEventListener("keydown", (e) => {
      if (!raiz.isConnected || e.defaultPrevented || e.altKey || e.ctrlKey || e.metaKey || e.shiftKey) return;
      if (e.key !== "ArrowLeft" && e.key !== "ArrowRight") return;
      const foco = document.activeElement;
      if (!raiz.contains(foco) && (!visible || (foco && foco !== document.body) || document.querySelector("dialog[open]"))) return;
      e.preventDefault();
      mover(e.key === "ArrowLeft" ? -1 : 1);
    });

    new IntersectionObserver(([e]) => {
      visible = e.isIntersecting;
      videos();
    }, { threshold: 0.35 }).observe(escena);
    document.addEventListener("visibilitychange", videos);
    quieto.addEventListener("change", videos);
    estrecho.addEventListener("change", pintar);
    pintar();
    marcar(false);
  };

  const buscar = () => document.querySelectorAll(".bqc").forEach(montar);
  buscar();
  // Framer puede volver a montar la sección al hidratar o al cambiar de página.
  new MutationObserver((cambios) => {
    for (const c of cambios) for (const x of c.addedNodes) if (x.nodeType === 1 && (x.classList.contains("bqc") || x.querySelector(".bqc"))) return buscar();
  }).observe(document.documentElement, { childList: true, subtree: true });
})();


// Pila de proyectos de la portada (tools/galeria_proyectos.py; geometría y movimiento en banteq.css, .bqp).
// Aquí solo se decide cuál está abierta. El scroll no se toca.
(() => {
  const montados = new WeakSet();

  const montar = (raiz) => {
    if (montados.has(raiz)) return;
    montados.add(raiz);
    const pila = raiz.querySelector(".bqp-pila");
    const proyectos = [...pila.children];
    // Las capas de todos los proyectos, de la más lejana a la más cercana (la portada y otras páginas).
    const capas = [...pila.querySelectorAll(".bqp-capa")];
    const zonas = capas.map((c) => c.querySelector(".bqp-zona"));
    let abierta = -1;
    let cierre = 0;
    let entrada = null; // [arriba, abajo] de la franja por la que entró el cursor, en la escena
    let reposo = []; // [arriba, abajo] de cada franja con la pila cerrada
    let tactil = false;
    let abiertaAlTocar = -1;
    let toque = [0, 0];

    const soltarEntrada = () => {
      entrada = null;
      capas.forEach((c) => c.classList.remove("bqp-entrada"));
    };
    const medir = (z) => [z.offsetTop, z.offsetTop + z.offsetHeight];
    const abrir = (i, conCursor) => {
      clearTimeout(cierre);
      if (i === abierta) return;
      soltarEntrada();
      if (abierta < 0) reposo = zonas.map(medir);
      if (conCursor && i >= 0) {
        // Se mide antes de cambiar: la franja se aparta, pero su sitio sigue activo bajo el cursor.
        entrada = medir(zonas[i]);
      }
      abierta = i;
      capas.forEach((c, k) => {
        c.style.setProperty("--d", String(Math.abs(k - i)));
        c.style.setProperty("--k", String(Math.max(1, k < i ? i : capas.length - 1 - i)));
        c.classList.toggle("bqp-antes", i >= 0 && k < i);
        c.classList.toggle("bqp-abierta", k === i);
        c.classList.toggle("bqp-despues", i >= 0 && k > i);
      });
      if (i >= 0) proyectos.forEach((p) => p.classList.toggle("bqp-actual", p.contains(capas[i])));
      if (entrada) {
        // Hasta la captura abierta, para que entre ambas no quede un hueco que la cerraría.
        const [arriba, abajo] = medir(zonas[i]);
        entrada = [Math.min(entrada[0], arriba), Math.max(entrada[1], abajo)];
        capas[i].style.setProperty("--ea", `${entrada[0]}px`);
        capas[i].style.setProperty("--eh", `${entrada[1] - entrada[0]}px`);
        capas[i].classList.add("bqp-entrada");
      }
    };
    const cerrarPronto = () => {
      clearTimeout(cierre);
      cierre = setTimeout(() => {
        // Con el foco del teclado dentro de la pila, se vuelve a la enfocada.
        abrir(zonas.findIndex((z) => z.matches(":focus-visible")));
      }, 90);
    };

    pila.addEventListener("pointerover", (e) => {
      if (e.pointerType === "touch") return;
      let i = zonas.indexOf(e.target);
      if (i < 0 && abierta >= 0) {
        // Con muchas franjas, al salir de una se puede caer donde había otra en reposo: se pasa a ella
        // en vez de cerrar la pila y volver a abrirla.
        const caja = pila.getBoundingClientRect();
        const y = e.clientY - caja.top;
        const x = Math.abs(e.clientX - caja.left - caja.width / 2);
        if (x < zonas[abierta].offsetWidth / 2) i = reposo.findIndex(([a, b]) => y >= a && y < b);
      }
      if (i < 0) cerrarPronto();
      else abrir(i, true);
    });
    pila.addEventListener("pointermove", (e) => {
      if (!entrada || e.pointerType === "touch") return;
      const y = e.clientY - pila.getBoundingClientRect().top;
      if (y < entrada[0] || y > entrada[1]) soltarEntrada();
    });
    pila.addEventListener("pointerleave", (e) => {
      if (e.pointerType !== "touch") cerrarPronto();
    });

    // Las capas secundarias abren la ficha con el enlace de su proyecto (y las teclas de pestaña nueva).
    pila.addEventListener("click", (e) => {
      const i = zonas.indexOf(e.target);
      if (i < 0 || e.target.tagName === "A") return;
      const { ctrlKey, metaKey, shiftKey } = e;
      capas[i].closest(".bqp-proyecto").querySelector("a.bqp-zona")
        .dispatchEvent(new MouseEvent("click", { bubbles: true, cancelable: true, view: window, ctrlKey, metaKey, shiftKey }));
    });

    pila.addEventListener("focusin", (e) => {
      const i = zonas.indexOf(e.target);
      if (i >= 0 && e.target.matches(":focus-visible")) abrir(i);
    });
    pila.addEventListener("focusout", (e) => {
      if (!pila.contains(e.relatedTarget) && !tactil) cerrarPronto();
    });
    pila.addEventListener("keydown", (e) => {
      if (e.key === "Escape") abrir(-1);
    });

    // Táctil: el primer toque despliega y el segundo abre; tocar fuera recoge la pila. En window y en
    // captura, para adelantarse a la navegación de las páginas traducidas (banteq-i18n.js).
    window.addEventListener("pointerdown", (e) => {
      tactil = e.pointerType === "touch";
      abiertaAlTocar = abierta;
      toque = [e.clientX, e.clientY];
    }, true);
    window.addEventListener("click", (e) => {
      if (!tactil || !raiz.isConnected) return;
      // En franjas estrechas el navegador puede dar el toque a la vecina: cuenta dónde cayó el dedo.
      const [x, y] = toque;
      let i = zonas.indexOf(e.target);
      if (i >= 0) {
        const real = zonas.findIndex((z) => {
          const c = z.getBoundingClientRect();
          return x >= c.left && x < c.right && y >= c.top && y < c.bottom;
        });
        if (real >= 0) i = real;
      }
      if (i >= 0 && i !== abiertaAlTocar && e.detail !== 0) {
        e.preventDefault();
        e.stopImmediatePropagation();
        abrir(i);
      } else if (!raiz.contains(e.target) || e.target === pila) abrir(-1);
    }, true);
  };

  const buscar = () => document.querySelectorAll(".bqp").forEach(montar);
  buscar();
  // Framer puede volver a montar la sección al hidratar o al cambiar de página.
  new MutationObserver((cambios) => {
    for (const c of cambios) for (const x of c.addedNodes) if (x.nodeType === 1 && (x.classList.contains("bqp") || x.querySelector(".bqp"))) return buscar();
  }).observe(document.documentElement, { childList: true, subtree: true });
})();
