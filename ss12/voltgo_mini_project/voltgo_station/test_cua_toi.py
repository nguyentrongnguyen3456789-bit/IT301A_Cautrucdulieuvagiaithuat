"""Test của tôi cho FR-01 - FR-03 (tập trung trường hợp biên)."""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong_dequeue_bao_loi():
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0
    try:
        q.dequeue()
        assert False, "phải báo IndexError"
    except IndexError as e:
        assert str(e) == "hàng đợi rỗng"


def test_queue_mot_phan_tu_head_tail_ve_none():
    q = LinkedQueue()
    q.enqueue("A")
    assert q.head is q.tail
    assert q.dequeue() == "A"
    assert q.head is None and q.tail is None
    assert q.size() == 0


def test_queue_lay_het_roi_them_lai():
    q = LinkedQueue()
    for x in [1, 2, 3]:
        q.enqueue(x)
    for _ in range(3):
        q.dequeue()
    q.enqueue(9)
    assert q.to_list() == [9]
    assert q.head is q.tail
    q.enqueue(10)
    assert q.to_list() == [9, 10]
    assert q.tail.value == 10
    assert q.size() == 2


def test_queue_roi_hang_dau_giua_cuoi_duy_nhat():
    q = LinkedQueue()
    for x in ["A", "B", "C", "D"]:
        q.enqueue(x)
    assert q.roi_hang("A") is True
    assert q.head.value == "B" and q.size() == 3
    assert q.roi_hang("D") is True
    assert q.tail.value == "C" and q.tail.next is None and q.size() == 2
    assert q.roi_hang("Z") is False
    assert q.to_list() == ["B", "C"] and q.size() == 2
    assert q.roi_hang("B") is True
    assert q.roi_hang("C") is True
    assert q.head is None and q.tail is None and q.size() == 0
    q.enqueue("X")
    assert q.to_list() == ["X"] and q.tail.value == "X"


def test_queue_roi_hang_chi_bo_node_dau_tien_trung():
    q = LinkedQueue()
    for x in ["A", "B", "A"]:
        q.enqueue(x)
    assert q.roi_hang("A") is True
    assert q.to_list() == ["B", "A"]


def test_stack_rong_va_clear():
    s = LinkedStack()
    for ham in (s.pop, s.peek):
        try:
            ham()
            assert False, "phải báo IndexError"
        except IndexError as e:
            assert str(e) == "ngăn xếp rỗng"
    s.push(1)
    s.push(2)
    assert s.peek() == 2 and s.size() == 2
    s.clear()
    assert s.is_empty() is True and s.size() == 0
    s.push(5)
    assert s.pop() == 5


def test_lich_dat_trung_va_huy_khong_co():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    try:
        lich.dat_lich("51K-111.11")
        assert False, "phải báo ValueError"
    except ValueError as e:
        assert str(e) == "Xe đã có lịch sạc"
    assert lich.ds_lich == ["51K-111.11"]
    assert lich.huy_lich("30A-000.00") is False
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.hoan_tac() is None


def test_lich_huy_o_dau_cuoi_roi_hoan_tac_ve_dung_cho():
    lich = LichSac()
    for bs in ["A", "B", "C"]:
        lich.dat_lich(bs)
    assert lich.huy_lich("A") is True
    assert lich.hoan_tac() == "A"
    assert lich.ds_lich == ["A", "B", "C"]
    assert lich.huy_lich("C") is True
    assert lich.hoan_tac() == "C"
    assert lich.ds_lich == ["A", "B", "C"]
    assert lich.huy_lich("B") is True
    assert lich.hoan_tac() == "B"
    assert lich.ds_lich == ["A", "B", "C"]


def test_lich_hoan_tac_nhieu_buoc_roi_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    lich.huy_lich("A")
    assert lich.hoan_tac() == "A"
    assert lich.hoan_tac() == "B"
    assert lich.ds_lich == ["A"]
    assert lich.lam_lai() == "B"
    assert lich.ds_lich == ["A", "B"]
    assert lich.lam_lai() == "A"
    assert lich.ds_lich == ["B"]
    assert lich.lam_lai() is None


def test_lich_thao_tac_moi_sau_hoan_tac_mat_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    lich.hoan_tac()
    lich.dat_lich("C")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["A", "C"]
    lich.hoan_tac()
    lich.huy_lich("A")
    assert lich.lam_lai() is None


def test_lich_thao_tac_loi_khong_lam_mat_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    lich.hoan_tac()
    assert lich.huy_lich("Z") is False
    assert lich.lam_lai() == "A"
