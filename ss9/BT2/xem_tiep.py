
"""Nghiệp vụ danh sách "Xem tiếp" của ứng dụng FPT Play."""

MAX_SHOWS = 5


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class ContinueList:
    """Danh sách liên kết đơn có head và tail."""

    def __init__(self):
        self.head = None
        self.tail = None

    def to_text(self):
        """Có sẵn. Chuỗi dạng A -> B -> None."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def add_first(self, value):
        """Thêm một node vào đầu danh sách."""
        new_node = Node(value)

        # Nếu danh sách rỗng, node mới là cả head và tail.
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node

    def add_last(self, value):
        """Thêm một node vào cuối danh sách."""
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def count(self):
        """Đếm số node trong danh sách."""
        total = 0
        current = self.head

        while current is not None:
            total += 1
            current = current.next

        return total

    def find(self, value):
        """Tìm vị trí node, bắt đầu từ 0."""
        position = 0
        current = self.head

        while current is not None:
            if current.value == value:
                return position

            position += 1
            current = current.next

        return None

    def remove(self, value):
        """Xóa node đầu tiên có giá trị cần tìm."""
        current = self.head
        previous = None

        while current is not None:
            if current.value == value:

                # Nếu xóa node đầu tiên.
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next

                # Nếu xóa node cuối thì cập nhật tail.
                if current is self.tail:
                    self.tail = previous

                # Nếu danh sách rỗng thì cả hai bằng None.
                if self.head is None:
                    self.tail = None

                return True

            previous = current
            current = current.next

        return False


def make_list():
    """Tạo danh sách chương trình mẫu."""
    shows = ContinueList()

    for title in ["Cà phê sáng", "V-League vòng 5",
                  "Thời sự 19h", "Phim tối thứ Bảy"]:
        shows.add_last(title)

    return shows


def check_title(text):
    """Kiểm tra và chuẩn hóa tên chương trình."""
    title = text.strip()

    if len(title) < 1 or len(title) > 40:
        raise ValueError("Tên chương trình phải có từ 1 đến 40 ký tự")

    return title


def watch(shows, text):
    """Mở chương trình và đưa lên đầu danh sách."""
    title = check_title(text)

    current = shows.head
    previous = None

    # Kiểm tra chương trình đã tồn tại chưa.
    while current is not None:
        if current.value == title:

            # Nếu đã ở đầu thì không cần thay đổi.
            if previous is None:
                return None

            # Tách node khỏi vị trí cũ.
            previous.next = current.next

            # Nếu node là tail thì cập nhật tail.
            if current is shows.tail:
                shows.tail = previous

            # Đưa node lên đầu.
            current.next = shows.head
            shows.head = current

            return None

        previous = current
        current = current.next

    # Nếu chưa có thì thêm chương trình mới vào đầu.
    shows.add_first(title)

    # Nếu vượt quá 5 chương trình thì xóa chương trình cuối.
    if shows.count() > MAX_SHOWS:
        removed_title = shows.tail.value
        shows.remove(removed_title)
        return removed_title

    return None


def finish(shows, text):
    """Xóa chương trình đã xem xong."""
    title = check_title(text)

    if shows.remove(title):
        return title

    raise ValueError(f"Không có {title} trong danh sách xem tiếp")


def next_show(shows):
    """Lấy chương trình ở đầu danh sách."""
    if shows.head is None:
        return None

    return shows.head.value
