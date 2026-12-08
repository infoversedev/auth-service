# test_authservice.py
"""
Tests for auth-service module.
"""

import unittest
from authservice import auth-service

class Testauth-service(unittest.TestCase):
    """Test cases for auth-service class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = auth-service()
        self.assertIsInstance(instance, auth-service)
        
    def test_run_method(self):
        """Test the run method."""
        instance = auth-service()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
