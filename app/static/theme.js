"use strict";
// Light or dark is mailcow's own setting (same address, same key), so one choice counts for both.
try { const t = localStorage.getItem("mailcow_theme"); if (t === "dark" || t === "light") document.documentElement.dataset.theme = t; } catch {}
