"""Best-effort Teams Web reader using a dedicated persistent Playwright profile."""

import logging
import time
from pathlib import Path

log = logging.getLogger("mstcb")


class TeamsWebAdapter:
    name = "Teams Web"

    def __init__(self, settings):
        self.settings = settings
        self.context = None
        self.page = None

    def start(self):
        from playwright.sync_api import sync_playwright

        self._playwright = sync_playwright().start()
        profile = Path.home() / ".mstcb" / "teams-web-profile"
        profile.mkdir(parents=True, exist_ok=True)
        self.context = self._playwright.chromium.launch_persistent_context(
            user_data_dir=str(profile),
            headless=False,
            args=["--disable-features=Translate"],
        )
        self.page = (
            self.context.pages[0] if self.context.pages else self.context.new_page()
        )
        if self.settings.get("open_teams_web_automatically", True):
            if "teams.microsoft.com" not in (self.page.url or ""):
                self.page.goto(
                    "https://teams.microsoft.com/",
                    wait_until="domcontentloaded",
                    timeout=60000,
                )
        log.info("Teams Web browser profile avviato: completa l'accesso se richiesto.")

    def scan(self):
        if not self.page or self.page.is_closed():
            return []
        try:
            return self.page.evaluate("""() => {
              const selectors = [
                '[data-message-id]', '[data-tid*="messageBody"]',
                '[data-tid*="message-content"]', '[role="listitem"]'
              ];
              const out = new Set();
              for (const sel of selectors) {
                for (const el of document.querySelectorAll(sel)) {
                  const r = el.getBoundingClientRect();
                  if (!r.width || !r.height) continue;
                  const t = (el.innerText || el.textContent || '').trim();
                  if (t.length >= 3 && t.length <= 5000) out.add(t);
                }
              }
              return Array.from(out);
            }""")
        except Exception as exc:
            log.debug("Lettura Teams Web non riuscita: %s", exc)
            return []

    def close(self):
        try:
            if self.context:
                self.context.close()
        finally:
            if hasattr(self, "_playwright"):
                self._playwright.stop()
