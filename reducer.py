#!/usr/bin/env python
import sys
total = 0.0
for line in sys.stdin:
  line = line.strip()
  data = line.split("\t")
  if len(data) == 2:
    total += float(data[1])
print("Action\t%.2f" % total)
