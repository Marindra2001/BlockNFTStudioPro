# test_blocknftstudiopro.py
"""
Tests for BlockNFTStudioPro module.
"""

import unittest
from blocknftstudiopro import BlockNFTStudioPro

class TestBlockNFTStudioPro(unittest.TestCase):
    """Test cases for BlockNFTStudioPro class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BlockNFTStudioPro()
        self.assertIsInstance(instance, BlockNFTStudioPro)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BlockNFTStudioPro()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
