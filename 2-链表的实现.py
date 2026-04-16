#
class SingleNode(object):
    # 链表节点的实现
    def __init__(self, item):
        # 存放元素
        self.item = item
        # self.next = next  描述一个单独节点 节点的链接域指向None
        # next 标识下一个节点
        self.next = None


class SingleLinkList(object):
    def __init__(self, node=None):
        self.head = node  # self.head 本质上就是一个普通变量，你可以给它赋任何值，只是给非节点的值会让链表完全失去意义，甚至直接报错。
    # 判空  Python 是动态类型语言，变量的类型完全由你赋的值决定，不会在定义时锁死类型
# #你给它 SingleNode 对象 → 它就是链表头节点
# 你给它 None → 它就是空链表
# 你给它 123、"abc"、[1,2,3] → 语法上完全合法，不会报错
    # 语法上：Python 不会拦你，赋值完全成功
    # 逻辑上：链表彻底报废，所有核心方法直接崩溃
    # 本质：你破坏了链表的数据结构约定
    def is_empty(self):

        if self.head is None:  # 虽然 == None 能运行，但 Python 官方更推荐使用 is 关键字，因为它更高效、更严谨（专门用于比较身份 / 内存地址）。
            return True
        else:
            return False

        # 链表长度
    def length(self):
        count = 0
        cur = self.head
        while cur is not None:
            cur = cur.next  # 这个逻辑上有点错误 是先移动后计数.
            count += 1
# 遍历
    
    def travel(self):
        cur = self.head
        while cur is not None:
            print(cur.item)
            cur = cur.next
# 链表头部添加

    def add_top(self, item):
        new_node = SingleNode(item)
        new_node.next = self.head  # 假设-->A--->B--->C self.head永远指向第一个位置 这里的self.head放着一个旧第一A的地址
        self.head = new_node  # 更新头指针

    def append(self, item):
        node = SingleNode(item)
        if self.is_empty():
            self.head = node
        else:
            cur = self.head  # 游标cur 从头出发
            while cur.next is not None:  # 只要cur.next不是为None就一直执行 ,只要我后面还有人我就继续走
                cur = cur.next
            cur.next = node  # 既然我们已经找到了最后一个节点，只要把它的 next 指针，指向新节点，新节点就成功加入队伍了！

    def remove(self, item):
        cur = self.head  # cur初始化 从头指针开始
        pre = None  # pre 节点前驱 初始化 因为节点前驱是空 用None
        while cur is not None:
            if cur.item == item:
                # 第一种情况,节点是头节点
                if cur == self.head:
                # 直接让头指针指向下一个
                    self.head = cur.next
                # 节点不是头节点,是中间或者末尾的情况
                else:
                    pre.next = cur.next
                    return  # return的作用:删除后退出程序 不加的话,程序删除第一个节点后 会继续遍历 . 完成任务就要退出
            # 如果cur.item != item 的情况下, 我们更新一下,pre,都向下走
            else:
                pre = cur
                cur = cur.next

    def search(self, item):
        cur = self.head
        while cur.next is not None:
            if cur.item == item:
                return cur
            else:
                cur = cur.next

            return False
        '''
        =赋值:右边赋值给左边
        =指向:左边指向右边  
        把旧的self.head地址(指向A)给了new_node.next 
        
        如果先执行 self.head = node，再执行 node.next = self.head：
头指针直接指向 X，彻底丢失了原链表 A 的地址
再给 X 的next赋值时，只能指向 X 自己，形成死循环，原链表彻底消失！

node.next = self.head
# 左手      # 右手拿的--->A
右边 放的是 self.head（原来的头）。
左边 放的是 node.next（新节点的指针）。
执行结果：右边的东西，强行塞进了左边的位置里。
所以，结果就是 node.next 拿到了 self.head 的指向  
把 self.head 手里的那个地址（id (a)），复制一份，放进 node.next 里
self.head 没变
节点 A 没变
只是 node.next 现在也拿到了同一个地址
所以结果就是：
node.next 指向了 A
self.head 仍然指向 A
        '''
