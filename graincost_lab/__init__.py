"""Kiểm chứng số học chính xác abstract arXiv:2612.45337.

Mô hình đồ chơi tự dựng theo đúng cấu trúc abstract mô tả: chi phí một
grain (cỡ đơn vị đọc) = bất định phát âm + chi phí lưu trữ mỗi đơn vị
+ chi phí mỗi link tăng theo mức độ khiếm khuyết. Mọi tính toán dùng
Fraction; đây không phải mô hình gốc của tác giả.
"""
from fractions import Fraction
from math import ceil


def units_and_links(word_len, grain):
    """Từ dài word_len, grain cỡ grain: số đơn vị và số link nối chúng."""
    units = ceil(word_len / grain)
    return units, units - 1


def cost(uncertainty, stored_units, links, storage_price, link_price):
    """Chi phí 3 thành phần: bất định + lưu trữ + link."""
    return (Fraction(uncertainty)
            + Fraction(storage_price) * stored_units
            + Fraction(link_price) * links)


def best_grains(grains, storage_price, link_price):
    """grains: list (tên, uncertainty, stored_units, links). Trả tên grain rẻ nhất."""
    scored = [(cost(u, s, l, storage_price, link_price), name)
              for name, u, s, l in grains]
    low = min(c for c, _ in scored)
    return [name for c, name in scored if c == low]


def fails(grains, storage_price, link_price, threshold):
    """Đọc thất bại nếu mọi grain đều đắt hơn ngưỡng."""
    return all(cost(u, s, l, storage_price, link_price) > Fraction(threshold)
               for _, u, s, l in grains)


def severity_ceiling(uncertainty, stored_units, links, storage_price, threshold):
    """Giá link tối đa còn đọc được bằng grain này; None nếu links=0
    (chi phí không phụ thuộc mức độ khiếm khuyết)."""
    if links == 0:
        return None
    return (Fraction(threshold) - Fraction(uncertainty)
            - Fraction(storage_price) * stored_units) / links


def dominated_by_average(point, others):
    """True nếu point bị một trung bình có trọng số của others trội hơn
    hoặc bằng ở mọi thành phần (kiểm tra lưới trọng số hữu tỉ mịn cho
    trường hợp 2 grain còn lại)."""
    a, b = others
    for k in range(101):
        w = Fraction(k, 100)
        avg = tuple(w * Fraction(x) + (1 - w) * Fraction(y)
                    for x, y in zip(a, b))
        if all(avg[i] <= Fraction(point[i]) for i in range(3)):
            return True, w
    return False, None
