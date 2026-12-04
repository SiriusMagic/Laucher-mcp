# Inicio 0.11.0: conexión IPC con Gateway Hub

- **Sin Modo MCP, relay ni tokens:** las herramientas de Inicio solo llegan a **Arka (Gateway Hub)** por IPC nativo de
  Android firmado (`FAMILIA.md` §3): solo el paquete oficial de Arka con la misma firma, cada petición firmada con
  HMAC-SHA256 por sesión y sin puertos ni enlace público.
- **Ajustes › «Conexión IPC con Gateway Hub»:** un interruptor (apagado de fábrica), «Ir al Hub» y las últimas llamadas
  (cuándo, qué herramienta, resultado; nunca argumentos ni respuestas). Si Arka deja de llegar a Inicio, enciéndelo.
- Se borran del teléfono el token y la clave del relay que guardaba la versión anterior.
- **Sin permiso de internet:** Inicio ya no lo necesita.

# Inicio 0.10.0

- **Mapa MCP de la familia** (`MCP-MAPA.md`, generado con `python3 tools/mcp_map.py`): cada app con sus herramientas,
  si cambian algo y la intención de Arka que las usa; `--check` falla si alguna queda sin intención. Incluye, escrita a
  mano, la lista de funciones de cada pantalla que aún no tienen herramienta (Brújula, Calculadora, Cámara, Reloj…).
- **Nueva regla en `FAMILIA.md` §13:** toda función nueva llega con su herramienta MCP y su intención en Arka, o con
  el motivo de no tenerla. También anotada en el `CLAUDE.md` de cada app.
- **Historial de accesos del Modo MCP:** cada petición que llega por el enlace público, o desde otra app del
  teléfono, queda anotada: cuándo, desde qué dirección, la respuesta (401 token equivocado, 429 demasiadas…) y qué
  herramienta se pidió; nunca el token ni los argumentos. Las últimas 200, solo en el teléfono y fuera de copias.
  Solo Arka (misma firma) lo lee y lo muestra en MCP › Puertos, con aviso si alguien insiste. Esta app no abre
  ningún puerto: solo el hub, con su token, llega a ella por el relay.

# Inicio 0.9.0

- **Ajustes de Stone, compartidos por toda la familia** (módulo `familia`, el mismo código en todas las apps): Ajustes
  suma **Personalización** (Temas y personalización, **Pantalla inmersiva**, Idioma), **Sistema** (Modo MCP, que abre Arka) y **Ayuda y
  acerca de Inicio** (**Opiniones y sugerencias**, **Sobre Inicio**).
- **Temas y personalización** en su propia página, como en Stone: vista previa en vivo, tema, color de acento con la
  paleta y el mezclador **«Mío»** (cualquier color), **tamaño de letra**, icono de la app y «Restablecer personalización».
- **Nueva: Pantalla inmersiva**: oculta las barras del sistema en toda la app (apagada de fábrica). Android las muestra
  un instante al deslizar desde el borde.
- **Nuevo: Idioma** dentro de la app (Español o English); se abre de nuevo en el elegido.
- **Nueva: Opiniones y sugerencias** (de Stone): reportar error (con categoría), sugerir función o enviar opinión, hasta
  4 capturas y, si quieres, versión, Android y pantalla. Nada se envía solo: eliges la app para compartirlo.
- **Nuevo: Agitar para reportar** (encendido de fábrica, se apaga en Opiniones y sugerencias): una sacudida deliberada
  abre «Reportar error» con la captura de lo que estabas viendo ya adjunta (queda en la memoria temporal de la app).
- **Nueva: Sobre Inicio**: icono, versión, Calificarnos (GitHub), Política de privacidad, Términos de servicio y Licencias
  de código abierto.
- **Casa del módulo `familia`**: el original de los Ajustes compartidos vive en `android/familia` y
  `tools/sync_familia.py` lo copia a las 17 apps de la familia (Tienda incluida). Contrato en `FAMILIA.md` §11.
- «Temas» y «Acerca de» dejan el menú de categorías: ahora son «Temas y personalización» y «Sobre Inicio».

