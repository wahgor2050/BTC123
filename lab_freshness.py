"""Completion requires the current closed Bitstamp bar, not a green Actions run."""
import datetime as dt
import json
from pathlib import Path

def complete(state, now):
    last = state.get('last_run') or {}
    hour = now.astimezone(dt.timezone.utc).replace(minute=0,second=0,microsecond=0)
    stamp = (hour - dt.timedelta(hours=1)).strftime('%Y-%m-%d %H:%M UTC')
    return last.get('ok') is True and last.get('latest_bar') == stamp

if __name__ == '__main__':
    state = json.loads(Path('btc_demo/lab/state.json').read_text())
    print('yes' if complete(state, dt.datetime.now(dt.timezone.utc)) else 'no')
