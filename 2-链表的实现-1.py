class SingleNode(object):
    def __init__(self, item):
        self.item = item
        self.next = None


class SingleLink(object):
    def __init__(self, node=None):
        self.head = node  # ?

    def is_empty(self):
        if self.head is None:
            return True
        else:
            return False

    def length(self):  # --> *---> *---> *--->None
        cur = self.head  # cur = self.head 就是让「巡道员 cur 站到火车头（第一个节点）上，准备开始遍历整列火车。
        '''
        cur = self.head          self.head → [10] → [20] → [30] → None
        
self.head → [10] ← cur
            [20]
            [30]
            None
            
        cur = cur.next 是 cur走向下一个节点 cur是节点对象
        cur
         ↓
        10 → 20 → 30 → None
        cur.val = 10（你脚下这节）
        cur.next = 20（你后面那节）
        
        所以while cur is not None  和 while cur.next is not None 的区别 能理解吧. 第二个是在最后一个停下来的
        '''
        count = 0
        while cur is not None:
            count += 1
            cur = cur.next
        return count

    def trav(self):
        cur = self.head
        while cur is not None:
            print(cur.item)
            cur = cur.next

    def add_top(self, item):  # 参数item 用item在方法中创建node对象
        new_node = SingleNode(item)  # !!!
        new_node.next = self.head
        # 不需要if判断
        self.head = new_node

    def append(self, item):  # 末尾添加 --> *---> *---> *--->None
        '''
        没有加if判断是不是空这种情况
        空的情况 cur = self.head 不成立 需要加空的情况去讨论
        '''

        new_node = SingleNode(item)
        if self.is_empty():
            self.head = new_node
        else:
            cur = self.head
            while cur.next is not None:
                cur = cur.next
            cur.next = new_node

    def remove_item(self, item):  # --> *---> *---> *--->None
        cur = self.head
        pre = None  # 初始化
        while cur is not None:
            if cur.item == item:
                if cur == self.head:
                    self.head = cur.next
                else:
                    pre.next = cur.next
                    return  # 要加return 去停止跳出循环
            else:
                pre = cur
                cur = cur.next  # 执行顺序很重要的,上下换个位置意义不一样


        '''
        思维性最强的是删除了 要考虑是否为表头 表头的处理和其他不一样 遍历,在找到元素后进行判断是不是表头 是的话怎么样 不是的话怎么样
        '''

    def search(self,item):
        cur = self.head
        while cur is not None:
            if cur.item == item:
                return cur
            else:
                cur = cur.next
        return False









