class Patient:

    # initiator for patient instance
    def __init__(self, name:str, age:int, gender:str, urgency:int):
        self.name = name
        self.age = age
        self.gender = gender
        self._urgency = urgency

    @property
    def urgency(self):
        return self._urgency
    @urgency.setter
    def urgency(self, new_urgency):
        if new_urgency < 0:
            raise ValueError("Negative urgency score invalid")
        self._urgency = new_urgency

    # string representation
    def __repr__(self):
        return f"Patient {self.name!r}: {self.age!r} years old"

# error for max_cap
class MaxcapacityError(Exception):
    pass

class priority_queue:

    # heap as [], max_cap by default 100
    def __init__(self, max_cap:int = 100):
        self._heap = []
        self._max_cap = max_cap

    # string representation of heap list, which gives us string of each patient instance
    def __repr__(self):
        return f"{str(self._heap)}"

    # helper function to take in an index, return the parent node of that index
    def _parent(self, index: int):
        # root node case
        if index == 0:
            raise IndexError("Root node has no parent node")
        return self._heap[(index-1)//2]

    # insert a new node into heap
    def insert(self, new_node):
        # max_cap error
        if (self._max_cap <= len(self._heap)):
            raise MaxcapacityError("Urgent care reached maximum capacity")
        # insert a new node only if it's not a duplicate and is an instance of Patient
        if new_node not in self._heap and isinstance(new_node, Patient):
            self._heap.append(new_node)
            self._sort(len(self._heap) - 1)

    # helper function to sort the newly appended node
    def _sort(self, index):
        # keep going if node is not a root node and urgency score is higher than that of parent node
        while index != 0 and self._parent(index).urgency < self._heap[index].urgency:
            # swap curr node and parent node
            temporary = self._heap[index]
            self._heap[index] = self._parent(index)
            self._heap[(index-1)//2] = temporary
            # update index to parent node's index
            index = (index-1)//2

    # pop() to delete root node and return it
    def pop(self):
        # empty case, then raise error
        if self._heap == []:
            raise IndexError("Can't pop an empty heap")
        # only one element, then pop it and return it
        if len(self._heap) == 1:
            return self._heap.pop()

        # otherwise, store root node, replace it with the last node, sort the last node down
        # return the stored root node
        root = self._heap[0]
        self._heap[0] = self._heap.pop()
        self._sort_down(0)
        return root

        
    def _sort_down(self, index):
        while True:
            # if no left child, then stop
            if 2*index + 1 >= len(self._heap):
                break
            # if there is left child but no right child, then set swap_index to be the left child's index
            elif(2*index +2) >= len(self._heap):
                swap_index = 2*index + 1

            # if there's both child nodes
            else:
                # compare urgency score of both child nodes,
                if self._heap[2*index + 1].urgency > self._heap[2*index + 2].urgency:
                    # if left child has greater urgency priority, then swap_index = index of left child
                    swap_index = 2*index + 1
                else:
                    # otherwise, swap_index = index of right child
                    swap_index = 2*index + 2

            # but after all, if curr node has priority then we don't swap at all
            if self._heap[swap_index].urgency <= self._heap[index].urgency:
                break

            # swap nodes and change the index variable for next iterations
            temporary = self._heap[index]
            self._heap[index] = self._heap[swap_index]
            self._heap[swap_index] = temporary
            index = swap_index

    # function to update an existing node's urgency score and readjust the order of it
    def update(self, patient, new_urgency):

        # go through heap list
        for i, p in enumerate(self._heap):
            # if target node is found,
            if p is patient:

                # store original urgency score of the target node
                original = patient.urgency
                # set the urgency score to new_urgency argument
                patient.urgency = new_urgency

                # if new score is less, then try to move the node down
                if original > new_urgency:
                    self._sort_down(i)
                # otherwise, call sort to bring it up in the queue
                elif original < new_urgency:
                    self._sort(i)

import random

def random_patients(n: int):
    lis = []
    for i in range(n):
        p = Patient("Patient" + str(i), random.randint(0, 90), random.choice(["male", "female"]), random.randint(0, 100))
        lis.append(p)
    return lis
    
patients = random_patients(100)
queue = priority_queue()

for p in patients:
    queue.insert(p)

print(queue)

'''
queue2 = priority_queue()
patients = random_patients(200)
for p in patients:
    queue2.insert(p)
# is supposed to raise max capacity error, by default priority_queue() objects have max_cap of 100
print(queue)
'''

queue3 = priority_queue(300)
patients = random_patients(200)
for p in patients:
    queue3.insert(p)
# is supposed to raise max capacity error, by default priority_queue() objects have max_cap of 100
print(queue)

        
"""
alice = Patient("alice", 23, "female", 80)
bob = Patient("bob", 89, "male", 74)
shin = Patient("shin", 20, "male", 23)



queue = priority_queue()

queue.insert(shin)
queue.insert(bob)
queue.insert(alice)

print(str(queue))
queue.insert(shin)
queue.insert(shin)
print(queue.pop())
print(queue)
queue.insert(alice)
print(queue)
queue.update(shin, 99)
print(queue)
queue.insert(34)
print(queue.pop())
print(queue.pop())
print(queue)
"""