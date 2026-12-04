# Mapa MCP de la familia

Cada función de cada app, acción por acción: su **herramienta MCP** (lo que una IA puede pedir) y su **intención en
Arka** (lo que Lucía entiende de viva voz). La regla está en [`FAMILIA.md`](FAMILIA.md) §13: **toda función nueva llega
con su herramienta y su intención**, o con el motivo por el que no la tiene (p. ej. la IA nunca hace fotos).

La parte de herramientas se genera: `python3 tools/mcp_map.py` (lee los repos locales) y `--check` falla si alguna
herramienta no tiene intención. La lista de funciones sin herramienta se escribe a mano y el script la conserva.

✅ tiene intención · 🔸 Lucía lo hace con una orden propia (sin la herramienta) · ➖ pensada solo para otra IA · ❌ falta

## Resumen

| App | Herramientas | Escriben | Cubiertas (✅ 🔸 ➖) | Faltan (❌) |
|---|---|---|---|---|
| Luma | 7 | 1 | 7 | 0 |
| Calculadora | 21 | 3 | 21 | 0 |
| Notas | 14 | 9 | 14 | 0 |
| Filem | 11 | 5 | 11 | 0 |
| Brújula | 4 | 0 | 4 | 0 |
| Nivel | 3 | 0 | 3 | 0 |
| Reloj | 6 | 3 | 6 | 0 |
| Calendario | 6 | 3 | 6 | 0 |
| Inicio | 7 | 3 | 7 | 0 |
| Grabadora | 6 | 3 | 6 | 0 |
| QR | 6 | 2 | 6 | 0 |
| Clima | 6 | 2 | 6 | 0 |
| Redes | 9 | 2 | 9 | 0 |
| Cámara | 4 | 1 | 4 | 0 |
| Teléfono | 10 | 3 | 10 | 0 |
| SMS | 5 | 1 | 5 | 0 |

- **Stone:** Catálogo propio y grande (música, cola, letras, etiquetas, ecualizador): [`Stone/docs/MCP.md`](../Stone/docs/MCP.md).
- **Stone Video:** Sin Modo MCP propio por ahora.
- **Tienda:** Sin Modo MCP a propósito: instalar o actualizar siempre lo toca la persona.

## Funciones de cada pantalla que aún no tienen herramienta

<!-- a mano -->
Funciones que se ven en la app y todavía no tienen herramienta MCP, con el nombre propuesto (`*` = cambia algo, pide
token de lectura y escritura). Al hacer una, se quita de aquí: aparece sola en la tabla de abajo.

