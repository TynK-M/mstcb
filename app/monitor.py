import hashlib
import logging
import threading
import time
import unicodedata
from .keyword_detector import matches

log = logging.getLogger("mstcb")


def fingerprint(text):
    normalized = " ".join(unicodedata.normalize("NFKC", text).casefold().split())
    return hashlib.sha256(normalized.encode("utf-8", errors="ignore")).hexdigest()


class SourceWorker(threading.Thread):
    def __init__(self, adapter, matcher, dispatch, stop, interval, ignore_initial=True):
        super().__init__(daemon=True)
        self.adapter, self.matcher, self.dispatch = adapter, matcher, dispatch
        self.stop_event, self.interval = stop, interval
        self.ignore_initial = ignore_initial
        self.seen = set()

    def run(self):
        try:
            self.adapter.start()
            log.info("Sorgente attiva: %s", self.adapter.name)
        except Exception as exc:
            log.error("Impossibile avviare %s: %s", self.adapter.name, exc)
            return
        first = True
        try:
            while not self.stop_event.is_set():
                try:
                    observed = self.adapter.scan()
                    if first and self.ignore_initial and not observed:
                        self.stop_event.wait(self.interval)
                        continue
                    for text in observed:
                        key = fingerprint(text)
                        if key in self.seen:
                            continue
                        self.seen.add(key)
                        if first and self.ignore_initial:
                            continue
                        if self.matcher(text):
                            self.dispatch(self.adapter.name, key, text)
                    first = False
                except Exception:
                    log.exception(
                        "Errore durante la scansione di %s", self.adapter.name
                    )
                self.stop_event.wait(self.interval)
        finally:
            close = getattr(self.adapter, "close", None)
            if close:
                try:
                    close()
                except Exception:
                    pass


class Dispatcher:
    def __init__(self, video_url, cooldown, launcher):
        self.video_url, self.cooldown, self.launcher = video_url, cooldown, launcher
        self.lock = threading.Lock()
        self.seen = set()
        self.last_launch = 0

    def __call__(self, source, key, text):
        with self.lock:
            if key in self.seen:
                return
            self.seen.add(key)
            now = time.monotonic()
            log.info("Parola chiave rilevata (%s): %s", source, text[:180])
            if now - self.last_launch < self.cooldown:
                log.info("Apertura video evitata: cooldown attivo.")
                return
            self.last_launch = now
        self.launcher(self.video_url)
