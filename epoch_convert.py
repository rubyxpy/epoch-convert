#!/usr/bin/env python3
"""Convert between Unix epoch timestamps and human-readable dates."""

import sys
import argparse
from datetime import datetime, timezone
import re


def is_timestamp(value):
    """Check if value looks like a timestamp."""
    return re.match(r'^\d+(\.\d+)?$', value) is not None


def timestamp_to_date(timestamp, use_local=False):
    """Convert Unix timestamp to human-readable date."""
    try:
        ts = float(timestamp)
        if use_local:
            dt = datetime.fromtimestamp(ts)
        else:
            dt = datetime.fromtimestamp(ts, tz=timezone.utc)
        return dt.isoformat()
    except (ValueError, OSError) as e:
        return f"Error: {e}"


def date_to_timestamp(date_string):
    """Convert human-readable date to Unix timestamp."""
    formats = [
        '%Y-%m-%d %H:%M:%S',
        '%Y-%m-%dT%H:%M:%S',
        '%Y-%m-%d %H:%M:%S.%f',
        '%Y-%m-%dT%H:%M:%S.%f',
        '%Y-%m-%d',
        '%Y/%m/%d %H:%M:%S',
        '%Y/%m/%d',
    ]
    
    for fmt in formats:
        try:
            dt = datetime.strptime(date_string, fmt)
            return str(int(dt.timestamp()))
        except ValueError:
            continue
    
    return "Error: Unable to parse date. Try format: YYYY-MM-DD HH:MM:SS"


def main():
    parser = argparse.ArgumentParser(
        description='Convert between Unix timestamps and human-readable dates'
    )
    parser.add_argument(
        'value',
        nargs='?',
        help='Timestamp or date string to convert (omit for current time)'
    )
    parser.add_argument(
        '-l', '--local',
        action='store_true',
        help='Use local timezone instead of UTC'
    )
    parser.add_argument(
        '-n', '--now',
        action='store_true',
        help='Show current timestamp'
    )
    
    args = parser.parse_args()
    
    if args.now or args.value is None:
        now = datetime.now(timezone.utc)
        print(f"Timestamp: {int(now.timestamp())}")
        print(f"UTC: {now.isoformat()}")
        print(f"Local: {datetime.now().isoformat()}")
        return
    
    value = args.value
    
    if is_timestamp(value):
        result = timestamp_to_date(value, args.local)
        print(f"Timestamp: {value}")
        print(f"Date: {result}")
    else:
        result = date_to_timestamp(value)
        print(f"Date: {value}")
        print(f"Timestamp: {result}")


if __name__ == '__main__':
    main()