| App | Función en la pantalla | Herramienta propuesta |
|---|---|---|
| Brújula | Guardar la ubicación actual como punto con nombre | ➖ a propósito: el Modo MCP de Brújula es solo de lectura (su `CLAUDE.md`); se guarda en el teléfono con un toque |
| Brújula | Borrar un punto | ➖ a propósito: solo lectura por MCP; se quita en el teléfono |
| Arka | Burbuja flotante (escuchar sin abrir la app) | ➖ a propósito: es la forma de hablarle a Lucía, no una función que otra IA deba usar; se enciende en Ajustes |
| Arka | «Node»: mover, renombrar, añadir, activar o borrar nodos | ➖ a propósito: solo cambia el dibujo del mapa en el teléfono, no lo que Lucía hace |
| Arka | «Rellenado» mientras carga (Limitado con tu API / Ilimitado local) | ➖ a propósito: se enciende en Ajustes; lo que rellena pasa por herramientas que ya existen (`rec_transcribe`, `metadata_fetch_lyrics`, `metadata_suggest_tags_many`) |
| Arka | Historial de fallos y archivos `.newfuncion` | ➖ a propósito: solo dentro del teléfono (Arka y Descargas/model); lo que la persona dijo no sale por MCP |
| Arka | «Ilimitado (API)» y servidor propio (OpenAI‑compatible, solo https) | ➖ a propósito: es un ajuste del «Rellenado»; la clave se guarda cifrada y nunca sale por MCP |
| Arka | MCP › Puertos: puertos abiertos del teléfono, su protocolo (lo que el puerto anuncia, sin enviar nada) y su riesgo | ➖ a propósito: solo dentro del teléfono; decir qué puertos hay abiertos ayudaría a quien ataca. Intención por voz: «revisa la seguridad» (`lucia.security_check`) abre la pestaña |
| Arka | MCP › Puertos › Apps y protocolos: por app de la familia (y Arka), sus entradas (puerto local http de versiones antiguas, `content://` con firma, componentes abiertos), permisos delicados y avisos (firma, http sin cifrar, depuración, copias) | ➖ a propósito: es el mapa de por dónde entrar a cada app; por MCP ayudaría a quien ataca. Por voz: «revisa la seguridad» |
| Arka | MCP › Puertos › Errores de Arka (las últimas 5 veces que se cerró sola, «Copiar para enviar») | ➖ a propósito: solo dentro del teléfono; un error puede llevar trazas de la app y solo sale si la persona lo copia |
| Arka | Chat en dos: «Asistente» (solo las reglas de Lucía) y «Modelo» (solo el modelo), cada uno con su historial; barra con «+», el modelo que responde (elegible si hay varios), micrófono y enviar | ➖ a propósito: es la forma de hablarle a Lucía en la pantalla, no una función que otra IA deba usar |
| Arka | Tres chats estrictos: «Asistente» (solo las reglas de Mocos), «Modelo» (solo el modelo del teléfono) y «API» (solo DeepSeek o el servidor propio); «Pausar modelo» en el ⋮; menú lateral con los chats y el perfil que abre Ajustes | ➖ a propósito: son la forma de hablarle a Arka en la pantalla y controles de la pantalla; la clave de la API nunca sale por MCP |
| Arka | Un solo nombre: «Mocos» + la orden (se quitan Lucía, Luna y el selector de nombre); el asistente solo hace tareas, no conversa | ➖ a propósito: es la palabra para despertar la voz, no una función; conversar es del chat Modelo o API |
| Arka | Rellenado: «Activo / Rellenando ahora: …» y «Analítica» (totales de las cargas, barras de las últimas 7, consultas a la API de hoy, fallos y dataset de frases en números) | ➖ a propósito: solo dentro del teléfono, como el historial de fallos; lo que rellena ya pasa por herramientas que existen |
| Arka | Menú lateral nuevo: búsqueda, páginas con iconos, «Recientes» (conversaciones guardadas en `chats.json`, reabrir o eliminar), «Nuevo chat» y Configuración fijos abajo | ➖ a propósito: las conversaciones se quedan solo dentro de Arka (fuera de copias) y son navegación de la pantalla |
| Arka | Configuración con subpantallas: «Personalizar asistente», General, Modelos y Voz, Reconocimiento de intenciones y Harness, API externa y límites, Almacenamiento y permisos SAF, Seguridad y apps conectadas; «Buscar en Configuración» y ⓘ con el estado | ➖ a propósito: controles de la pantalla que reordenan ajustes que ya existían; la clave de la API nunca sale por MCP |
| Arka | Reconocimiento de intenciones rediseñado: totales, «Aprender intenciones nuevas», «Ampliar todas» por lotes con «Cancelar», categorías con subpantalla, chips ES/EN/Con variables y menú ⋮ (reasignar categoría, regenerar o eliminar variantes) | ➖ a propósito: controles de la pantalla; los datos siguen en Descargas/model/ (`intents_dataset.lucia`, `learned_intents.lucia`) y ampliar gasta la API de la persona solo tras su toque |
| Arka | Rellenado › «Empezar ahora» (rellena ya, con o sin cargador y con el interruptor apagado; nunca dos a la vez) | ➖ a propósito: gasta batería y las consultas a la API de la persona; solo empieza con su toque en el teléfono, nunca por MCP ni por voz |
| Arka | «No reconocidas / Pendientes» › refuerzo humano: «Aprobar y guardar» con chips de variantes y «Asignar herramienta» al tocar una tarjeta (regla `source = "human_feedback"`, `human_verified`, en Descargas/model/`learned_intents.lucia`) | ➖ a propósito: la aprobación humana solo vale si la da la persona con un toque; una herramienta MCP dejaría que la IA se aprobara a sí misma. Queda anotada en «Analítica y actividad IPC» (origen «refuerzo humano») |
| Arka | Harness › «MCP para el modelo local» y «MCP para la API»: los chats Modelo y API usan las herramientas de la familia (leer al momento, cambiar con «Confirmar») | ➖ a propósito: son los permisos de los propios chats; ninguna IA de fuera debe encenderlos ni apagarlos (el de la API envía datos fuera del teléfono) |
| Arka | Menú lateral sin «Configuración» repetida (queda el engranaje de abajo) | ➖ a propósito: solo cambia la pantalla |
| Arka | Menú lateral solo con Chat; Reconocimiento de intenciones, Carpeta de modelos y Apps del ecosistema desde Configuración; Puertos como sección propia de Configuración | ➖ a propósito: solo reordena la pantalla; «revisa la seguridad» ya la abre por voz (la intención `SECURITY` existente) |
| Calculadora | Metros de cable por peso › «Guardar en el historial», «Copiar», «Enviar a Notas» y borrar una medición o un cable | ➖ a propósito: son toques de la persona sobre su medición; la IA ya calcula (`calc_cable_meters`), lee (`calc_cable_history`) y, si quiere, anota en Notas con `notes_create` |
| Redes | Latencia de red › «Agregar nuevo» host, «Editar lista» (quitar, ordenar) | ➖ a propósito: la IA nunca manda una dirección a Redes (su `CLAUDE.md`); solo la persona escribe hosts en el teléfono. `network_latency` lee sus resultados |
| Redes | Hoja «Probando velocidad de Internet…» (gráfico en vivo, ✕ para detener) | ➖ a propósito: es cómo se ve `network_speed_test` en la pantalla; sus resultados ya salen por `network_speed_history` |
| Arka | Hub › «Conectados»: quién usó el hub en los últimos 5 minutos (también el token del propietario) y sus llamadas de la última hora; «Pausar», «Pausar todos los enlaces» y «Cerrar el hub» (nadie entra, ni con el token del propietario) | ➖ a propósito: es la defensa del dueño contra una IA o un ataque; si una IA pudiera verlo o abrir el hub por MCP, la defensa no serviría. Solo con el token del propietario, en Arka o en /admin |
| Arka | Conexión IPC en todas las apps (encender o apagar de golpe el interruptor de cada app) | ➖ a propósito: es el interruptor de la persona; una IA no debe poder abrirse la puerta a sí misma |
| Todas | Historial de accesos del canal IPC (quién intentó entrar) | ➖ a propósito: sale solo a Arka por el canal con firma (`access_log`, `FAMILIA.md` §3); quien entra por MCP no debe poder leerlo |
| Stone | Portadas que falten, en lote (para «Rellenado») | `metadata_suggest_tags_many` con `fields=cover` (ampliar en Stone; hoy solo `metadata_update` una a una) |
| Stone Video | Subtítulos escritos con Whisper (para «Rellenado») | `<id>.transcripts` como Grabadora y su Modo MCP (Arka ya escribe SRT en `TranscribeService`) |
| Brújula | Estado de la calibración (precisión del sensor) | `compass_calibration` |
| Brújula | Ajustes: rumbos de 8 o 16 puntos, norte magnético o verdadero | `compass_settings` / `compass_settings_set*` |
| Calculadora | Funciones científicas sueltas (sen, cos, tan, ln, log, x!) | `calc_scientific` (hoy solo dentro de `calc_evaluate`) |
| Calculadora | Profesiones › Electricidad: Ley de Ohm, potencia, consumo y costo | `calc_ohm`, `calc_power_watts`, `calc_energy_cost` |
| Calculadora | Profesiones › Electricidad: sección de cable por corriente | `calc_wire_size` |
| Cámara | Modo Foto / Video | `camera_settings_set*` (`mode`) |
| Cámara | Formato 4:3 / 16:9, cuadrícula, sonido del obturador, botones de volumen | `camera_settings_set*` (ampliar) |
| Cámara | Cámara trasera / frontal, zoom | `camera_settings_set*` (`lens`, `zoom`) |
| Cámara | Calidad y sonido del video | `camera_settings_set*` (`video_quality`, `video_sound`) |
| Cámara | Ajustes avanzados: velocidad de obturación, ISO, exposición, balance de blancos, modo noche | `camera_advanced` / `camera_advanced_set*` (con lo que el teléfono permita) |
| Reloj | Temporizador: crear, iniciar, pausar, ver | `clock_timer_start*`, `clock_timer_stop*`, `clock_timers` |
| Reloj | Cronómetro: estado y vueltas | `clock_stopwatch` |
| Reloj | Ciudades del reloj mundial: añadir y quitar | `clock_city_add*`, `clock_city_remove*` |
| Reloj | Editar una alarma (repetir, sonido, posponer) | `clock_alarm_update*` |
| Calendario | Editar un evento (título, notas, recordatorio) | `calendar_event_update*` |
| Calendario | Buscar eventos | `calendar_search` |
| Clima | Ajustes de unidades (°C/°F, km/h) | `weather_settings` / `weather_settings_set*` |
| Filem | Papelera: ver y restaurar | `files_trash_list`, `files_restore*` |
| Filem | Categorías (Imágenes, Documentos, APK…) | `files_category` |
| Luma | Favoritas (lista) y álbumes por carpeta | `gallery_favorites` |
| Grabadora | Marcas de una grabación | `rec_marks` |
| Grabadora | Ajustes (calidad) | `rec_settings` |
| Inicio | Apps ocultas y diseño del inicio (Widgets, Clásico, Lista) | `launcher_hidden`, `launcher_layout_set*` |
| Nivel | Guardar una medición, unidades de pendiente | `level_measurement_save*`, `level_settings_set*` |
| Notas | Recordatorio de una nota; renombrar o borrar carpeta | `notes_reminder_set*`, `folders_rename*`, `folders_delete*` |
| SMS | Marcar como leído | `sms_mark_read*` |
| Teléfono | Editar un contacto; bloqueados; marcación rápida | `contacts_update*`, `phone_blocked`, `phone_speed_dial` |
| Redes | Exploraciones (Plano de planta) y lugares medidos | `network_surveys`, `network_places` |
| Redes | Dispositivos de la red local (Descubrir) | `network_devices` (solo IP y tipo) |

