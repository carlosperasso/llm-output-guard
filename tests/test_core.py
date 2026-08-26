import unittest
from llm_output_guard.core import guard
S={'type':'object','required':['status'],'additionalProperties':False,'properties':{'status':{'type':'string','enum':['ok','error']}}}
class T(unittest.TestCase):
 def test_valid(self): self.assertTrue(guard('{"status":"ok"}',S)['valid'])
 def test_extra(self): self.assertFalse(guard('{"status":"ok","x":1}',S)['valid'])
 def test_extract(self): self.assertTrue(guard('Result: {"status":"ok"}',S)['valid'])
if __name__=='__main__': unittest.main()
