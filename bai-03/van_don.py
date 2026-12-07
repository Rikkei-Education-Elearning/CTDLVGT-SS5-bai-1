"""Nghiệp vụ kiểm tra mã vận đơn J&T Express bằng đệ quy."""

SAMPLE_PARCELS = [["JT8402193752", "Nguyễn Hoài An"], ["JT5120064380", "Trần Bảo Ngọc"], ["JT7301182643", "Lê Quốc Huy"]]


def make_parcels():
    """Trả về bản sao danh sách đơn đã nhận."""
    return [parcel[:] for parcel in SAMPLE_PARCELS]


def clean(text):
    """Bỏ dấu cách và gạch ngang, đổi chữ thường thành chữ hoa, bằng đệ quy."""
    if text == "":
        return ""
    first = text[0]
    if first == " " or first == "-":
        return clean(text[1:])
    return first.upper() + clean(text[1:])


def luhn_sum(digits, double):
    """Tính tổng Luhn từ phải sang trái bằng đệ quy."""
    if digits == "":
        return 0
    digit = int(digits[-1])
    if double:
        digit *= 2
        if digit > 9:
            digit -= 9
    return digit + luhn_sum(digits[:-1], not double)


def check_digit(body):
    """Tính chữ số kiểm tra cho phần thân gồm 9 chữ số."""
    return str((-luhn_sum(body, True)) % 10)


def normalize(text):
    """Làm sạch và kiểm tra cấu trúc mã vận đơn."""
    code = clean(text)
    if len(code) != 12 or code[:2] != "JT" or not code[2:].isdigit():
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")
    return code


def is_valid(code):
    """Kiểm tra chữ số cuối theo Luhn trên mã đã chuẩn hóa."""
    return luhn_sum(code[2:], False) % 10 == 0


def invalid_codes(codes):
    """Trả về các mã sai theo thứ tự ban đầu, giữ cách người dùng đã gõ."""
    if not codes:
        return []
    original = codes[0].strip()
    try:
        valid = is_valid(normalize(original))
    except ValueError:
        valid = False
    rest = invalid_codes(codes[1:])
    return rest if valid else [original] + rest


def receive(parcels, code_text, name):
    """Nhận đơn mới; báo lỗi bằng ValueError nếu dữ liệu không hợp lệ."""
    code = normalize(code_text)
    if not is_valid(code):
        raise ValueError("Mã vận đơn sai chữ số kiểm tra")
    if any(parcel[0] == code for parcel in parcels):
        raise ValueError(f"Mã {code} đã được nhận")
    recipient = name.strip()
    if not recipient:
        raise ValueError("Người nhận không được để trống")
    parcel = [code, recipient]
    parcels.append(parcel)
    return parcel