Lo que **nunca** tendrá herramienta, por las reglas de cada app: hacer fotos o grabar (Cámara, Grabadora), marcar,
contestar o colgar (Teléfono), enviar un SMS sin el toque de la persona, borrar contactos, instalar apps (Tienda, Inicio),
abrir enlaces solo (QR), sacar notas bloqueadas o la papelera de Notas, y las contraseñas de Wi‑Fi. «Borrar y enviar a
Notas» (Grabadora) tampoco: enviar la transcripción a Notas sí se puede pedir (`rec_transcript` + `notes_create`), pero
borrar una grabación solo se hace en el teléfono (no hay `rec_delete`).
<!-- /a mano -->

## Herramientas por app

### Luma (`gallery_`)

| Herramienta | Tipo | Intención en Arka | Qué hace |
|---|---|---|---|
| `gallery_albums` | lee | ✅ Álbumes · «mis álbumes de fotos» | The albums (folders) with how many items each has, plus Favorites. |
| `gallery_by_date` | lee | ✅ Fotos de un día · «fotos de ayer» | Photos and videos taken between two dates (YYYY-MM-DD, both included), e.g. a trip or a birthday. |
| `gallery_favorite` | escribe | ➖ solo para IA (una foto por id (tras gallery_recent o gallery_search)) | Mark or unmark a photo as favorite. |
| `gallery_info` | lee | ➖ solo para IA (una foto por id (tras gallery_recent o gallery_search)) | Everything known about one photo or video by id: date, album, size, resolution, length, labels, text. |
| `gallery_recent` | lee | ✅ Últimas fotos · «mis últimas fotos» | The newest (or oldest) photos and videos, optionally of one album or only photos / videos. |
| `gallery_search` | lee | ✅ Buscar fotos · «busca videos de gatos» | Search the user's photos and videos by what they show or the text inside them, in Spanish or English (e.g. 'perro en la playa', 'recibo… |
| `gallery_stats` | lee | ✅ Cuántas fotos · «cuántas fotos tengo» | Totals: photos, videos, albums, favorites, how many were analysed for search and the most common things. |

