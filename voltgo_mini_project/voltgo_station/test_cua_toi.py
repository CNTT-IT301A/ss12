"""Bộ test tự viết cho các trường hợp cơ bản và trường hợp biên."""
import pytest
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac
from tram_sac import TramSac
from tien_sac import tien_sac
from do_hieu_nang import do_goi_het
from ai_thong_ke import bo_phien_xong


def test_queue_rong_va_roi_hang():
    q = LinkedQueue()
    with pytest.raises(IndexError):
        q.dequeue()
    assert q.roi_hang("X") is False

    q.enqueue("A")
    assert q.roi_hang("A") is True
    assert q.is_empty() is True
    assert q.tail is None

    q.enqueue("B")
    q.enqueue("C")
    assert q.roi_hang("C") is True
    assert q.to_list() == ["B"]
    q.enqueue("D")
    assert q.to_list() == ["B", "D"]


def test_stack_rong_va_clear():
    s = LinkedStack()
    with pytest.raises(IndexError):
        s.pop()
    with pytest.raises(IndexError):
        s.peek()
    s.push(10)
    s.push(20)
    s.clear()
    assert s.is_empty() is True
    assert s.size() == 0


def test_lich_sac_bien():
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None
    assert lich.huy_lich("51K-111.11") is False

    lich.dat_lich("51K-111.11")
    with pytest.raises(ValueError):
        lich.dat_lich("51K-111.11")

    lich.hoan_tac()
    lich.dat_lich("51K-222.22")
    # Thao tác mới phải xoá _lam_lai
    assert lich.lam_lai() is None


def test_tram_sac_luan_phien_va_loi():
    tram = TramSac()
    with pytest.raises(ValueError):
        tram.xe_den("SAI", "10")
    with pytest.raises(ValueError):
        tram.xe_den("51K-111.11", "105")
    with pytest.raises(ValueError):
        tram.xe_den("51K-111.11", "abc")

    tram.xe_den("51K-111.11", "10")
    with pytest.raises(ValueError):
        tram.xe_den("51k-111.11", "50")

    tram.xe_den("51K-222.22", "10")
    tram.xe_den("51K-333.33", "10")
    tram.xe_den("51K-444.44", "10")
    tram.xe_den("30A-999.99", "80")

    # 3 xe ưu tiên liên tiếp rồi phải gọi 1 xe thường
    assert tram.goi_xe() == "51K-111.11"
    assert tram.goi_xe() == "51K-222.22"
    assert tram.goi_xe() == "51K-333.33"
    assert tram.goi_xe() == "30A-999.99"
    assert tram.goi_xe() == "51K-444.44"
    assert tram.so_xe_cho() == (0, 0)


def test_tien_sac_cac_moc():
    assert tien_sac(0) == 0
    assert tien_sac(10) == 35000
    assert tien_sac(30) == 115000
    assert tien_sac(35) == 137500


def test_bo_phien_xong_khong_sua_goc():
    goc = [
        {"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"},
        {"bien_so": "51K-222.22", "kwh": 20, "trang_thai": "dang_sac"},
        {"bien_so": "51K-333.33", "kwh": 15, "trang_thai": "xong"},
    ]
    kq = bo_phien_xong(goc)
    assert len(goc) == 3
    assert [p["bien_so"] for p in kq] == ["51K-222.22"]


def test_do_goi_het_co_ban():
    kq = do_goi_het([10, 20])
    assert len(kq) == 2
    assert kq[0][0] == 10 and len(kq[0]) == 4
    assert kq[1][0] == 20 and len(kq[1]) == 4
