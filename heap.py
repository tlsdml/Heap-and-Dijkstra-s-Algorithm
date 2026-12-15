class Patient:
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

    def __repr__(self):
        return f"Patient {self.name!r}, {self.age!r} years old"

class MaxcapacityError(Exception):
    pass

class priority_queue:

    def __init__(self, max_cap:int = 100):
        self._heap = []
        self._max_cap = max_cap

    def __repr__(self):
        return f"{str(self._heap)}"

    def _parent(self, index: int):
        if index == 0:
            raise IndexError("Root node has no parent node")
        return self._heap[(index-1)//2]


    def insert(self, new_node):
        if (self._max_cap <= len(self._heap)):
            raise MaxcapacityError("Urgent care reached maximum capacity")
        if new_node not in self._heap:
            self._heap.append(new_node)
            self._sort(len(self._heap) - 1)

    def _sort(self, index):
        while index != 0 and self._parent(index).urgency < self._heap[index].urgency:
            temporary = self._heap[index]
            self._heap[index] = self._parent(index)
            self._heap[(index-1)//2] = temporary

            index = (index-1)//2

    def pop(self):
        if self._heap == []:
            raise IndexError("Can't pop an empty heap")
        if len(self._heap) == 1:
            return self._heap.pop()
        root = self._heap[0]
        self._heap[0] = self._heap.pop()
        self._sort_down(0)
        return root
        
    def _sort_down(self, index):
        while True:

            if 2*index + 1 >= len(self._heap):
                break
            elif(2*index +2) >= len(self._heap):
                swap_index = 2*index + 1

            else:
                if self._heap[2*index + 1].urgency > self._heap[2*index + 2].urgency:
                    swap_index = 2*index + 1
                else:
                    swap_index = 2*index + 2

            if self._heap[swap_index].urgency <= self._heap[index].urgency:
                break

            temporary = self._heap[index]
            self._heap[index] = self._heap[swap_index]
            self._heap[swap_index] = temporary
            index = swap_index

    def update(self, patient, new_urgency):

        for i, p in enumerate(self._heap):
            if p is patient:
                original = patient.urgency
                patient.urgency = new_urgency
                if original > new_urgency:
                    self._sort_down(i)
                elif original < new_urgency:
                    self._sort(i)

        

alice = Patient("alice", 23, "female", 80)
bob = Patient("bob", 89, "male", 74)
shin = Patient("shin", 20, "male", 23)



queue = priority_queue()

queue.insert(shin)
queue.insert(bob)
queue.insert(alice)

print(str(queue))
print(queue.pop())
print(queue)
queue.insert(alice)
print(queue)
queue.update(shin, 99)
print(queue)