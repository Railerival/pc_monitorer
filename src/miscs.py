import psutil
import time

def parsed_time(sec) -> str:
    """ returns time in format """
    hours = int(sec // 3600)
    minutes = int((sec // 60) % 60)
    seconds = int((sec % 60))
    if seconds > 86400:
        days = seconds // 86400
        return f"{days:02d}:{hours:02d}:{minutes:02d}:{seconds:02d}"
    else:
        return f"{hours:02d}:{minutes:02d}:{seconds:02d}"

def display_percent(percent, divisions) -> str:
    """ Displays the percentage as n ascii blocks bar """
    unit_division = 100 // divisions
    percent_parts = percent // unit_division
    complement_percent_parts = divisions - percent_parts
    return ("█" * int(percent_parts) + "▒" * int(complement_percent_parts))

def bytes2human(n):
    """converts bytes to XX Nbytes"""
    symbols = ('K', 'M', 'G', 'T', 'P', 'E', 'Z', 'Y')
    prefix = {}
    for i, s in enumerate(symbols):
        prefix[s] = 1 << (i + 1) * 10
    for s in reversed(symbols):
        if abs(n) >= prefix[s]:
            value = float(n) / prefix[s]
            return '%.1f%s' % (value, s)
    return "%sB" % n

#unicode ⟥

def to_percent(number, base):
    """returns number/base * 100"""
    return ((number/base)*100)