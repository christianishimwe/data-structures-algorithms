class SegmentTree:
    def __init__(self, arr: list[int]):
        self.l = len(arr)
        self.tree = [0] * (4 * self.l)
        self._build(arr, 1, 0, self.l - 1)

    def _build(self, arr: list[int], v: int, tl: int, tr: int):
        ''''
        base case: if tl == tr, this means that this node is just one element
        in the array and hence no further action is required
        then here, place it where it supposed to be since it is just one element
        '''
        idx = v - 1
        if tl == tr:
            self.tree[idx] = arr[tl]
        else:
            '''
            general case: 
            here you will be dividing the array into two halves and then building the left and the 
            right subtrees
            what to do is:s
            '''
            left_child = v * 2
            right_child = v * 2 + 1
            # build the left
            self._build(arr, left_child, tl, (tl + tr) // 2)
            # build the right
            self._build(arr, right_child, (tl + tr) // 2 + 1, tr)
            left_child_el = self.tree[left_child - 1]
            right_child_el = self.tree[right_child - 1]
            self.tree[idx] = left_child_el + right_child_el

    def sum(self):
        pass

    def update(self):
        pass
