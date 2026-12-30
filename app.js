"use strict";

const state = document.querySelector("#connection-state");
const isStandalone = window.matchMedia("(display-mode: standalone)").matches;

if (state && isStandalone) {
  state.textContent = "PWA INSTALADA · SIN MOTOR";
}

if ("serviceWorker" in navigator && window.location.protocol === "https:") {
  window.addEventListener("load", () => {
    navigator.serviceWorker.register("./sw.js").catch(() => {
      // The interface remains usable if offline caching is unavailable.
    });
  });
}
