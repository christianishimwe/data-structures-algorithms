class SegmentTree:
    def __init__(self, arr: list[int]):
        l = len(arr)
        tree = [None] * (4 * l)

    def _build(self, tree: list[int], arr: list[int], v: int, tl: int, tr: int):
        ''''
        base case: if tl == tr, this means that this node is just one element
        in the array and hence no further action is required
        then here, place it where it supposed to be since it is just one element
        '''
        idx = v - 1
        if tl == tr:
            tree[idx] = arr[tl]
        else:
            '''
            general case: 
            here you will be dividing the array into two halves and then building the left and the 
            right subtrees
            what to do is:
            '''
            left_child = v * 2
            right_child = v * 2 + 1
            # build the left
            self._build(tree, arr, left_child, tl, (tl + tr) // 2)
            # build the right
            self._build(tree, arr, right_child, (tl + tr) // 2 + 1, tr)
            # now what is the sum here
            left_child
            tree[idx] = tree[left_child - 1] + tree[right_child - 1]