'''
我们是在用python去模拟单向链表
赋值 = 模拟指针指向谁

 我们在干什么？
我们在手写一个链表！
不是用 Python 现成的 list，
而是自己造一个链表数据结构。
链表 = 一个个节点串起来，靠 next 指向下一个。

为什么需要 cur？（核心答案）
因为：
self.head 是队长，绝对不能乱动！
你一动手改 self.head，整个链表就丢了！
但是 ——
尾插法需要跑到最后一个节点
你不能让队长（head）跑去跑回，
所以必须雇一个跑腿的！
这个跑腿的，就是 cur

cur = 临时跑腿的指针
head：永远指向链表头部，不能动
cur：随便跑，用来遍历、查找、修改
'''

# 尾插法添加

'''
Q:那python怎么知道node是SingleNode的? 只有知道node是SingNode创建的 才知道又.next属性把?
A:Python 运行时根本不 “知道” node 是 SingleNode，它只在你真正访问 .next 的那一刻，才去检查这个对象有没有这个属性。
  Python（动态语言）：只在运行时、真正用到属性 / 方法的那一刻，才去检查对象有没有这个属性

：真正访问 .next 时，才会检查
比如你调用 length() 方法：
python
运行
def length(self):
    count = 0
    cur = self.head  # cur = self.head，此时还是不检查
    while cur is not None:  # 只检查 cur 是不是 None
        cur = cur.next  # ⚠️ 关键：这里才真正检查 cur 有没有 .next 属性！
        count += 1
当代码执行到 cur.next 这一行时，Python 才会做一件事：
「cur 这个对象，到底有没有叫 next 的属性？」
如果 cur 是 SingleNode 对象 → 有 .next → 正常执行
如果 cur 是 "abc" 这种字符串 → 没有 .next → 直接抛出 AttributeError: 'str' object has no attribute 'next'

Python 不会提前知道 node 是 SingleNode，它只在你访问 .next 的那一刻，才检查对象有没有这个属性
动态类型的本质：「用的时候才检查」，而不是「定义的时候就锁死」
想要提前校验，只能手动加 isinstance 检查，从源头保证类型正确


'''
'''
1. 错误示范：while cur.next is not None
假设我们的链表是：[1] -> [2] -> [3] -> None
如果你的循环条件是 while cur.next is not None，程序执行过程如下：
第一轮：cur 指向 1
检查 cur.next（也就是 2）存在。
进入循环，检查 1 是否是目标元素。
cur = cur.next (指向 2)
第二轮：cur 指向 2
检查 cur.next（也就是 3）存在。
进入循环，检查 2 是否是目标元素。
cur = cur.next (指向 3)
第三轮：cur 指向 3
检查 cur.next（也就是 None）不存在。
直接退出循环！ ❌
结果： 代码根本没有检查节点 3！程序直接漏掉了最后一个元素。
2. 正确示范：while cur is not None
同样的链表 [1] -> [2] -> [3] -> None
循环条件是 while cur is not None：
第一轮：cur 指向 1
检查 cur 存在。
进入循环，检查 1。
cur = cur.next (指向 2)
第二轮：cur 指向 2
检查 cur 存在。
进入循环，检查 2。
cur = cur.next (指向 3)
第三轮：cur 指向 3
检查 cur 存在。
进入循环，检查 3。✅ 检查到了！
cur = cur.next (指向 None)
第四轮：cur 指向 None
检查 cur 不存在。
退出循环。
结果： 1、2、3 所有节点都检查到了，完美遍历。
你之所以会想到 cur.next，可能是混淆了遍历链表和 ** 追加元素（append）** 的场景：
遍历查找（你的代码）：
目的：要看每个节点里存的值。
条件：必须包含当前节点 cur。
写法：while cur is not None
追加元素（Append）：
目的：找到链表的尾巴（最后一个节点），把新节点接在后面。
条件：只要找 cur.next 为空的那个节点（最后一个）。
写法：while cur.next is not None
总结
while cur is not None：从头到尾，每一个节点都检查（用于查找、删除）。
while cur.next is not None：走到倒数第二个节点停下，不管最后一个节点（用于追加、插入）。
你的代码是 search（查找），必须确保每一个元素都被检查到，所以必须用 while cur is not None。
'''



