
class ArrayStack:
    def __init__(self):
        self.items = []

    def push(self, value):
        self.items.append(value)

    def pop(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("ngăn xếp rỗng")
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)


class Draft:
    def __init__(self):
        self.words = []
        self.undo_stack = ArrayStack()
        self.redo_stack = ArrayStack()

    def text(self):
        if len(self.words) == 0:
            return "(trống)"
        return " ".join(self.words)


def type_word(draft, text):
    word = text.strip()

    if len(word) < 1 or len(word) > 20 or any(char.isspace() for char in word):
        raise ValueError("Mỗi lần gõ một từ, 1 đến 20 ký tự")

    draft.words.append(word)
    draft.undo_stack.push(("gõ", word))

    while not draft.redo_stack.is_empty():
        draft.redo_stack.pop()

    return word


def delete_word(draft):
    if len(draft.words) == 0:
        raise ValueError("Tin nhắn đang trống")

    word = draft.words.pop()
    draft.undo_stack.push(("xóa", word))

    while not draft.redo_stack.is_empty():
        draft.redo_stack.pop()

    return word


def undo(draft):
    if draft.undo_stack.is_empty():
        raise ValueError("Không có thao tác để hoàn tác")

    action = draft.undo_stack.pop()
    action_type, word = action

    if action_type == "gõ":
        draft.words.pop()
    else:
        draft.words.append(word)

    draft.redo_stack.push(action)

    return action


def redo(draft):
    if draft.redo_stack.is_empty():
        raise ValueError("Không có thao tác để làm lại")

    action = draft.redo_stack.pop()
    action_type, word = action

    if action_type == "gõ":
        draft.words.append(word)
    else:
        draft.words.pop()

    draft.undo_stack.push(action)

    return action
