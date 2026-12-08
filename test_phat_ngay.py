"""5 test cho play_now (chạy: pytest -q)."""
import random

from phat_ngay import Playlist, play_now


def make_playlist(*codes):
    playlist = Playlist()
    for code in codes:
        playlist.add_last(code)
    return playlist


def count_nodes(playlist):
    # Đếm node thực sự nối từ head; dùng để kiểm tra size và tail luôn khớp với chuỗi liên kết
    count, current, last = 0, playlist.head, None
    while current is not None:
        count += 1
        last = current
        current = current.next
    return count, last


def test_bai_o_giua_len_dau_size_khong_doi():
    playlist = make_playlist("ZM001", "ZM002", "ZM003", "ZM004")
    assert play_now(playlist, "ZM003") is True
    assert playlist.to_text() == "ZM003 -> ZM001 -> ZM002 -> ZM004 -> None"
    assert playlist.size == 4 and playlist.tail.value == "ZM004"


def test_bai_o_cuoi_tail_lui_ve_bai_truoc_va_add_last_van_dung():
    playlist = make_playlist("ZM001", "ZM002", "ZM003", "ZM004")
    assert play_now(playlist, "ZM004") is True
    assert playlist.to_text() == "ZM004 -> ZM001 -> ZM002 -> ZM003 -> None"
    assert playlist.tail.value == "ZM003" and playlist.tail.next is None
    playlist.add_last("ZM005")                       # bài thêm sau đó phải hiện ra khi duyệt từ head
    assert playlist.to_text() == "ZM004 -> ZM001 -> ZM002 -> ZM003 -> ZM005 -> None"
    assert playlist.size == 5


def test_bai_da_o_dau_khong_lam_gi():
    playlist = make_playlist("ZM001", "ZM002", "ZM003")
    head_node = playlist.head
    assert play_now(playlist, "ZM001") is True
    assert playlist.head is head_node and playlist.size == 3
    assert playlist.to_text() == "ZM001 -> ZM002 -> ZM003 -> None" and playlist.tail.value == "ZM003"
    single = make_playlist("ZM001")                  # danh sách một bài
    assert play_now(single, "ZM001") is True and single.size == 1 and single.tail is single.head


def test_khong_co_bai_va_danh_sach_rong_tra_false():
    playlist = make_playlist("ZM001", "ZM002")
    assert play_now(playlist, "ZM999") is False
    assert playlist.to_text() == "ZM001 -> ZM002 -> None" and playlist.size == 2
    assert playlist.tail.value == "ZM002"
    empty = Playlist()
    assert play_now(empty, "ZM001") is False
    assert empty.head is None and empty.tail is None and empty.size == 0 and empty.to_text() == "None"


def test_ngau_nhien_giong_mo_hinh_list_va_cau_truc_luon_nhat_quan():
    random.seed(8)
    for length in range(1, 9):
        codes = [f"ZM{i:03d}" for i in range(length)]
        playlist, model = make_playlist(*codes), list(codes)
        for step in range(400):
            code = random.choice(codes + ["ZM999"])
            expected = code in model
            if expected:
                model.remove(code)
                model.insert(0, code)                # mô hình: chuyển lên đầu (chỉ dùng trong test để đối chiếu)
            assert play_now(playlist, code) is expected
            count, last = count_nodes(playlist)
            assert count == playlist.size == len(model)
            assert last is playlist.tail and playlist.tail.next is None
            assert playlist.to_text() == " -> ".join(model) + " -> None"
