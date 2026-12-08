// MainActivity-nav-patch.kt — ITEM #261 (2026-12-08)
// Roya Media 1.2.10.11 — light-theme white bar under the dock.
//
// PROBLEM (user screenshot 2026-12-08 13:44, light theme):
//   Below the dock there is a white strip (the Android navigation-bar /
//   gesture area). The WebView cannot paint below its own viewport, so no
//   HTML/CSS fix can colour it: the *native* window background and the
//   navigation-bar colour were left at the Android default (white in light
//   theme). The JS side already calls setBars(isLight) on every theme
//   change and every view change (rmThemeApply / rmSyncBars), but setBars
//   only flips the bar *icons* — it never set navigationBarColor.
//
// FIX — add this to MainActivity (the native source is not in the GitHub
// repo, only the built APK is; apply this in the Android project and
// rebuild). The JS side (index.html 1.2.10.11) already calls the new
// bridge method setNavBarColor("#f4f6fa" | "#000000"); nbCall() no-ops on
// builds without it, so the HTML is safe to ship first.
//
//   Light theme: window bg + nav bar = #f4f6fa  (same as --bg)
//   Dark theme:  window bg + nav bar = #000000 (same as --bg)
//   navigationBarDividerColor = TRANSPARENT (no divider line)
//   Status bar stays TRANSPARENT (existing patch-1208sb) — untouched.

import android.graphics.Color
import android.graphics.drawable.ColorDrawable
import androidx.core.view.WindowInsetsControllerCompat

// --- 1. Add to MainActivity -------------------------------------------------
private fun themeBgColor(isLight: Boolean): Int =
    if (isLight) Color.parseColor("#f4f6fa") else Color.parseColor("#000000")

private fun syncNavBar(isLight: Boolean) {
    val bg = themeBgColor(isLight)
    window.setBackgroundDrawable(ColorDrawable(bg))
    window.navigationBarColor = bg
    window.navigationBarDividerColor = Color.TRANSPARENT
    // Nav-bar button/gesture icons: dark icons on the light bar, light on dark.
    WindowInsetsControllerCompat(window, window.decorView)
        .isAppearanceLightNavigationBars = isLight
}

// --- 2. Wire it into the existing theme paths ------------------------------
// In setBars(isLight) — JS already calls this on theme change AND on every
// view change (rmSyncBars), so the nav colour can never go stale:
//     fun setBars(isLight: Boolean) {
//         ... existing icon-appearance code ...
//         syncNavBar(isLight)          // <-- ADD
//     }
//
// In applyThemeNow() / syncWindowBg() (onCreate + onResume) — so a cold
// start and a return from Recents also get the right colour before the
// WebView paints:
//     syncNavBar(isLightTheme())      // <-- ADD (resolve from the same
//                                      //     source setThemeMode() uses)

// --- 3. Add to the JS bridge (RellNative / NativeBridge) -------------------
/*
@JavascriptInterface
fun setNavBarColor(hex: String) {
    val color = try { Color.parseColor(hex) } catch (e: Exception) { return }
    runOnUiThread {
        val isLight = color == Color.parseColor("#f4f6fa")
        window.setBackgroundDrawable(ColorDrawable(color))
        window.navigationBarColor = color
        window.navigationBarDividerColor = Color.TRANSPARENT
        WindowInsetsControllerCompat(window, window.decorView)
            .isAppearanceLightNavigationBars = isLight
    }
}
*/

// --- 4. Verify --------------------------------------------------------------
//  - Light theme, Home/Movies/Series/Search/Downloads/Favs: the band under
//    the dock is #f4f6fa, no white strip, no divider line.
//  - Dark theme: the same band is #000000.
//  - Switch theme in Settings: nav bar recolours immediately, no restart.
//  - Fullscreen trailer (immersive): bars hide as before; on close they
//    come back in the theme colour (rmSyncBars re-asserts on view change).
