"""Best-effort reader of accessibility text exposed by the Teams desktop UI."""

import logging
import platform

log = logging.getLogger("mstcb")


class TeamsDesktopAdapter:
    name = "Teams Desktop"

    def __init__(self):
        self.backend = None

    def start(self):
        system = platform.system()
        if system == "Windows":
            from pywinauto import Desktop

            self.backend = Desktop(backend="uia")
        elif system == "Linux":
            try:
                import pyatspi

                self.backend = pyatspi
            except ImportError as exc:
                raise RuntimeError(
                    "AT-SPI non disponibile. Installa python3-pyatspi e riavvia MSTCB."
                ) from exc
        else:
            raise RuntimeError(f"Piattaforma non supportata: {system}")

    def scan(self):
        if platform.system() == "Windows":
            return self._scan_windows()
        return self._scan_linux()

    def _scan_windows(self):
        texts = set()
        try:
            for win in self.backend.windows():
                title = (win.window_text() or "").lower()
                if "teams" not in title:
                    continue
                try:
                    for ctrl in win.descendants():
                        try:
                            t = (ctrl.window_text() or "").strip()
                            if 3 <= len(t) <= 5000:
                                texts.add(t)
                        except Exception:
                            pass
                except Exception as exc:
                    log.debug("Albero UIA Teams non leggibile: %s", exc)
        except Exception as exc:
            log.debug("Ricerca finestra Teams non riuscita: %s", exc)
        return list(texts)

    def _scan_linux(self):
        texts = set()

        def visit(node, in_teams=False, depth=0):
            if depth > 18:
                return
            try:
                name = (node.name or "").strip()
                role = str(node.getRoleName() or "").lower()
                in_teams = in_teams or "teams" in name.lower()
                if in_teams and 3 <= len(name) <= 5000:
                    texts.add(name)
                for i in range(node.getChildCount()):
                    visit(node.getChildAtIndex(i), in_teams, depth + 1)
            except Exception:
                return

        try:
            desktop = self.backend.Registry.getDesktop(0)
            for i in range(desktop.getChildCount()):
                visit(desktop.getChildAtIndex(i))
        except Exception as exc:
            log.debug("Albero AT-SPI non leggibile: %s", exc)
        return list(texts)
