"""Danh sách phát của Zing MP3: danh sách liên kết đơn có head, tail, size."""


class Node:
    # Một bài trong danh sách phát: mã bài và liên kết tới bài kế tiếp
    def __init__(self, value):
        self.value = value
        self.next = None


class Playlist:
    # Danh sách liên kết đơn: head là bài đầu, tail là bài cuối, size là số bài
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def add_first(self, value):
        node = Node(value)
        node.next = self.head
        self.head = node
        if self.tail is None:       # danh sách đang rỗng thì bài mới cũng là bài cuối
            self.tail = node
        self.size += 1

    def add_last(self, value):
        node = Node(value)
        if self.tail is None:       # danh sách đang rỗng
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
        self.size += 1

    def find(self, value):
        # Trả về node có mã value, không có thì trả về None
        current = self.head
        while current is not None:
            if current.value == value:
                return current
            current = current.next
        return None

    def to_text(self):
        # "ZM001 -> ZM002 -> None": duyệt từ head tới hết
        text = ""
        current = self.head
        while current is not None:
            text += current.value + " -> "
            current = current.next
        return text + "None"


def play_now(playlist, code):
    # Chuyển bài có mã code lên đầu danh sách phát. Trả True nếu bài có trong danh sách, False nếu không.
    # Chuyển CHÍNH node đó lên đầu (không tạo node mới) nên size không đổi, không cần tăng hay giảm.

    # 1) Danh sách rỗng: không có gì để chuyển (không được truy cập head.next khi head là None)
    if playlist.head is None:
        return False

    # 2) Bài đã ở đầu: không làm gì. Vòng tìm bên dưới xét prev.next nên không bao giờ xét tới head,
    #    phải kiểm tra riêng ở đây
    if playlist.head.value == code:
        return True

    # 3) Tìm node đứng TRƯỚC bài cần chuyển (prev), bắt đầu từ head
    prev = playlist.head
    while prev.next is not None and prev.next.value != code:
        prev = prev.next
    node = prev.next
    if node is None:            # duyệt hết danh sách mà không thấy: giữ nguyên, trả False
        return False

    # 4) Gỡ node ra: nối bài đứng trước sang bài đứng sau
    prev.next = node.next
    # 5) Bài vừa gỡ là bài cuối thì tail phải lùi về bài đứng trước, nếu không tail trỏ vào node đã bị gỡ
    if node is playlist.tail:
        playlist.tail = prev

    # 6) Đưa node lên đầu
    node.next = playlist.head
    playlist.head = node
    return True


playlist = Playlist()
for code in ["ZM001", "ZM002", "ZM003", "ZM004"]:
    playlist.add_last(code)
print("Phát ngay ZM003:", play_now(playlist, "ZM003"))
print("Danh sách phát:", playlist.to_text(), "| số bài:", playlist.size)
print("Phát ngay ZM004:", play_now(playlist, "ZM004"))
print("Danh sách phát:", playlist.to_text(), "| bài cuối:", playlist.tail.value)
print("Phát ngay ZM004 lần nữa:", play_now(playlist, "ZM004"))
print("Phát ngay ZM999:", play_now(playlist, "ZM999"))
playlist.add_last("ZM005")
print("Danh sách phát:", playlist.to_text(), "| số bài:", playlist.size)

# Danh sách mới tạo, chưa có bài nào
empty = Playlist()
print("Phát ngay trên danh sách mới:", play_now(empty, "ZM001"))
