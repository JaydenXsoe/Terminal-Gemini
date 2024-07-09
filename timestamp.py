from datetime import datetime as dt
from datetime import UTC as utc

def convertUnixTimestamp(ts):
    unix_timestamp = int(ts)
    time = dt.fromtimestamp(unix_timestamp).strftime('%H:%M:%S')
    date = dt.fromtimestamp(unix_timestamp).strftime('%d-%m-%Y')
    return time, date

def getUnixTimestamp():
    now = dt.now()
    ts = dt.timestamp(now)
    utcnow = dt.now(utc)
    utc_ts = dt.timestamp(utcnow)
    return ts, utc_ts

ts, utc_ts = getUnixTimestamp()
print(ts, utc_ts)

#time, date = convert
''' Test run '''
#print(convertUnixTimestamp(1699362723))
#outputs: ('08:12:03', '07-11-2023's )
