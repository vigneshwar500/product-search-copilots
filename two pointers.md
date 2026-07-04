two pointers



use two indices (often left and right,or slow and fast)to scan from:

both ends towards center,or same start with different speeds instead of nested loops,you smartly move these pointers



look for these clues in a problem







stack is last in first out







monotonic stack

a monotonic stack is a stack that always maintains element in:

increase order OR decreasing order while pushing and popping



create an empty dictionary

for every element get the compliment

compliment = target - element

check whether the compliment is given or not:

if it is there return i,value

if it is not there append value:position in dictionary





variation sliding window

constant window

variable length window

no of subarrays where condition

longest substring or shortest substring



every time compare the sum with maximum sum

if the current is greater than the maximum sum update it

time complexity is 0(n^2)





create a starting window with l = 0 and r = k-1

calculate the sum of starting window

by using

current sum(num\[l:r+1])

check whether the current sum is greater than max sum or not

sum of first sum with sliding is done





to calculate the sum of sub array l+=1 r+=1

now calculate the sum of

current sum =















1. append the root in s1
2. pop from s1,after popping check:
3. &#x20;- if there is left,append it into s1







to perform bfs we are going to use queues





in binary search tree is a tree in which per any given node all the values in left sub tree must be smaller and all the values in the left sub tree must be larger







floor algorithm

first check left part of tree

in the left part get the maximum by traversing right part of the sub tree



ceil algorithm

in the right sub tree get the minimum by traversing the left part







ceil

for every node first get the largest

and then get the smallest largest

for every iteration update the ceil value

&#x20;



floor

first find smallest value

find the largest among smallest





for every iteration left-> length of q

keep on adding level\_ nodes

for every level append level\_node

once the q is empty result array will have nested bfs







views

left view

the nodes that are visible when you stand left side of tree

right view

\------------------------------------------right side of tree

top view

\---------------------------------------on top of tree

bottom view

\----------------------------------------when you stand below the tree





to get the top view we want to

for calculating horizontal distance we consider root node as point of reference hd = -1

if it travels right of node hd =



the nodes with same horizontal distance

node 5 is hidden by node 1







q.append((root,0))

while len(q)!=0:

ele,hd = q.popleft()

if hd not in dict a:





height of binary tree from root node to leaf node

if the tree is empty height is -1

if tree is not empty

longest path:1-q-4

number of edges in longest path is 2 so the eight is 2



def count\_leaves(root):

if root==None:

return 0

if root.left==None and root.right









dataset

\[stock data]

&#x20;mximum price

1 sec -> 100

tc -> max/min-> 0(n)

data streams

&#x20;

heap is complete binary tree where every parent node is less than = to child node or every parent node = child node

min heap max heap- parent node less than = child node



if we convert complete binary tree into a list for a particular node I the left node will at 2i+1

the right child will be at 2i+2 and the parent will be at I -1 floor division





leetcode 561

\[1,5,2,10] ->(1,5),(2,10)

\[1,2,5,10]

sum of the minimums= 1+2 = 3

minimum of 1,2 is 1

after sorting all the smaller elements are in one group and all larger elements are in one group

if I get the minimum from model 2 there will be smallest value from the entire list

if I get the minimum from larger group it will be the best minimum largest number







insertion in a heap

to insert a new element in a heap we first add the element at the end of the array

we compare the added elemnt with its parent and swap them if the heap property is violated



insert 11 at the end 10,9,8,7,6,5,4,11

for change 11 the parent is i-1/2

value for I for 11 is 7

parent = 7-1/2n



the position of chain 11 is 3 the parent position wil be at 3-1/2



replace the root element with the last element in the array

compare the root element and swap it with the larger child(if you09:13



this functions removes and returns the smallest item from the list







graph

grap is non linear data structure which has nodes and data structure

a graph has it is with the data is stored

edges

its the connection between two nodes

the number of edges for the two nodes



adj\[u].append(v)

adj\[v].append(u)



deleting a vertex from the graph means:

removing all the instances(v) in the values of nodes

and deleting that node v from the dictionary



traversal

bfs and dfs

bfs traversal

to implement bfs traversal we are going to use queues

create a set called visited to keep tracking of the notes that are already visited

for every node in the graph set the default values in visited as false

create an empty queue

start the bfs from the given node and make the visited value at the nide as true

pop from the queue and insert the neighbour of the popped element into the queue

do this until the queue is empty





26

189

283

268

485

136

1

75

53

169

122

125

73

48

54

74

240

509

912

704

35

34

33

81

153

162

344

1021

1511

242

796

14

205

206

76

328

20

155

232

225

496

167

11

42

15

3

560

56

94

144

145

102

104

111

100

101

226

546

103

235



left joint quries union right joint quries

that is full joint





database schema ->ER MODEL ->RELATIONAL MODEL ->SQL QUERIES



ATTRIBUTE

\-SIMPLE

\-COMPOSITE

\-SINGLE VALUED

\-MULTI VALUED

\-STORED

\-DERIVED

\-COMPOSITE

&#x20;SUB QURIES

SELECT\*FROM emp WHERE dept\_id = (SELECT dept\_id FROM dept WHERE dept\_name



in sub queries we don't have duplicates but in joins we have duplicates

