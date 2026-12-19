# test_blocknftcustody.py
"""
Tests for BlockNFTCustody module.
"""

import unittest
from blocknftcustody import BlockNFTCustody

class TestBlockNFTCustody(unittest.TestCase):
    """Test cases for BlockNFTCustody class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BlockNFTCustody()
        self.assertIsInstance(instance, BlockNFTCustody)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BlockNFTCustody()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
