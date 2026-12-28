from datetime import datetime

dt = datetime.now()
ts = dt.timestamp()

print(f"Seconds since January 1, 1970: {ts:,.4f}"
      "or {ts:2e} in scientific notation")
print(dt.strftime("%b %d %Y"))
