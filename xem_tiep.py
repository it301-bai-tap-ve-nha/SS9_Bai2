"""Nghiệp vụ danh sách "Xem tiếp" của ứng dụng FPT Play.

Danh sách là danh sách liên kết đơn có head (chương trình xem gần nhất) và tail (chương trình lâu nhất chưa xem lại).
Giữ tối đa MAX_SHOWS chương trình. Không dùng list Python để lưu danh sách.
"""

MAX_SHOWS = 5


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class ContinueList:
    """Danh sách liên kết đơn có head, tail."""

    def __init__(self):
        self.head = None
        self.tail = None

    def to_text(self):
        """Có sẵn. Chuỗi dạng "A -> B -> None"."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def add_first(self, value):
        """Thêm value vào đầu (trước head); danh sách rỗng thì node mới cũng là tail."""
        node = Node(value, self.head)
        self.head = node
        if self.tail is None:
            self.tail = node

    def add_last(self, value):
        """Thêm value vào cuối (sau tail)."""
        node = Node(value)
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node

    def count(self):
        """Số node, đếm bằng cách duyệt từ head."""
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def find(self, value):
        """Vị trí (đếm từ 0) của node đầu tiên có giá trị value, không có trả None."""
        position = 0
        current = self.head
        while current is not None:
            if current.value == value:
                return position
            current = current.next
            position += 1
        return None

    def remove(self, value):
        """Xóa node đầu tiên có giá trị value, trả True; không có trả False. Giữ đúng head, tail ở mọi trường hợp."""
        if self.head is None:
            return False

        # Trường hợp node cần xóa nằm ngay ở đầu danh sách
        if self.head.value == value:
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            return True

        # Duyệt tìm node đứng ngay trước node cần xóa
        prev = self.head
        while prev.next is not None:
            if prev.next.value == value:
                target = prev.next
                prev.next = target.next
                if target is self.tail:
                    self.tail = prev
                return True
            prev = prev.next

        return False


def make_list():
    """Có sẵn. Danh sách mẫu, chương trình xem gần nhất đứng đầu."""
    shows = ContinueList()
    for title in ["Cà phê sáng", "V-League vòng 5", "Thời sự 19h", "Phim tối thứ Bảy"]:
        shows.add_last(title)
    return shows


def check_title(text):
    """Tên bỏ khoảng trắng hai đầu; rỗng hoặc dài hơn 40 ký tự báo ValueError("Tên chương trình phải có từ 1 đến 40 ký tự")."""
    title = str(text).strip()
    if not 1 <= len(title) <= 40:
        raise ValueError("Tên chương trình phải có từ 1 đến 40 ký tự")
    return title


def watch(shows, text):
    """Người dùng mở chương trình text: đưa lên đầu (đã có thì chuyển lên, không lặp). Vượt MAX_SHOWS thì bỏ chương trình ở tail.
    Trả về tên chương trình bị bỏ, hoặc None."""
    title = check_title(text)

    # Nếu chương trình đã đứng sẵn ở đầu thì giữ nguyên
    if shows.head is not None and shows.head.value == title:
        return None

    # Xóa bản cũ nếu có rồi đưa lên đầu danh sách
    shows.remove(title)
    shows.add_first(title)

    # Nếu vượt quá giới hạn tối đa thì loại bỏ chương trình cũ nhất ở cuối
    if shows.count() > MAX_SHOWS:
        dropped_title = shows.tail.value
        shows.remove(dropped_title)
        return dropped_title

    return None


def finish(shows, text):
    """Xem xong: xóa chương trình text, trả về tên; không có báo ValueError("Không có <tên> trong danh sách xem tiếp")."""
    title = check_title(text)
    if not shows.remove(title):
        raise ValueError(f"Không có {title} trong danh sách xem tiếp")
    return title


def next_show(shows):
    """Chương trình ở head, danh sách rỗng trả None."""
    return shows.head.value if shows.head is not None else None