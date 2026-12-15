
from hang_doi import LinkedQueue


def test_roi_o_to_cuoi_hang():
    q = LinkedQueue()

    for ma in ("PS-111", "PS-222", "PS-333"):
        q.enqueue(ma)

    assert q.roi_hang("PS-333") is True
    assert q.to_list() == ["PS-111", "PS-222"]
    assert q.size() == 2
    assert q.tail.value == "PS-222"
    assert q.tail.next is None

    q.enqueue("PS-444")

    assert q.to_list() == ["PS-111", "PS-222", "PS-444"]
    assert q.size() == 3
    assert q.tail.value == "PS-444"


def test_roi_o_to_dau_hang():
    q = LinkedQueue()

    q.enqueue("PS-111")
    q.enqueue("PS-222")

    assert q.roi_hang("PS-111") is True
    assert q.to_list() == ["PS-222"]
    assert q.size() == 1
    assert q.head is q.tail

    assert q.roi_hang("PS-222") is True
    assert q.size() == 0
    assert q.head is None and q.tail is None
    assert q.roi_hang("PS-999") is False
