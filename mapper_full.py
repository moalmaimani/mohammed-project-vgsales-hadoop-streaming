#!/usr/bin/env python
import sys
import csv
reader = csv.reader(sys.stdin)
for row in reader:
  if len(row) >= 11 and row[4].strip().lower() == "action":
    try:
      sales = float(row[10])
      print("Action\t%s" % sales)
    except ValueError:
      continue
