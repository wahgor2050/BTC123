import datetime as dt
import unittest
from lab_freshness import complete

class Freshness(unittest.TestCase):
    def test_hour_boundary(self):
        now=dt.datetime.fromisoformat('2026-12-15T08:02:00+08:00')
        row={'ok':True,'latest_bar':'2026-12-14 23:00 UTC'}
        self.assertTrue(complete({'last_run':row},now))
        self.assertFalse(complete({'last_run':row},now+dt.timedelta(hours=1)))
        self.assertFalse(complete({'last_run':dict(row,ok=False)},now))
        self.assertFalse(complete({},now))
