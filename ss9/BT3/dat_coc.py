
"""Nghiệp vụ danh sách đặt cọc trước điện thoại mới của CellphoneS.

Danh sách liên kết đơn có head và tail.
Vị trí người dùng nhập bắt đầu từ 1, chỉ số trong code bắt đầu từ 0.
Không dùng list Python để lưu danh sách.
"""

PAGE_SIZE = 3


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PreorderList:
    """Danh sách liên kết đơn có head, tail."""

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

    def count(self):
        """Đếm số node trong danh sách."""
        total = 0
        current = self.head

        while current is not None:
            total += 1
            current = current.next

        return total

    def add_last(self, value):
        """Thêm node vào cuối danh sách."""
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def get(self, index):
        """Lấy giá trị tại chỉ số index, bắt đầu từ 0."""
        if index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")

        current = self.head
        position = 0

        while current is not None:
            if position == index:
                return current.value

            current = current.next
            position += 1

        raise IndexError("Chỉ số ngoài phạm vi")

    def insert_at(self, index, value):
        """Chèn node tại chỉ số index."""
        if index < 0 or index > self.count():
            raise IndexError("Chỉ số ngoài phạm vi")

        new_node = Node(value)

        # Chèn vào đầu danh sách.
        if index == 0:
            new_node.next = self.head
            self.head = new_node

            if self.tail is None:
                self.tail = new_node

            return

        # Tìm node đứng trước vị trí cần chèn.
        previous = self.head
        position = 0

        while position < index - 1:
            previous = previous.next
            position += 1

        new_node.next = previous.next
        previous.next = new_node

        # Nếu chèn vào cuối thì cập nhật tail.
        if new_node.next is None:
            self.tail = new_node

    def remove_at(self, index):
        """Xóa node tại chỉ số index và trả về giá trị."""
        if index < 0 or index >= self.count():
            raise IndexError("Chỉ số ngoài phạm vi")

        # Xóa node đầu tiên.
        if index == 0:
            removed = self.head
            self.head = self.head.next

            if self.head is None:
                self.tail = None

            return removed.value

        # Tìm node đứng trước node cần xóa.
        previous = self.head
        position = 0

        while position < index - 1:
            previous = previous.next
            position += 1

        removed = previous.next
        previous.next = removed.next

        # Nếu xóa node cuối thì cập nhật tail.
        if removed is self.tail:
            self.tail = previous

        return removed.value


def make_list():
    """Có sẵn. Tạo danh sách mẫu KH101 đến KH105."""
    customers = PreorderList()

    for k in range(101, 106):
        customers.add_last("KH%d" % k)

    return customers


def check_code(customers, text):
    """Kiểm tra định dạng mã và mã đã tồn tại."""
    code = text.strip().upper()

    if len(code) != 5 or code[:2] != "KH" or not code[2:].isdigit():
        raise ValueError("Mã khách phải có dạng KH và 3 chữ số")

    current = customers.head

    while current is not None:
        if current.value == code:
            raise ValueError(f"Khách {code} đã có trong danh sách")

        current = current.next

    return code


def parse_position(text, largest):
    """Kiểm tra vị trí nhập vào."""
    value = text.strip()

    if not value.isdigit():
        raise ValueError("Vị trí phải là số nguyên")

    position = int(value)

    if position < 1 or position > largest:
        raise ValueError(f"Vị trí phải từ 1 đến {largest}")

    return position


def deposit(customers, text):
    """Thêm khách đặt cọc vào cuối danh sách."""
    code = check_code(customers, text)
    position = customers.count() + 1

    customers.add_last(code)

    return code, position


def prioritize(customers, text, position_text):
    """Chèn khách ưu tiên vào vị trí được chọn."""
    # Kiểm tra mã trước, sau đó mới kiểm tra vị trí.
    code = check_code(customers, text)

    position = parse_position(
        position_text,
        customers.count() + 1
    )

    customers.insert_at(position - 1, code)

    return code, position


def cancel_at(customers, position_text):
    """Hủy suất đặt cọc theo vị trí."""
    total = customers.count()

    if total == 0:
        raise ValueError("Danh sách đặt cọc đang trống")

    position = parse_position(position_text, total)
    code = customers.remove_at(position - 1)

    return code, position


def page(customers, start_text):
    """Lấy tối đa 3 khách từ vị trí bắt đầu."""
    total = customers.count()
    start = parse_position(start_text, total)

    result = []
    current = customers.head
    position = 1

    while current is not None and len(result) < PAGE_SIZE:
        if position >= start:
            result.append((position, current.value))

        current = current.next
        position += 1

    return result