### Calculadora (`calc_`)

| Herramienta | Tipo | Intención en Arka | Qué hace |
|---|---|---|---|
| `calc_add` | lee | 🔸 Lucía lo hace por su cuenta · «suma dos más dos» | Add numbers. |
| `calc_cable_history` | lee | ✅ Mediciones de cable · «historial de mediciones de cable» | The saved cable measurements, newest first: date, cable, weight, tare and metres. |
| `calc_cable_meters` | lee | ✅ Metros de cable por peso · «cuántos metros hay en 8 libras de cable Incablable» | Profesiones › Electricidad: how many metres of cable a roll has from its weight: (weight − tare) ÷ weight per metre. Use a saved cable (brand,… |
| `calc_cable_profile_save` | escribe | ✅ Guardar cable · «guarda el cable Incablable de 1 libra por metro» | Save a cable (brand and model/gauge) with its weight per metre, or calibrate it from a sample: sample_m metres weigh sample_weight. The same brand… |
| `calc_cable_profiles` | lee | ✅ Cables guardados · «qué cables tengo guardados» | The saved cables (brand, model/gauge, weight per metre and unit) for calc_cable_meters. |
| `calc_convert_currency` | lee | ✅ Cambio de moneda · «convierte 20 dolares a euros» | Convert money with the latest saved exchange rates (refreshed if older than a day). |
| `calc_convert_units` | lee | ✅ Convertir unidades · «convierte 5 kilómetros a millas» | Convert units: LENGTH, MASS, TEMPERATURE, AREA, VOLUME, SPEED, DATA, TIME (see calc_units). |
| `calc_currencies` | lee | ✅ Monedas · «qué monedas puedo convertir» | Currency codes available for calc_convert_currency and when the rates were updated. |
| `calc_divide` | lee | 🔸 Lucía lo hace por su cuenta · «divide 100 entre 8» | a ÷ b (exact, up to 34 digits). |
| `calc_evaluate` | lee | ✅ Calcular · «cuánto es 25 por 4» | Solve an expression exactly: + - * / (or × ÷ −), %, parentheses, ^, !, √, sin cos tan (degrees), ln, log, π, e. '100+10%' is 110 like a pocket… |
| `calc_history` | lee | ✅ Historial · «historial de la calculadora» | The calculator's history, newest first: what the user (or an AI) calculated. |
| `calc_history_clear` | escribe | ✅ Borrar historial · «borra el historial de la calculadora» | Erase the calculator's history. |
| `calc_led_resistor` | lee | ✅ Resistencia para LED · «qué resistencia necesito para un led azul a 5 voltios» | Profesiones › Electrónica: the series resistor for an LED (Ohm's law, R = (supply − LED) / I). Returns the exact resistance, the nearest standard… |
| `calc_multiply` | lee | 🔸 Lucía lo hace por su cuenta · «multiplica 6 por 7» | Multiply numbers. |
| `calc_percent` | lee | ✅ Porcentaje · «el 15 por ciento de 200» | percent % of a number (e.g. 15 % of 200 = 30). |
| `calc_power` | lee | ✅ Potencia · «2 elevado a 10» | base ^ exponent. |
| `calc_sqrt` | lee | ✅ Raíz cuadrada · «raíz cuadrada de 144» | Square root. |
| `calc_subtract` | lee | 🔸 Lucía lo hace por su cuenta · «resta 3 a 10» | a − b. |
| `calc_type` | escribe | ➖ solo para IA (escribe en la pantalla de la Calculadora (lo pide una IA, no la voz)) | Write an expression on the calculator's screen, as if typed; with equals=true also press «=» (saved in the history). |
| `calc_units` | lee | ✅ Unidades · «qué unidades puedo convertir» | The unit categories and the symbols of each. |
| `calc_voltage_drop` | lee | ✅ Caída de tensión · «caída de tensión de 1500 vatios a 120 voltios en 30 metros con cable 12» | Profesiones › Electricidad: voltage drop on a copper cable (NEC table 8, 75 °C, power factor 1 unless given). Returns current (A), drop (V), voltage… |

### Notas (`notes_`)

| Herramienta | Tipo | Intención en Arka | Qué hace |
|---|---|---|---|
| `folders_create` | escribe | ✅ Nueva carpeta · «crea una carpeta trabajo» | Create a folder. |
| `notes_create` | escribe | 🔸 Lucía lo hace por su cuenta · «anota comprar pan» | Create a note. Give a title, a text or both. Marks: '# ' heading, **bold**, '☐ ' checkbox, '• ' bullet. |
| `notes_delete` | escribe | ✅ Borrar nota · «borra la nota compras» | Send a note to «Recientemente eliminados» (the user can restore it for 30 days). |
| `notes_folders` | lee | ✅ Carpetas · «mis carpetas de notas» | List the folders with how many notes each has. |
| `notes_get` | lee | ✅ Leer nota · «lee la nota receta» | Read one note whole: title, text, folder, pinned, dates and reminder. |
| `notes_list` | lee | ✅ Mis notas · «qué notas tengo» | List notes, pinned first then newest. Optional folder_id (null = «Sin categoría»; omit for all). |
| `notes_move` | escribe | ✅ Mover nota · «mueve la nota compras a la carpeta casa» | Move a note to a folder (null = «Sin categoría»). |
| `notes_pin` | escribe | ✅ Fijar nota · «fija la nota compras» | Pin a note (it shows first) or unpin it. |
| `notes_search` | lee | ✅ Buscar notas · «busca en mis notas receta» | Find notes whose title or text has every word of the query (ignores case and accents). |
| `notes_update` | escribe | ✅ Añadir a nota · «agrega a la nota compras leche» | Change a note's title or text, or add text at its end (append). |
| `tasks_complete` | escribe | ✅ Tarea hecha · «marca la tarea comprar pan como hecha» | Mark a task done, or pending again with done=false. |
| `tasks_create` | escribe | ✅ Nueva tarea · «agrega tarea comprar piñas» | Add a task. |
| `tasks_delete` | escribe | ✅ Borrar tarea · «borra la tarea pagar luz» | Delete a task. |
| `tasks_list` | lee | ✅ Mis tareas · «qué tareas tengo» | List the tasks: pending first, then the done ones. |

### Filem (`files_`)

| Herramienta | Tipo | Intención en Arka | Qué hace |
|---|---|---|---|
| `files_copy` | escribe | ➖ solo para IA (una IA pasa las rutas exactas; Lucía no adivina rutas) | Copy files or folders into folder «to». A taken name gets ' (1)'. |
| `files_create_folder` | escribe | ✅ Nueva carpeta (archivos) · «crea una carpeta facturas en documentos» | Create a folder named «name» inside «path». |
| `files_info` | lee | ➖ solo para IA (una IA pasa la ruta exacta (tras files_list o files_search)) | Describe one file or folder: name, kind, size, items inside, date and category. |
| `files_list` | lee | ✅ Qué hay en… · «qué hay en descargas» | List a folder: folders first, then files. sort: name, date, size or type; descending true/false. |
| `files_move` | escribe | ➖ solo para IA (una IA pasa las rutas exactas; Lucía no adivina rutas) | Move files or folders into folder «to». A taken name gets ' (1)'. |
| `files_read_text` | lee | ➖ solo para IA (una IA lee el texto de un archivo) | Read a text file of up to 256 KB (UTF-8). |
| `files_recent` | lee | ✅ Archivos recientes · «archivos recientes» | The newest files of the phone. |
| `files_rename` | escribe | ✅ Renombrar archivo · «renombra el archivo factura a recibo» | Rename a file or folder (same place). |
| `files_search` | lee | ✅ Buscar archivo · «busca el archivo factura» | Find files whose name has every word of the query (no case, no accents), newest first. Optional category and folder to search under. |
| `files_storage` | lee | ✅ Espacio libre · «cuánto espacio me queda» | Free and total space, and the size and count of each category. |
| `files_trash` | escribe | ✅ Borrar archivo · «borra el archivo factura» | Send a file or folder to Filem's trash (the user can restore it for 30 days). |

### Brújula (`compass_`)

| Herramienta | Tipo | Intención en Arka | Qué hace |
|---|---|---|---|
| `compass_heading` | lee | ✅ Dirección · «hacia dónde estoy mirando» | Where the phone points: degrees clockwise from magnetic north (and true north when the position is known), the direction's name, the sensor's… |
| `compass_location` | lee | ✅ Dónde estoy · «dónde estoy» | The phone's latitude and longitude, decimal and in degrees-minutes-seconds, with the accuracy in metres. Fails with NO_PERMISSION if the user has… |
| `compass_points` | lee | ✅ Mis puntos · «qué lugares tengo guardados en la brújula» | The points saved in Brújula («Mis lugares»), in order: number, name, latitude and longitude (decimal and degrees-minutes-seconds), where each sits… |
| `compass_route` | lee | ✅ Distancia a un punto, Distancia entre puntos, Ruta de mis puntos · «la ruta de mis lugares» | Distance and direction (degrees from true north and its name) between saved points. Without arguments: the whole route through every point in the… |

### Nivel (`level_`)

| Herramienta | Tipo | Intención en Arka | Qué hace |
|---|---|---|---|
| `level_calibration` | lee | ✅ Calibración · «cómo está calibrado el nivel» | The zero the user set with «Calibrar»: offsets in degrees (0 and calibrated=false when never set). |
| `level_measurements` | lee | ✅ Mediciones · «mis mediciones» | Measurements the user saved (newest first): mode level/plumb/incline, x and y in degrees, date. |
| `level_reading` | lee | ✅ ¿Está nivelado? · «está nivelado» | The phone's live tilt: x (left-right) and y (top-bottom) in degrees after calibration, the slope in a unit, and is_level (both within… |

### Reloj (`clock_`)

| Herramienta | Tipo | Intención en Arka | Qué hace |
|---|---|---|---|
| `clock_alarm_create` | escribe | 🔸 Lucía lo hace por su cuenta · «pon una alarma a las 7 y media» | Creates an alarm that is on. Without days and date it rings once at the next «time». |
| `clock_alarm_delete` | escribe | ✅ Borrar alarma · «borra la alarma de las 7» | Deletes an alarm. |
| `clock_alarm_enable` | escribe | ✅ Encender/apagar alarma · «apaga la alarma de las 7» | Switches an alarm on or off. |
| `clock_alarms` | lee | ✅ Mis alarmas · «qué alarmas tengo» | The phone's alarms: id, time (24 h, phone's local time), enabled, repeat days, date, label, snooze and when each rings next. |
| `clock_next_alarm` | lee | ✅ Próxima alarma · «¿Cuál es mi próxima alarma?» | The alarm that rings next and how long until then (alarm null when none is on). |
| `clock_world_time` | lee | ✅ Hora en… · «qué hora es en Madrid» | The current time and date in a city (e.g. «Madrid», «Tokio») or IANA time zone (e.g. «Europe/Madrid»), and the difference with the phone. |

### Calendario (`calendar_`)

| Herramienta | Tipo | Intención en Arka | Qué hace |
|---|---|---|---|
| `calendar_day` | lee | ✅ Agenda del día · «qué tengo mañana» | One day: its events and the national holiday, if any. |
| `calendar_event_create` | escribe | ✅ Nuevo evento · «crea un evento dentista mañana a las 3 de la tarde» | Creates an event. Without «end» it lasts an hour (all day: that day). «important» makes it a «Día importante» (birthday, anniversary): all day and… |
| `calendar_event_delete` | escribe | ✅ Borrar evento · «cancela la cita del dentista» | Deletes an event (every repetition). |
| `calendar_event_move` | escribe | ✅ Posponer · «pospón la reunión con Ana para el viernes a las 4» | Moves (postpones) an event to another day and, optionally, another start time. It keeps its length, repetition, reminder, place and notes. |
| `calendar_events` | lee | ✅ Esta semana · «qué tengo esta semana» | Events between two dates (both included, up to $MAX_DAYS days), repeating events expanded, by start; optionally only those whose title, place or… |
| `calendar_holidays` | lee | ✅ Feriados · «próximos feriados» | Ecuador's national holidays of a year (empty when the user hid them). |

### Inicio (`launcher_`)

| Herramienta | Tipo | Intención en Arka | Qué hace |
|---|---|---|---|
| `launcher_apps` | lee | ✅ Mis apps · «qué apps tengo» | Apps that can be opened on the phone, A to Z: name, package, whether it is a family app (and its MCP module, reachable through Gateway Hub), in the… |
| `launcher_card_set` | escribe | ✅ Mostrar u ocultar tarjeta · «oculta la tarjeta de notas» | Shows or hides a card of «Hoy» and/or moves it to a position (0 = top). |
| `launcher_cards` | lee | ✅ Tarjetas de Hoy · «qué tarjetas tiene inicio» | The cards of «Hoy», in order: id (clock, calendar, notes, documents, frequent, recent or app:<package>), whether each is shown, and its status: live… |
| `launcher_dock` | lee | ✅ Mi dock · «qué hay en mi dock» | The apps in the dock at the bottom of the home screen, in order (up to ${Dock.MAX}). |
| `launcher_dock_add` | escribe | ✅ Añadir al dock · «pon Clima en el dock» | Adds an app to the end of the dock (nothing when it is already there). |
| `launcher_dock_remove` | escribe | ✅ Quitar del dock · «quita Clima del dock» | Removes an app from the dock (the app stays installed). |
| `launcher_today` | lee | ✅ Resumen de hoy · «dame el resumen de hoy» | The user's day as Inicio's «Hoy» shows it: one card per family app that has something to say (e.g. Reloj: the next alarm; Calendario: today's… |

### Grabadora (`rec_`)

| Herramienta | Tipo | Intención en Arka | Qué hace |
|---|---|---|---|
| `rec_audio` | escribe | ➖ solo para IA (audio por partes para que un modelo lo transcriba) | The audio of one recording, so it can be transcribed: its date and time, length and size, and the .m4a (AAC) as base64 in parts (join parts 1…parts… |
| `rec_get` | lee | ✅ Detalles de grabación · «detalles de la grabación reunión» | One recording's details: file name, folder, size, date, length and its flags (seconds from the start). |
| `rec_list` | lee | ✅ Mis grabaciones · «mis grabaciones» | The phone's recordings, newest first: id, name, date and time (phone's local time), length (seconds and h:mm:ss), size (bytes and «3,20 MB») and how… |
| `rec_rename` | escribe | ✅ Renombrar grabación · «renombra la grabación reunión a junta» | Renames a recording (the file keeps the .m4a ending). If another one has that name, «(2)» is added. |
| `rec_transcribe` | escribe | ✅ Transcribir grabación · «transcribe la grabación reunión» | Asks Arka to write one recording down on the phone (no internet). It takes a while: read the result later with rec_transcript. NO_ARKA if Arka is… |
| `rec_transcript` | lee | ✅ Texto de grabación · «qué dice la grabación reunión» | The text of one recording, written by Arka on the phone (Whisper): status (NONE, WAITING, WORKING with progress 0–1, DONE, FAILED, NO_MODEL,… |

### QR (`qr_`)

| Herramienta | Tipo | Intención en Arka | Qué hace |
|---|---|---|---|
| `qr_create` | escribe | ✅ Crear código QR · «crea un qr con el texto feliz cumpleaños Ana» | Like qr_make, and keeps the code in the phone's history (when the user keeps a history). |
| `qr_delete` | escribe | ➖ solo para IA (un elemento del historial por id (tras qr_history)) | Deletes one code from the history. |
| `qr_history` | lee | ✅ Últimos QR · «últimos qr» | Codes read and made on the phone, newest first. |
| `qr_item` | lee | ➖ solo para IA (un elemento del historial por id (tras qr_history)) | One code of the history: its full text, what it holds (fields) and, for links, the real site and warnings. «image» adds the QR picture. |
| `qr_make` | lee | ➖ solo para IA (una IA pide el dibujo de un código) | Makes a QR code picture (PNG) for a text, link, Wi‑Fi, contact, phone, email, SMS or calendar event, without saving it. |
| `qr_parse` | lee | ➖ solo para IA (una IA le pasa el texto de un código para entenderlo) | Looks inside the text of a code without saving it: kind, fields and link warnings. Nothing is opened. |

### Clima (`weather_`)

| Herramienta | Tipo | Intención en Arka | Qué hace |
|---|---|---|---|
| `weather_forecast` | lee | ✅ Pronóstico · «va a llover mañana» | The forecast of a saved place: by day (up to 7) and by hour (up to 48). Metric units, local time of the place. |
| `weather_now` | lee | ✅ Clima ahora · «qué temperatura hace ahora» | The weather now at a saved place: temperature, feels like, sky, humidity, wind, UV, today's max/min, rain chance and tips (umbrella, sunscreen…).… |
| `weather_place_add` | escribe | ➖ solo para IA (necesita las coordenadas de weather_search; por voz se busca y se guarda en Clima) | Saves a place in Clima (from weather_search). |
| `weather_place_remove` | escribe | ✅ Quitar lugar · «quita Quito del clima» | Removes a saved place. |
| `weather_places` | lee | ✅ Mis lugares · «mis lugares del clima» | The places saved in Clima, in order, and which one is shown. |
| `weather_search` | lee | ✅ Buscar lugar · «busca Cuenca en el clima» | Looks for places by name (Open‑Meteo), to add one with weather_place_add. |

### Redes (`network_`)

| Herramienta | Tipo | Intención en Arka | Qué hace |
|---|---|---|---|
| `network_channel_health` | lee | ✅ Salud del canal · «cuál es el mejor canal para mi router» | «Salud del canal»: every usual Wi‑Fi channel of a band with how many networks use it, how busy it is (load 0–100) and its grade… |
| `network_latency` | lee | ✅ Latencia · «cuál es mi ping» | Latency recorded while «Señal» or «Latencia de red» was open: to the router (local network), to Internet (speed.cloudflare.com) and to the hosts the… |
| `network_latency_test` | escribe | ✅ Medir latencia · «mide la latencia» | Measures latency now: [count] rounds to the router and to speed.cloudflare.com (a few KB of data). |
| `network_signal` | lee | ✅ Señal del Wi‑Fi · «qué tal mi señal» | The connected Wi‑Fi's signal now (dBm, band and channel width, link speed down/up) with its readings of the last minutes (taken every ~2 s while… |
| `network_speed_history` | lee | ✅ Pruebas anteriores · «mis pruebas de velocidad» | The speed tests made, newest first: download and upload in Mbps, ping and jitter in ms, and what the connection is good for. |
| `network_speed_result` | lee | ➖ solo para IA (una prueba por id (tras network_speed_history)) | One speed test by its id (from network_speed_history). |
| `network_speed_test` | escribe | ✅ Medir velocidad · «mide la velocidad de internet» | Runs a speed test now (about 20 seconds; uses up to 120 MB, 30 MB on mobile data with data saver) and keeps it. |
| `network_status` | lee | ✅ Mi conexión · «cómo está mi conexión» | How the phone is connected now: Wi‑Fi (name, signal, band, channel, speed of the link) or mobile data, local addresses, router and DNS; for Wi‑Fi… |
| `network_wifi_nearby` | lee | ✅ Wi‑Fi cercanas · «qué redes wifi hay cerca» | Wi‑Fi networks seen nearby (name, signal, band, channel, channel width, security) and, for the phone's Wi‑Fi, a calmer channel to set on the router. |

### Cámara (`camera_`)

| Herramienta | Tipo | Intención en Arka | Qué hace |
|---|---|---|---|
| `camera_recent` | lee | ✅ Últimas fotos (Cámara) · «mis últimas fotos de la cámara» | Photos and videos made with Cámara, newest first (names and times; the images stay in the gallery). |
| `camera_settings` | lee | ✅ Ajustes de la cámara · «cómo está configurada la cámara» | The camera's settings: mode, flash, self-timer, photo ratio, HDR, colour style, watermark, video quality and stabilizer, grid, shutter sound. |
| `camera_settings_set` | escribe | ✅ Ajustes de cámara, Flash, Temporizador de cámara · «activa la marca de agua» | Changes some settings for the next photos and videos (only those given). |
| `camera_shot` | lee | ➖ solo para IA (una foto o video por id (tras camera_recent)) | One photo or video made with Cámara. |

### Teléfono (`phone_ · contacts_`)

| Herramienta | Tipo | Intención en Arka | Qué hace |
|---|---|---|---|
| `contacts_birthdays` | lee | ✅ Cumpleaños · «quién cumple años esta semana» | Birthdays coming up, soonest first, with the age they turn when the year is known. |
| `contacts_create` | escribe | ✅ Nuevo contacto · «crea un contacto Ana López con el número 0991234567» | Creates a contact in the phone. |
| `contacts_favorite` | escribe | ✅ Contacto favorito · «marca a Ana como favorita» | Marks or unmarks a contact as favourite. |
| `contacts_favorites` | lee | ✅ Favoritos · «mis contactos favoritos» | The contacts marked as favourites. |
| `contacts_get` | lee | ➖ solo para IA (un contacto por id (tras contacts_search)) | One contact: numbers, emails, company, birthday, address, note and the kinds of account it is saved in. |
| `contacts_search` | lee | ✅ Número de… · «cuál es el número de Ana» | Finds contacts by name (any word, accents ignored), number (Ecuador's 0… and +593… match) or email. |
| `phone_call` | lee | ➖ solo para IA (una llamada concreta del registro, por id) | One call by its id. |
| `phone_call_request` | escribe | 🔸 Lucía lo hace por su cuenta · «llama a Luis» | Asks the user to call a number: a notification on the phone that opens the dialer. The AI never dials. |
| `phone_calls` | lee | ✅ Últimas llamadas · «mis últimas llamadas» | The phone's recent calls, newest first (number, saved name, incoming/outgoing/missed, time, duration, and sim 1/2 on dual-SIM phones). |
| `phone_missed` | lee | ✅ Perdidas · «tengo llamadas perdidas» | Missed calls since a day (default today). |

### SMS (`sms_`)

| Herramienta | Tipo | Intención en Arka | Qué hace |
|---|---|---|---|
| `sms_messages` | lee | ✅ Leer conversación · «lee los mensajes de Ana» | The messages of one conversation, newest last. |
| `sms_search` | lee | ✅ Buscar mensajes · «busca mensajes de banco» | Messages containing some words (accents ignored), newest first. |
| `sms_send_request` | escribe | 🔸 Lucía lo hace por su cuenta · «manda un mensaje a Ana que llego en 10 minutos» | Proposes a message: the phone shows it with «Enviar»; nothing is sent until the user taps it. |
| `sms_threads` | lee | ✅ Conversaciones · «mis conversaciones» | Conversations, newest first: who (saved name or number), the last message and how many are unread. |
| `sms_unread` | lee | ✅ Sin leer · «tengo mensajes sin leer» | Unread received messages. |
