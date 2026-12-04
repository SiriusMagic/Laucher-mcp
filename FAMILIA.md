# La familia: contrato común

Lo que comparten todas las apps (Stone, Luma, Calculadora, Notas, Filem, Brújula, Nivel, Reloj, Calendario, Inicio…),
para que cualquier IA las use igual y cualquier agente pueda crear una nueva sin adivinar. Inicio es la casa de la
familia: las reconoce por este contrato y las muestra juntas.

## 1. Identidad
- Paquete `com.zirakusa.<app>`; nombre corto en español (`Reloj`, `Calendario`).
- Firma: la de depuración del entorno (Gateway Hub reconoce al mismo desarrollador). Huella, cómo usarla desde otro
  entorno (GPT/Codex) y la lista de repos: [`GUIA-AGENTES.md`](GUIA-AGENTES.md).
- Kotlin + Compose, misma cadena de herramientas (AGP, Kotlin, BOM de Compose, OkHttp) en todas; se actualizan juntas.

## 2. Ser encontrada (Gateway Hub e Inicio)
En la actividad principal:
```xml
<intent-filter>
    <action android:name="com.zirakusa.gatewayhub.action.APP" />
    <category android:name="android.intent.category.DEFAULT" />
</intent-filter>
<meta-data android:name="com.zirakusa.gatewayhub.module" android:value="<modulo>_" />
<meta-data android:name="com.zirakusa.gatewayhub.link" android:value="${applicationId}.hublink" />
```
Ser encontrada no enciende nada. El módulo es el prefijo de sus herramientas (`clock_`, `calendar_`, `launcher_`…).

## 3. Gateway único: Conexión IPC con Gateway Hub
- **Arka es la única puerta hacia fuera.** Las apps no abren puertos, no tienen relay, enlace público ni tokens: sus
  herramientas solo llegan a Arka por **IPC nativo de Android**. Lo externo (un túnel o un cliente en el PC) entra por el
  puente MCP de Arka (`127.0.0.1:8765`, apagado de fábrica, con token Bearer) y Arka lo reparte por IPC.
- Todo vive en el módulo `familia` › `hub` (nunca se copia a mano): `HubIpcProvider` (el proveedor de cada app; la app
  solo implementa `run(request)`), `HubIpc` (interruptor y reglas), `HubSession` (firma) y `HubLog` (historial).
  Página compartida `FamiliaPage.HUB` «Conexión IPC con Gateway Hub»: un interruptor, el indicador de seguridad, «Ir al
  Hub» y la actividad reciente. En Ajustes, `FamiliaMcp(…, ipc = true)`.
- Cerraduras del canal de herramientas `content://${applicationId}.hublink`, todas necesarias: permiso
  `com.zirakusa.gatewayhub.permission.LINK` (`signature`); quien llama es **el paquete oficial de Arka**
  (`HubIpc.ARKA`) con la misma firma; el interruptor de la app (apagado de fábrica; `connect` desde Arka lo enciende,
  el toque allí es el consentimiento); y, desde que Arka abre sesión (`handshake` con 32 bytes aleatorios, solo en
  memoria), cada `tool` lleva `nonce`, `at` y `mac` = HMAC-SHA256 y la respuesta vuelve firmada. MAC mala → `BAD_MAC`,
  más de 60 s → `STALE`, nonce repetido → `REPLAY`, sin sesión tras reiniciar → `NO_SESSION` (Arka abre otra).
- Métodos: `status` (`ipc`, `remote`, `session`), `connect`, `disconnect`, `handshake`, `tool`, `access_log`; `link`
  responde `IPC_ONLY`. Otros canales con firma entre apps (la bandeja de Notas, Reloj→Filem…) siguen abiertos a
  cualquier app de la familia con la misma firma.
- **Historial** (`HubLog`): cada llamada (cuándo, quién, 200/401/403, «tools/call nombre», ms). Nunca argumentos ni
  respuesta. Las últimas 200, fuera de copias. Arka lo lee con `access_log` → `{"v":2,"log":[…]}`.
- Migradas: **todas** las apps con herramientas (Calculadora 0.12.0, Stone 1.8.0, Stone Video 0.8.0, SMS 0.6.0,
  Teléfono 0.9.0, Reloj 0.8.0, Calendario 0.8.0, Notas 0.11.0, Clima 0.6.0, Cámara 0.8.0, QR 0.7.0, Redes 0.8.0,
  Brújula 0.6.0, Nivel 0.6.0, Filem 0.10.0, Luma 0.12.0, Grabadora 0.7.0, Inicio 0.11.0). Stone y Stone Video no usan el
  módulo `familia`: llevan una copia de `hub` en `automation/ipc` y `HubSession` en `:core`. Ninguna abre puertos ni usa
  el relay; las que lo hacían borran al actualizarse el token y la clave del relay que guardaban.
