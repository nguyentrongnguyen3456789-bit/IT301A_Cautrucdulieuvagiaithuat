
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class Playlist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def add_first(self, code):
        node = Node(code, self.head)
        self.head = node

        if self.tail is None:
            self.tail = node

        self.size += 1

    def add_last(self, code):
        node = Node(code)

        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node

        self.size += 1

    def to_text(self):
        parts = []
        current = self.head

        while current is not None:
            parts.append(current.value)
            current = current.next

        return " -> ".join(parts + ["None"])


playlist = Playlist()

playlist.add_last("ZM001")
playlist.add_last("ZM002")
playlist.add_last("ZM003")

playlist.add_first("ZM000")

print("Danh sách phát:", playlist.to_text())
print("Bài cuối danh sách:", playlist.tail.value)
print("Số bài:", playlist.size)

morning = Playlist()
morning.add_first("ZM010")
morning.add_last("ZM011")

print("Danh sách buổi sáng:", morning.to_text())
