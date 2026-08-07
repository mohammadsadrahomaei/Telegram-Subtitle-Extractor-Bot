import time
import math

async def progress_func(current, total, message_text, msg, start_time):
    """
    Called repeatedly by Pyrogram during download/upload.
    current, total -> passed automatically by Pyrogram
    message_text, msg, start_time -> passed via progress_args
    """
    now = time.time()
    diff = now - start_time

    # Throttle edits: Telegram rate-limits message edits.
    # Only update roughly every 2 seconds (or on completion).
    if diff == 0:
        return
    if round(diff % 2.00) != 0 and current != total:
        return

    percentage = current * 100 / total
    speed = current / diff  # bytes per second
    elapsed_time_str = time_formatter(diff * 1000)

    if speed > 0:
        eta_seconds = (total - current) / speed
        eta_str = time_formatter(eta_seconds * 1000)
    else:
        eta_str = "-"

    progress_bar = "".join(
        ["●" for _ in range(math.floor(percentage / 10))]
    ) + "".join(
        ["○" for _ in range(10 - math.floor(percentage / 10))]
    )

    text = (
        f"{message_text}\n\n"
        f"`{progress_bar}` {percentage:.1f}%\n\n"
        f"**Done:** {humanbytes(current)} / {humanbytes(total)}\n"
        f"**Speed:** {humanbytes(speed)}/s\n"
        f"**ETA:** {eta_str}\n"
        f"**Elapsed:** {elapsed_time_str}"
    )

    try:
        await msg.edit_text(text)
    except Exception:
        # ignore "message not modified" / flood-wait style edit errors
        pass


def humanbytes(size):
    if not size:
        return ""
    power = 2 ** 10
    n = 0
    units = {0: "", 1: "K", 2: "M", 3: "G", 4: "T"}
    while size > power:
        size /= power
        n += 1
    return f"{round(size, 2)} {units[n]}B"


def time_formatter(milliseconds: float) -> str:
    seconds, milliseconds = divmod(int(milliseconds), 1000)
    minutes, seconds = divmod(seconds, 60)
    hours, minutes = divmod(minutes, 60)
    days, hours = divmod(hours, 24)
    tmp = (
        (f"{days}d, " if days else "")
        + (f"{hours}h, " if hours else "")
        + (f"{minutes}m, " if minutes else "")
        + (f"{seconds}s" if seconds else "")
    )
    return tmp if tmp else "0s"