- Herramientas: nombres `<modulo>_<verbo>`, argumentos con esquema estricto (`additionalProperties: false`), errores
  con código en `structuredContent.error.code`: `BAD_ARGUMENT`, `NOT_FOUND`, `READ_ONLY`, `UNKNOWN_TOOL` y los propios.
  Las que cambian algo no se listan a un token de solo lectura (los permisos de cada IA se ponen en el hub).
- Cada herramienta lleva prueba en `McpTest`: lista, llamada correcta, argumentos malos y «no encontrado»; y su intención
  en Arka (§13, [`MCP-MAPA.md`](MCP-MAPA.md)).
- Un ajuste de privacidad propio de una app (p. ej. Grabadora › «Dejar que la IA escuche las grabaciones») vive en
  sus Ajustes, nunca en Arka.

## 4. Código
- `data/`: reglas puras, sin Android, con pruebas. `ui/`: un único estado (`…State`) y pantallas que solo pintan.
- Ajustes tipados sobre `KeyValues` (mapa en pruebas, preferencias en la app).
- Capturas con Roborazzi en `ScreenshotsTest` (fecha y hora fijas).
- Texto visible en `values` (español) y `values-en`. Colores desde el objeto de colores del tema.
- Los Ajustes comunes salen del módulo `familia` (§11); nunca se copian a mano.
- Pantallas de unas 150 líneas como mucho.

## 5. Privacidad
- Sin anuncios ni estadísticas. `allowBackup=false` y reglas que excluyen todo de las copias.
- Sin permiso de internet salvo lo propio de la app (Clima: Open‑Meteo; Redes: prueba de velocidad y latencia;
  Calculadora: tasa de cambio). Nada sale hacia Arka si la persona no enciende la conexión IPC de esa app.

## 6. Versiones
- `versionCode` y `versionName` suben juntos; el APK firmado se copia a `android/<App>-<versión>.apk` (se borra el
  anterior) y se anota en `CHANGELOG.md`. Pruebas, lint sin avisos y `assembleRelease` antes de cada versión.

## 7. Resumen de familia (la pantalla «Hoy» de Inicio)
Una app puede contar en una tarjeta qué tiene ahora (Reloj: próxima alarma; Calendario: eventos de hoy):
```xml
<permission android:name="com.zirakusa.family.permission.SUMMARY" android:protectionLevel="signature"
    android:label="@string/summary_permission" />
<!-- en la actividad principal, junto al módulo de Gateway Hub -->
<meta-data android:name="com.zirakusa.family.summary" android:value="${applicationId}.summary" />
<provider android:name=".SummaryProvider" android:authorities="${applicationId}.summary"
    android:exported="true" android:permission="com.zirakusa.family.permission.SUMMARY" />
```
- `call("summary")` devuelve un `Bundle`: `title` (texto), `lines` (`ArrayList<String>`, hasta 5 líneas cortas) y
  `empty` (lo que se muestra si no hay líneas). Nada más: ni datos crudos ni identificadores.
- Solo responde a apps firmadas por el mismo desarrollador (permiso de firma y `checkSignatures` en el proveedor).
- Las líneas salen de una función pura con prueba (`SummaryLines`). La autoridad debe empezar por el paquete de la app.
- Lo usan Reloj 0.2.0, Calendario 0.2.0, Notas 0.5.0 y Filem 0.4.0. Si no hay líneas, el texto `empty` (por
  defecto «No tienes pendientes»). Inicio también lo ofrece a la IA con `launcher_today`.

## 8. Registro de prefijos (únicos)
Gateway Hub reconoce de qué app es un token por su prefijo, así que **nunca se repite**. Antes de crear una app, añade
aquí el suyo:

| Prefijo | App | Módulo del hub |
|---|---|---|
| `stn_` | Stone | `music_` |
| `lum_` | Luma | `gallery_` |
| `cal_` | Calculadora | `calc_` |
| `not_` | Notas | `notes_` |
| `fil_` | Filem | `files_` |
| `bru_` | Brújula | `compass_` |
| `niv_` | Nivel | `level_` |
| `rel_` | Reloj | `clock_` |
| `cld_` | Calendario (desde 0.3.0; antes `cal_`, repetido) | `calendar_` |
| `ini_` | Inicio | `launcher_` |
| `grb_` | Grabadora | `rec_` |
| `stv_` | Stone Video (desde 0.4.0; antes `stn_`, repetido) | — |
| `qrc_` | QR | `qr_` |
| `cli_` | Clima | `weather_` |
| `red_` | Redes (Analizar redes) | `network_` |
| `con_` | Contactos | `contacts_` |
| `cam_` | Cámara | `camera_` |
| `tel_` | Teléfono | `phone_` |
| `sms_` | SMS | `sms_` |


