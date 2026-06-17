from datetime import datetime

def parse_and_inspect_date(date_str):
    try:
        upload_date = datetime.strptime(date_str, "%Y-%m-%d")
        return True, upload_date
    except ValueError:
        return False, f"Định dạng ngày upload '{date_str}' không tồn tại"