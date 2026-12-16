#!/usr/bin/env python
import sys
for line in sys.stdin:
  line = line.strip()
  data = line.split("\t")
  if len(data) >= 4:
    genre = data[1].strip()
    if genre.lower() == "action":
      try:
        sales = float(data[3])
        print("Action\t%s" % sales)
      except ValueError:
        continue