## 9. Seguridad del token del propietario del hub
`HUB_TOKEN` es el único secreto que elige una persona y abre el hub y, a través de él, los teléfonos. Desde Gateway Hub
0.0.3 el hub no abre con un token débil (menos de 32 caracteres, poca variedad o secuencias). Créalo con
`openssl rand -base64 32 | npx wrangler secret put HUB_TOKEN`. Los tokens de las apps son siempre aleatorios (256 bits).

## 10. Órdenes entre apps (Asistente)
El Asistente (en la app de Gateway Hub) habla con las apps como lo haría cualquier asistente de Android. Cada app acepta
las **órdenes estándar** que le tocan y, cuando no hay una estándar, la **orden de la familia**:

| Orden | Quién la acepta | Qué hace |
|---|---|---|
| `android.media.action.MEDIA_PLAY_FROM_SEARCH` (`query` vacío = aleatorio) | Stone | Reproduce: todo en aleatorio, o lo que coincida con `query` |
| `com.zirakusa.family.action.PLAY_RECOMMENDED` | Stone | Reproduce las recomendaciones del día |
| `android.intent.action.SET_ALARM` / `SET_TIMER` (`EXTRA_SKIP_UI`) | Reloj | Crea la alarma o el temporizador |
| `android.intent.action.DIAL` (`tel:`) | Teléfono | Abre el número en el teclado; la persona pulsa «Llamar» |
| `android.intent.action.SENDTO` (`smsto:`, `sms_body`) | SMS | Abre la conversación con el texto; la persona pulsa «Enviar» |
| `android.media.action.STILL_IMAGE_CAMERA` | Cámara | Abre la cámara (nunca dispara sola) |

Reglas:
- Las órdenes de la familia (`com.zirakusa.family.action.*`) se declaran en una actividad con
  `android:permission="com.zirakusa.family.permission.ACT"` (firma): solo las apps firmadas por el mismo desarrollador
  pueden enviarlas. La app que las envía también usa ese permiso; cualquiera de las dos lo declara.
- Llamar, enviar y fotografiar **siempre** terminan en un toque de la persona.
- El Asistente lee los resúmenes de §7 para responder («¿qué tiempo hace?», «¿qué tengo hoy?»).
- Si una app aún no acepta una orden, el Asistente la abre y sigue: nada se rompe con versiones viejas.

## 11. Ajustes compartidos (módulo `familia`)
Todas las apps (también Tienda) llevan los mismos Ajustes de Stone, con el **mismo código**: el módulo Gradle
`android/familia` (paquete `com.zirakusa.familia`). El original vive aquí, en Inicio (`android/familia`), y se copia a
cada app con `python3 tools/sync_familia.py` (`--check` dice cuáles están desactualizadas; con nombres de repo, solo esas).
**Nunca se edita la copia de otra app.**

| En Ajustes | Qué es |
|---|---|
| Personalización › **Temas y personalización** | Página propia: vista previa, el tema de la app (`ThemeChoices`), su acento más **«Mío»** (paleta y mezclador de Stone, `AccentChoices`), **tamaño de letra**, icono y «Restablecer personalización» (`LookPage`). |
| Personalización › **Pantalla inmersiva** | Oculta las barras del sistema en toda la app (apagada de fábrica). |
| Personalización › **Idioma** | Los idiomas que la app trae completos (es y en; Calculadora, los seis). `Languages.wrap` en `attachBaseContext`. |
| Sistema › **Conexión IPC con Gateway Hub** | Interruptor, «Ir al Hub» y últimas llamadas (§3). Tienda no lo tiene. |
| Ayuda › **Opiniones y sugerencias** | Formulario de Stone (reportar, sugerir, opinar, capturas) y **Agitar para reportar** (encendido de fábrica; abre «Reportar error» con la captura). Nada se envía solo. |
| Ayuda › **Sobre \<App\>** | Icono, versión, Calificarnos (GitHub), privacidad (el texto de la app + el común), términos y licencias. |

Cómo se conecta una app:
1. `include(":familia")` y `implementation(project(":familia"))` (lo hace el script; las pruebas del módulo corren con
   `:app:testDebugUnitTest`).
