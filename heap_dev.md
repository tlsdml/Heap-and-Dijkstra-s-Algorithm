planning:  
    class for patient/node  
    class for priority queue

patient/node contains info such as name, age, gender, urgent score to track how urgent their condition is.  
IMPORTANT: function to update their urgent score in case something happens to them while they're enqueued and deduplicates the queue after updating.  

priority queue will be max heap that root node will be the largest. I thought it'd be more interesting to have max capacity for priority queue since realistically, urgent care center cannot have infinite amount of patients in queue as well, so i added that attribute in priority_queue class.  

Learned that heap can be implemented with list, in order of each depth, don't care about the order of sibling nodes, only parent to child node.  

Formula for parent node index from the index of child node: (i - 1) / 2. Necessary for sorting heap when new node is appended. we have to see if the new node's urgency score is higher than that of parent node and switch them if it is. Keep doing it until either it's root node or it's lower than parent node.

Pop() logic is to replace root node with the last element and sort that element down to be in order with heap. List's built-in pop() will always pop the last element.

<<<<<<< HEAD
Sorting down process: swap the root node with the last node in heap with list's built-in pop(). call helper function _sort_down with 0 index argument. Compare the swapped element with their child nodes and if either one of them is bigger than the swapped node, then swap them again and repeat the process until the node is a leaf node or their child nodes are no longer bigger than them.

update logic: traverse through heap list, find the p in heap that's equivalent to input patient, can use 'is' because they should be the same object. then set the urgency score of patient with new_urgency in the input. If new score is less than original urgency score, then we should try to sort it down, if new score is greater, then call sort with index from enumerate. If the score is same then do nothing. 

testing cases:  
    
=======
Sorting down process: swap the root node with the last node in heap with list's built-in pop(). call helper function _sort_down with 0 index argument. Compare the swapped element with their child nodes and if either one of them is bigger than the swapped node, then swap them again and repeat the process until the swapped node is a leaf node or their child nodes are no longer bigger than them.
>>>>>>> a9ab0ff4832ecc401147b70909bcc43c5a3fa404
