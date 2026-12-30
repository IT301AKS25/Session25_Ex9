
"""Bảng test cho hàm lọc hàng sắp hết trên KiotViet, và công cụ đánh giá một bảng test."""

GROUPS = ["rỗng", "một phần tử", "có trùng", "đã xếp hoặc đảo ngược", "không tồn tại"]


def low_stock(stock, threshold):
    """Có sẵn. Bản đúng: list mã hàng có tồn nhỏ hơn threshold, theo mã tăng dần; stock là list (mã, tồn)."""
    return sorted(code for code, quantity in stock if quantity < threshold)


def low_stock_v1(stock, threshold):
    """Có sẵn. Bản lỗi 1."""
    return sorted(code for code, quantity in stock if quantity <= threshold)


def low_stock_v2(stock, threshold):
    """Có sẵn. Bản lỗi 2."""
    return [code for code, quantity in stock if quantity < threshold]


def low_stock_v3(stock, threshold):
    """Có sẵn. Bản lỗi 3."""
    if min(quantity for code, quantity in stock) >= threshold:
        return []
    return sorted(code for code, quantity in stock if quantity < threshold)


def low_stock_v4(stock, threshold):
    """Có sẵn. Bản lỗi 4."""
    return sorted(code for code, quantity in stock if 0 < quantity < threshold)


BUGGY = [low_stock_v1, low_stock_v2, low_stock_v3, low_stock_v4]
WEAK = [(([("SP01", 2), ("SP02", 9)], 5), ["SP01"]), (([("SP01", 1), ("SP02", 3), ("SP03", 8)], 4), ["SP01", "SP02"])]

# Mỗi dòng ghi chú nhóm biên và bản lỗi bị bắt.
CASES = [
    (([], 5), []),  
    # Nhóm: rỗng. Bắt bản lỗi 3 vì min() trên list rỗng gây ValueError.

    (([("A", 9)], 5), []),
    # Nhóm: một phần tử, không tồn tại. Kiểm tra không có hàng dưới ngưỡng.

    (([("A", 5)], 5), []),
    # Nhóm: một phần tử. Bắt bản lỗi 1 vì dùng <= thay cho <.

    (([("B", 0), ("A", 1)], 5), ["A", "B"]),
    # Nhóm: đã xếp hoặc đảo ngược. Bắt bản lỗi 2 vì không sắp xếp kết quả.
    # Đồng thời bắt bản lỗi 4 vì bỏ qua hàng có tồn bằng 0.

    (([("C", 6), ("B", 6), ("A", 6)], 5), []),
    # Nhóm: có trùng, đã xếp hoặc đảo ngược, không tồn tại.
]


def groups_of(case):
    """Các nhóm biên mà một dòng ((stock, threshold), expected) thuộc về."""
    (stock, threshold), expected = case
    groups = []

    codes = [code for code, quantity in stock]
    quantities = [quantity for code, quantity in stock]

    if not stock:
        groups.append("rỗng")

    if len(stock) == 1:
        groups.append("một phần tử")

    if len(set(quantities)) < len(quantities):
        groups.append("có trùng")

    if len(stock) >= 2:
        if codes == sorted(codes) or codes == sorted(codes, reverse=True):
            groups.append("đã xếp hoặc đảo ngược")

    if stock and not expected:
        groups.append("không tồn tại")

    return [group for group in GROUPS if group in groups]


def missing_groups(cases):
    """Các nhóm biên chưa có dòng nào trong bảng."""
    covered = set()

    for case in cases:
        covered.update(groups_of(case))

    return [group for group in GROUPS if group not in covered]


def first_kill(cases, func):
    """Số thứ tự dòng đầu tiên làm func trả khác kết quả mong đợi hoặc báo lỗi."""
    for index, ((stock, threshold), expected) in enumerate(cases, 1):
        try:
            result = func(stock.copy(), threshold)
            if result != expected:
                return index
        except Exception:
            return index

    return None


def table_report(cases, reference, buggy):
    """Các dòng đánh giá bảng test."""
    total = len(cases)
    reference_kill = first_kill(cases, reference)

    if reference_kill is None:
        reference_result = "đạt cả"
    else:
        reference_result = f"sai ở dòng {reference_kill}"

    report = [
        f"{total} dòng, bản đúng: {reference_result}"
    ]

    missing = missing_groups(cases)

    if missing:
        report.append("nhóm còn thiếu: " + ", ".join(missing))
    else:
        report.append("nhóm còn thiếu: không")

    for number, func in enumerate(buggy, 1):
        killed = first_kill(cases, func)

        if killed is None:
            report.append(f"bản lỗi {number}: LỌT")
        else:
            report.append(f"bản lỗi {number}: bị bắt ở dòng {killed}")

    return report


if __name__ == "__main__":
    print("Bảng của đồng nghiệp:")
    for line in table_report(WEAK, low_stock, BUGGY):
        print(" ", line)

    print("Bảng của bạn:")
    for line in table_report(CASES, low_stock, BUGGY):
        print(" ", line)
