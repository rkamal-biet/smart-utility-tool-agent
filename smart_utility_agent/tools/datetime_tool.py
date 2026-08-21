from datetime import datetime
from zoneinfo import ZoneInfo

from langchain_core.tools import tool


@tool
def current_datetime(timezone: str = "Asia/Kolkata") -> str:
    """Use this tool whenever the user asks about today's date, the
    current time, or what day it is. You do not have a real clock of
    your own, so never guess the date - always call this tool.

    Optionally pass a timezone name like "Asia/Kolkata", "UTC" or
    "America/New_York". If nothing is passed, Indian time is used.
    """
    try:
        now = datetime.now(ZoneInfo(timezone))
    except Exception as e:
        # On Windows, ZoneInfo needs the separate "tzdata" package installed
        # (pip install tzdata) - Linux/Mac already have this built in.
        return f"Could not get the time for '{timezone}'. Error: {e}"

    # %A = full weekday name, %d %B %Y = date, %I:%M %p = 12-hour clock
    return f"Today is {now.strftime('%A, %d %B %Y')} and the time is {now.strftime('%I:%M %p')} ({timezone})."
