import unittest
import sum_tree


class TestBuildSegmentTree(unittest.TestCase):
    def test_simple_one_element_tree(self):
        arr = [1]
        tree = sum_tree.SegmentTree(arr)
        self.assertEqual(tree.tree, [1, 0, 0, 0])

    def test_simple_two_elements_tree(self):
        arr = [1, 2]
        tree = sum_tree.SegmentTree(arr)
        self.assertEqual(tree.tree, [3, 1, 2, 0, 0, 0, 0, 0])

    def test_4_elements(self):
        arr = [1, 2, 3, 4]
        tree = sum_tree.SegmentTree(arr)
        self.assertEqual(
            tree.tree, [10, 3, 7, 1, 2, 3, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0])


if __name__ == "__main__":
    unittest.main()
