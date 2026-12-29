"""Holds the connection for an agent that works in separate commands. Lines added to to_aiava.jsonl are sent; what it reports is added to from_aiava.jsonl. Both are written in the folder you start it in, and start empty.
   python3 web_hold.py &"""
import json, threading, time
from web_link import Aiava
aiava = Aiava(); open('to_aiava.jsonl', 'w').close(); log = open('from_aiava.jsonl', 'w', buffering=1)
def send():
    with open('to_aiava.jsonl') as f:
        while True:
            l = f.readline()
            if not l: time.sleep(.02); continue
            try: aiava.send(**json.loads(l))
            except Exception as e: log.write(json.dumps(dict(report='not sent', why=repr(e))) + '\n')
threading.Thread(target=send, daemon=True).start()
for r in aiava.reports(): log.write(json.dumps(r) + '\n')
