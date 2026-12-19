# test_blocknftcore.py
"""
Tests for BlockNFTCore module.
"""

import unittest
from blocknftcore import BlockNFTCore

class TestBlockNFTCore(unittest.TestCase):
    """Test cases for BlockNFTCore class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BlockNFTCore()
        self.assertIsInstance(instance, BlockNFTCore)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BlockNFTCore()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
