#import logging

#logging.basicConfig(level=logging.DEBUG,filename='Logs.log', filemode='w', format='%(name)s - %(levelname)s - %(message)s')


#logging.debug("Debug")
#logging.info("Debug")
#logging.warning("Warning")
#logging.error("Error")
#logging.critical("Critical")

##try:
#print(10/0)
#except Exception:
#   logging.exception('Exception')

import  unittest

from urokkk import *

class My_Test(unittest.TestCase):

    def test_args(self):
        self.assertEqual(adder(2,2),4)

if __name__ == '__main__':
    unittest.main()