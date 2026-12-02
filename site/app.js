// Detection suggests a download; all choices stay visible and the installer checks compatibility.
(function () {
  "use strict";
  function target(platform, architecture) {
    const p = String(platform || "").toLowerCase();
    const a = String(architecture || "").toLowerCase();
    if (p === "macos" || p === "macintel") return "mac-arm64"; // Same universal .pkg in the current publisher guide.
    if (p === "windows" || p === "win32") {
      if (a === "x86" || a === "x64") return "windows-x64";
      if (a === "arm" || a === "arm64") return "windows-arm64";
    }
    return null; // Do not guess Ubuntu, Windows architecture, or a mobile device.
  }
  if (typeof module !== "undefined") module.exports = { target };
  if (typeof document === "undefined") return;
  async function suggest() {
    let platform = navigator.platform;
    let architecture = "";
    // iPadOS may report MacIntel. It must not get a desktop download suggestion.
    if (navigator.maxTouchPoints > 1 && platform === "MacIntel") return;
    if (navigator.userAgentData) {
      platform = navigator.userAgentData.platform;
      try {
        const info = await navigator.userAgentData.getHighEntropyValues(["architecture"]);
        architecture = info.architecture;
      } catch (_) { /* The complete manual choices below remain usable. */ }
    }
    const id = target(platform, architecture);
    const source = id && document.getElementById(id);
    if (!source) return;
    if (id.startsWith("mac")) {
      const intel = document.getElementById("mac-x64");
      if (!intel || intel.href !== source.href) return; // Never assume a future split package is universal.
    }
    const button = document.getElementById("suggested-download");
    button.href = source.href;
    button.textContent = id.startsWith("mac") ? "Download for Mac ↓" : "Download for Windows ↓";
    document.getElementById("download-note").textContent =
      (source.dataset.preview === "true" ? "Preview installer. " : "") + "Setup checks compatibility. Need a different computer? Choose below.";
  }
  suggest().catch(() => {}); // Optional enhancement never removes the static links.
}());
