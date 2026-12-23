import os,sys,unittest
sys.path.insert(0,os.path.join(os.path.dirname(__file__),'..'))
from app import db,add_product,add_customer,create_bill
class T(unittest.TestCase):
 def test_bill(self):
  c=db(":memory:"); p=add_product(c,"Pen",10,50); cu=add_customer(c,"Ravi","Village")
  r=create_bill(c,cu,p,10,60); self.assertEqual(r["total"],100); self.assertEqual(r["balance_due"],40)
if __name__=="__main__": unittest.main()
