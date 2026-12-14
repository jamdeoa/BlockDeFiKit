# test_blockdefikit.py
"""
Tests for BlockDeFiKit module.
"""

import unittest
from blockdefikit import BlockDeFiKit

class TestBlockDeFiKit(unittest.TestCase):
    """Test cases for BlockDeFiKit class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BlockDeFiKit()
        self.assertIsInstance(instance, BlockDeFiKit)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BlockDeFiKit()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
