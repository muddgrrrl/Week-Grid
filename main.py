import argparse
import sys
from pathlib import Path
import calendar
import datetime

parser = argparse.ArgumentParser(description='Build a Monday-first plain-text month calendar from an ISO year-month.')
parser.add_argument("file", nargs="?", help="Input file (default: standard input)")
args = parser.parse_args()
try:
    data = Path(args.file).read_text(encoding='utf-8-sig') if args.file else sys.stdin.read()
    month = datetime.date.fromisoformat(data.strip() + '-01')
    print(calendar.TextCalendar(calendar.MONDAY).formatmonth(month.year, month.month).rstrip())
except (ValueError, OSError, ArithmeticError) as error:
    parser.exit(2, f"{error}\n")
