import webbrowser
import logging

log = logging.getLogger("coffeetrigger")


def launch_video(url: str):
    if not url or "REPLACE_WITH_VIDEO_ID" in url:
        log.error("Set your YouTube URL in config/settings.yaml before testing.")
        return False
    opened = webbrowser.open(url, new=1, autoraise=True)
    if not opened:
        log.warning("The operating system did not confirm browser launch.")
    return bool(opened)
