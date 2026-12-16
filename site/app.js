// Detection suggests a download when platform and architecture are known; all choices stay visible below.
(function () {
  "use strict";
  function target(platform, architecture, options) {
    const p = String(platform || "").toLowerCase();
    const a = String(architecture || "").toLowerCase();
    const universalMac = Boolean(options && options.universalMac);
    if (p === "macos" || p === "macintel") {
      if (universalMac) return "mac-universal";
      if (a === "arm" || a === "arm64") return "mac-arm64";
      if (a === "x86" || a === "x64") return "mac-x64";
      return null; // Do not guess Apple silicon vs Intel when architecture is unavailable.
    }
    if (p === "windows" || p === "win32") {
      if (a === "x86" || a === "x64") return "windows-x64";
      if (a === "arm" || a === "arm64") return "windows-arm64";
    }
    return null; // Do not guess Ubuntu, Windows architecture, or a mobile device.
  }
  const LABELS = {
    "mac-universal": "Download for Mac ↓",
    "mac-arm64": "Download for Mac (Apple silicon) ↓",
    "mac-x64": "Download for Mac (Intel) ↓",
    "windows-x64": "Download for Windows ↓",
    "windows-arm64": "Download for Windows (ARM64) ↓",
  };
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
    const id = target(platform, architecture, { universalMac: Boolean(document.getElementById("mac-universal")) });
    const source = id && document.getElementById(id);
    if (!source) return;
    const button = document.getElementById("suggested-download");
    button.href = source.href;
    button.textContent = LABELS[id] || "Get Amplifier ↓";
    document.getElementById("download-note").textContent =
      (source.dataset.preview === "true" ? "Preview installer. " : "") + "Need a different computer? Choose below.";
  }
  suggest().catch(() => {}); // Optional enhancement never removes the static links.
}());
