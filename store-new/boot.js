/* Before the first paint: the theme and the language this person chose, or what their device says. */
(function () {
    var d = document.documentElement, m = matchMedia("(prefers-color-scheme: dark)"), get = function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } };
    window.__theme = function () {
        var t = get("theme"), dark = t === "dark" || (t !== "light" && m.matches);
        d.dataset.theme = dark ? "dark" : "light";
        var c = document.querySelector("meta[name=theme-color]"); if (c) c.content = dark ? c.dataset.dark || "#0a0a0f" : c.dataset.light || "#fcfbfe";
    };
    window.__theme(); if (m.addEventListener) m.addEventListener("change", window.__theme);
    var l = get("lang"), n = (navigator.language || "").toLowerCase(), z = ""; try { z = Intl.DateTimeFormat().resolvedOptions().timeZone; } catch (e) {}
    d.lang = l === "en" || l === "km" ? l : /^km\b/.test(n) || ((!n || /^en/.test(n)) && z === "Asia/Phnom_Penh") ? "km" : "en";
})();
