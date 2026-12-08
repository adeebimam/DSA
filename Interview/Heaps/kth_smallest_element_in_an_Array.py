class MaxHeap:
    def __init__(self):
        self.heap = []

    def _left_child(self, index):
        return 2 * index + 1

    def _right_child(self, index):
        return 2 * index + 2

    def _parent(self, index):
        return (index - 1) // 2

    def _swap(self, index1, index2):
        self.heap[index1], self.heap[index2] = self.heap[index2], self.heap[index1]

    def insert(self, value):
        self.heap.append(value)
        current = len(self.heap) - 1

        while current > 0 and self.heap[current] > self.heap[self._parent(current)]:
            self._swap(current, self._parent(current))
            current = self._parent(current)

    def _sink_down(self, index):
        max_index = index
        while True:
            left_index = self._left_child(index)
            right_index = self._right_child(index)

            if (left_index < len(self.heap) and 
                    self.heap[left_index] > self.heap[max_index]):
                max_index = left_index

            if (right_index < len(self.heap) and 
                    self.heap[right_index] > self.heap[max_index]):
                max_index = right_index

            if max_index != index:
                self._swap(index, max_index)
                index = max_index
            else:
                return
                       
    def remove(self):
        if len(self.heap) == 0:
            return None

        if len(self.heap) == 1:
            return self.heap.pop()

        max_value = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._sink_down(0)

        return max_value



def find_kth_smallest(nums, k):   # <== Keep at the left edge. Not inside the class.
    max_heap = MaxHeap()
    for i in nums:
        max_heap.insert(i)

    number_of_removals = len(nums) - k + 1



    for _ in range(number_of_removals):
        remove_val = max_heap.remove()
    return remove_val



print(find_kth_smallest([3, 2, 1, 5, 6, 4], 2))
print(find_kth_smallest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4))
print(find_kth_smallest([7, 10, 4, 3, 20, 15], 1))
print(find_kth_smallest([7, 10, 4, 3, 20, 15], 6))



"""
    EXPECTED OUTPUT:
    ----------------
    2
    3
    3
    20

"""
