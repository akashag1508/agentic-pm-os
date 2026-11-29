"""Coverage window for each edition. All times in IST (UTC+5:30, no daylight saving).

- Monday edition: previous Wednesday 09:45 IST to now
- Wednesday edition: this Monday 09:45 IST to now
- Any other day: from the most recent Monday or Wednesday 09:45 IST before now
- If state holds the end of the last successful run, that becomes the start,
  so a failed or skipped run never leaves a gap
- Rotation sources use a 7 day lookback
"""
import datetime as dt

IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
RUN_AT = dt.time(9, 45)
ROTATION_DAYS = 7


def edition_for(now):
    wd = now.astimezone(IST).weekday()
    return {0: "mon", 2: "wed"}.get(wd, "off")


def _at_run_time(day):
    return dt.datetime.combine(day, RUN_AT, tzinfo=IST)


def last_slot_before(now):
    """Most recent Monday or Wednesday 09:45 IST strictly before now."""
    now = now.astimezone(IST)
    for back in range(0, 8):
        day = (now - dt.timedelta(days=back)).date()
        slot = _at_run_time(day)
        if day.weekday() in (0, 2) and slot < now:
            return slot
    raise RuntimeError("no slot found in the last week")


def window(now, last_end=None):
    """Return (start, end) for core sources."""
    now = now.astimezone(IST)
    if last_end is not None:
        return last_end.astimezone(IST), now
    ed = edition_for(now)
    today = now.date()
    if ed == "mon":
        start = _at_run_time(today - dt.timedelta(days=5))  # previous Wednesday
    elif ed == "wed":
        start = _at_run_time(today - dt.timedelta(days=2))  # this Monday
    else:
        start = last_slot_before(now)
    return start, now


def rotation_window(now):
    now = now.astimezone(IST)
    return now - dt.timedelta(days=ROTATION_DAYS), now


def covers_line(start, end):
    f = "%a %d %b"
    return f"Covers: {start.astimezone(IST).strftime(f)} to {end.astimezone(IST).strftime(f)}"
