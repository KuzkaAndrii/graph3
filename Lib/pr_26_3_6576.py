import sys
INF = sys.maxsize
class PQElement:
    def __init__(self, key=None, priority=INF):
        self.mKey = key
        self.mPriority = priority

    def updatePriority(self, priority):
        self.mPriority = priority

    def key(self):
        return self.mKey

    def __le__(self, other):
        return self.mPriority <= other.mPriority

    def __lt__(self, other):
        return self.mPriority < other.mPriority

    def __gt__(self, other):
        return self.mPriority > other.mPriority

    def __ge__(self, other):
        return self.mPriority >= other.mPriority

    def __str__(self):
        return "(item: {}, priority: {})".format(self.mKey, self.mPriority)


class PriorityQueue:
    def __init__(self):
        self.mItems = [PQElement(0, 0)]
        self.mSize = 0
        self.mElementsMap = {}
    def empty(self):
        return len(self.mItems) == 1

    def insert(self, key, priority):
        el = PQElement(key, priority)
        self.mSize += 1
        self.mItems.append(el)
        self.mElementsMap[key]=self.mSize
        self.siftUp()

    def extractMinimum(self):
        root = self.mItems[1].key()
        self.swap(1, -1)
        self.mItems.pop()
        del self.mElementsMap[root]
        self.mSize -= 1
        self.siftDown()
        return root

    def swap(self, i, j):
        pos_i = self.mItems[i].key()
        pos_j = self.mItems[j].key()
        self.mElementsMap[pos_i] = j
        self.mElementsMap[pos_j] = i
        self.mItems[i], self.mItems[j] = self.mItems[j], self.mItems[i]

    def siftDown(self):
        i = 1
        while (2 * i) <= self.mSize:
            left = 2 * i
            right = 2 * i + 1
            min_child = self.minChild(left, right)
            if self.mItems[i] > self.mItems[min_child]:
                self.swap(min_child, i)
            else:
                break
            i = min_child

    def siftUp(self):
        i = len(self.mItems) - 1
        while i > 1:
            parent = i // 2
            if self.mItems[i] < self.mItems[parent]:
                self.swap(parent, i)
            else:
                break
            i = parent

    def minChild(self, left_child, right_child):
        if right_child > self.mSize:
            return left_child
        else:
            if self.mItems[left_child] < self.mItems[right_child]:
                return left_child
            else:
                return right_child

    def __contains__(self, item):
        return item in self.mElementsMap

    def updatePriority(self, key, priority):
        i = self.mElementsMap[key]
        self.mItems[i].updatePriority(priority)
        while i > 1:
            parent = i // 2
            if self.mItems[i] < self.mItems[parent]:
                self.swap(parent, i)
            else:
                break
            i = parent
        return True

    def __str__(self):
        res = ""
        for i in range(1, self.mSize + 1):
            res += str(self.mItems[i]) + "\n"
        return res
if __name__=='__main__':
    t = int(input())
    while t!=0:
        t-=1
        n, m, p, q = map(int, input().split())
        p, q = p - 1, q - 1
        graph = [[] for _ in range(n)]
        cost = None
        for i in range(m):
            a, b, w = map(int, input().split())
            a, b = a - 1, b - 1
            graph[a].append((b, w))
            graph[b].append((a, w))
            if (a == p and b == q) or (a == q and b == p):
                cost = w
        if cost is None:
            print("NO")
            exit(0)
        prices=[INF]*n
        queue=PriorityQueue()
        for i in range(n):
            queue.insert(i, INF)
        prices[p]=0
        queue.updatePriority(p, 0)
        used = [False] * n
        while not queue.empty():
            u = queue.extractMinimum()
            if u == q:
                break
            used[u]=True
            for v, w in graph[u]:
                if not used[v]:
                    max_edge_on_path = max(prices[u], w)
                    if prices[v] > max_edge_on_path:
                        prices[v] = max_edge_on_path
                        queue.updatePriority(v, prices[v])
        if prices[q] >= cost:
            print('YES')
        else:
            print('NO')