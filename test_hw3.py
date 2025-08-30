import unittest
import hw3

class TestHW3(unittest.TestCase):

    def test_generate_lists(self):

        """Tests if the function generates two lists of the same size."""

        size = 10
        list1, list2 = hw3.generate_lists(size)

        self.assertEqual(len(list1), size)
        self.assertEqual(len(list2), size)
    
    def test_find_common(self):

        """Tests if the function returns the number of common elements between two lists."""

        list1 = [1, 2, 3, 4, 5]
        list2 = [2, 3, 4, 5, 6]

        self.assertEqual(hw3.find_common(list1, list2), 4)
    
    def test_find_common_efficient(self):

        """Tests if the function returns the number of common elements between two lists."""

        list1 = [1, 2, 3, 4, 5]
        list2 = [2, 3, 4, 5, 6]
        
        self.assertEqual(hw3.find_common_efficient(list1, list2), 4)
    
