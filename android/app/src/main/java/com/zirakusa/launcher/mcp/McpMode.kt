package com.zirakusa.launcher.mcp

import android.content.Context
import android.os.Handler
import android.os.Looper
import androidx.core.content.edit
import com.zirakusa.launcher.PhoneApps
import com.zirakusa.launcher.BuildConfig
import com.zirakusa.launcher.data.Cards
import com.zirakusa.launcher.data.Settings
import com.zirakusa.launcher.data.Slot
import com.zirakusa.launcher.data.Usage
import com.zirakusa.launcher.data.SharedValues

/**
 * This app's tools for Arka (Gateway Hub), answered on the phone over Android IPC only (FAMILIA.md §3): no server, port,
 * relay or stored token. [HubLinkProvider] (module `familia` › hub) checks it is Arka, the switch and the signature.
 */
object McpMode {
    /** Called on the main thread after a tool changed the dock or «Hoy», so the screen reloads them. */
    var onChanged: () -> Unit = {}

    private var prefs: android.content.SharedPreferences? = null
    /** The handler's key, made fresh in memory each start: it never leaves the app (Arka is checked by `familia` › hub). */
    private val token = Token(Token.secret())

    fun load(context: Context) {
        if (prefs != null) return
        val app = context.applicationContext
        val p = app.getSharedPreferences("mcp", Context.MODE_PRIVATE)
        prefs = p
        // The old Modo MCP kept a hub token, the relay key and the device id here: gone with it.
        p.edit { listOf("arka", "relay", "device", "redirect", "tokens", "enabled").forEach(::remove) }
        data = LiveData(app)
    }

    private var data: LauncherData? = null

    /** One JSON-RPC request from Arka (through [HubLinkProvider]). Null before [load]. */
    fun local(body: String): String? {
        val d = data ?: return null
        return kotlinx.coroutines.runBlocking {
            McpHandler({ listOf(token) }, d, BuildConfig.VERSION_NAME).handle("POST", "/mcp", mapOf("Authorization" to "Bearer ${token.secret}"), emptyMap(), body).body
        }
    }

}

/** The real data for the tools: the phone's apps and the same preferences as the screens; a change is shown at once. */
class LiveData(private val context: Context) : LauncherData {
    private val settings = Settings(SharedValues(context))
    private val main = Handler(Looper.getMainLooper())
    override fun apps() = PhoneApps.list(context)
    override fun dock() = settings.dock.orEmpty()
    override fun setDock(keys: List<String>) { settings.dock = keys; main.post { McpMode.onChanged() } }
    override fun hidden() = settings.hidden
    override fun cards() = PhoneApps.summaries(context, apps())
    override fun frequent() = Usage.frequent(settings.counts, apps(), settings.hidden)
    override fun slots() = Cards.layout(settings.layout, apps())
    override fun setSlots(slots: List<Slot>) { settings.layout = slots; main.post { McpMode.onChanged() } }
}
