import sys,unittest;sys.path.insert(0,"src")
from app import health
class T(unittest.TestCase):
 def test(self):self.assertEqual(health()["status"],"ok")
