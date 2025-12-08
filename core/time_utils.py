# core/time_utils.py

from datetime import datetime
import math

def current_time():
    return datetime.now()

def total_hours(start_time, end_time):
    diff_seconds = (end_time - start_time).total_seconds()
    hours = math.ceil(diff_seconds / 3600)
    return max(1, hours)