2. El tema de la app envuelve su contenido con `FamiliaHost(FamiliaApp(nombre, versión, repo, privacidad), FamiliaColors(…))`
   y llama a `Familia.loadOnce`. Sus colores de acento pasan por `Familia.accent / onAccent / deep` («Mío»).
3. `MainActivity.attachBaseContext` usa `Languages.wrap`.
4. Ajustes pinta `FamiliaSettingsRows({ page = it }, FamiliaMcp(…))` y, con una página abierta, `FamiliaPageScreen` con
   `LookPage` (las piezas propias de la app van en sus huecos).
5. Una pantalla donde agitar no debe abrir nada (una alarma sonando) implementa `FamiliaQuiet`.
- Los ajustes compartidos viven en las preferencias `familia` (fuera de copias, como todo). La captura de «Agitar para
  reportar» queda en la caché de la app (las 5 últimas) y solo sale si la persona comparte el reporte.

## 12. Texto con IA a través de Arka (`transform_text`)
Ninguna app de la familia tiene modelos, proveedores ni claves propios: piden el texto a Arka por IPC.

- **Dónde:** `content://com.zirakusa.gatewayhub.text` (Arka Prueba: `com.zirakusa.gatewayhub.prueba.text`),
  `ContentResolver.call(método, arg)`. Métodos: `transform_text` (arg = petición JSON; devuelve `response` = respuesta
  JSON) y `cancel` (arg = `request_id`). Llamar siempre fuera del hilo principal y con tiempo límite.
- **Quién:** permiso `ACT` y exactamente la firma de Arka, comprobados en cada llamada (Android no comprueba nada en
  `call`). Cada `source` va unido a su paquete (`notes` → `com.zirakusa.notas`); otro paquete recibe `PERMISSION_DENIED`.
- **Petición:** `{"action":"transform_text","request_id","source","operation","style","language","input":{"text"},
  "instructions","options":{"preserve_meaning","preserve_quantities","preserve_units","list_marker","attempt"}}`.
  `operation`: `improve`, `rewrite`, `organize`, `summarize`, `expand`, `correct`, `custom` (exige `instructions`).
  `style`: `neutral`, `technical`, `colloquial`. `attempt` > 0 es «Regenerar». Texto hasta 20 000 caracteres.
- **Respuesta:** `status`, `code`, `text`, `engine` (`rules`, `local_model` o `external_api`), `engine_name`,
  `tracking_id`, `request_id`, `message`, `elapsed_ms`. Estados: `SUCCESS`, `NO_MODEL_AVAILABLE`, `MODEL_ERROR`,
  `QUOTA_EXCEEDED`, `TIMEOUT`, `CANCELLED`, `INVALID_REQUEST`, `INVALID_JSON`, `PERMISSION_DENIED`.
- **Arka elige el motor:** reglas propias → modelo local descargado → API externa configurada en Arka. Ninguna respuesta
  sale si cambia cantidades, unidades o marcadores `{…}`, o si añade números (`TextIntegrity`).
- **La app** muestra una vista previa y solo cambia su contenido cuando la persona acepta. Registros: solo ids,
  operación, tamaños, estado, motor y tiempos; nunca el texto.

## 13. Cada función, su herramienta y su intención
- **Toda función nueva de una app llega con su herramienta MCP** (`<modulo>_<verbo>`, con su prueba en `McpTest`: lista,
  llamada correcta, argumentos malos y «no encontrado») **y su intención en Arka** (una `Skill` en `FamilySkills` o
  `MoreSkills`, una frase en `Examples.tools` y su línea en `AllToolsTest`), en la misma tanda de trabajo.
- Si una función no debe tenerla (la IA nunca hace fotos, ni graba, ni marca, ni envía sin un toque…), se escribe el
  motivo en [`MCP-MAPA.md`](MCP-MAPA.md). Una herramienta pensada solo para otra IA (leer por id, audio por partes)
  se anota en `NOT_FOR_VOICE` de `tools/mcp_map.py`.
- Lo que cambia algo pide token de lectura y escritura (`READ_ONLY` si no) y, por voz, Lucía pregunta antes (`confirm`).
- Tras cada versión: `python3 tools/mcp_map.py` (reescribe el mapa) y `python3 tools/mcp_map.py --check` (falla si
  alguna herramienta no tiene intención). En el mapa, la tabla «Funciones de cada pantalla que aún no tienen
  herramienta» es la lista de trabajo: al hacer una, se quita de ahí.
