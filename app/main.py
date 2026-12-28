import argparse
import logging
import threading
from .config import ROOT, load_settings, load_keywords
from .keyword_detector import compile_keywords, matches
from .video_launcher import launch_video
from .monitor import SourceWorker, Dispatcher
from .adapters.browser import TeamsWebAdapter
from .adapters.desktop import TeamsDesktopAdapter


def setup_logging():
    (ROOT / "logs").mkdir(exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(ROOT / "logs" / "mstcb.log", encoding="utf-8"),
        ],
    )


def main():
    parser = argparse.ArgumentParser(description="MSTCB - Microsoft Teams Coffee Break")
    parser.add_argument("--test-video", action="store_true")
    parser.add_argument("--test-keywords", action="store_true")
    args = parser.parse_args()
    setup_logging()
    settings = load_settings()
    compiled = compile_keywords(load_keywords())
    matcher = lambda text: matches(text, compiled)
    if args.test_video:
        launch_video(settings["video_url"])
        return
    if args.test_keywords:
        cases = [
            ("Prendiamo un caffè?", True),
            ("Let's have a coffee", True),
            ("Ein Kaffee bitte", True),
            ("今日はコーヒーを飲みます", True),
            ("Let's have tea", False),
        ]
        for text, expected in cases:
            actual = matcher(text)
            print(("PASS" if actual == expected else "FAIL"), repr(text), actual)
        return
    stop = threading.Event()
    dispatch = Dispatcher(
        settings["video_url"], int(settings.get("cooldown_seconds", 20)), launch_video
    )
    workers = []
    if settings.get("browser_mode", True):
        workers.append(
            SourceWorker(
                TeamsWebAdapter(settings),
                matcher,
                dispatch,
                stop,
                int(settings.get("poll_seconds", 4)),
                settings.get("ignore_existing_on_first_run", True),
            )
        )
    if settings.get("desktop_mode", True):
        workers.append(
            SourceWorker(
                TeamsDesktopAdapter(),
                matcher,
                dispatch,
                stop,
                int(settings.get("poll_seconds", 4)),
                settings.get("ignore_existing_on_first_run", True),
            )
        )
    if not workers:
        raise SystemExit("Attiva almeno una sorgente in config/settings.yaml")
    for worker in workers:
        worker.start()
    print("MSTCB avviato. Ctrl+C per terminare.")
    try:
        while any(w.is_alive() for w in workers):
            for w in workers:
                w.join(timeout=0.5)
    except KeyboardInterrupt:
        print("\nArresto MSTCB...")
        stop.set()
        for worker in workers:
            worker.join(timeout=5)


if __name__ == "__main__":
    main()
