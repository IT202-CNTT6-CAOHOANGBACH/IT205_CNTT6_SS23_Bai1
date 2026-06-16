""" 
Phần 1:
    1. from math import * được coi là một "Anti-pattern" vì phải duyệt hết tất cả các hàm trong math 
    -> Tốn tài nguyên, dễ gây xung đột -> Đề xuất: import math
    2. Để biến 1 thư mục thành package cần tệp __init__.py. Vai trò của tệp:
    Đóng vai trò là thẻ định danh hệ thống (Marker), báo hiệu cho trình thông dịch Python nạp thư mục dưới định dạng một đối tượng Package.
    3.
    rikkei_logistics/
│
├── main.py
│
├── core/
│   ├── __init__.py
│   ├── geo_calculator.py
│   └── time_estimator.py
│
└── utils/
    ├── __init__.py
    └── file_helper.py
"""

from datetime import datetime

from Session23.IT205_CNTT6_SS23_Bai1.utils.file_helper import create_log_dir
from Session23.IT205_CNTT6_SS23_Bai1.core.geo_calculator import calculate_distance
from Session23.IT205_CNTT6_SS23_Bai1.core.time_estimator import predict_eta


shipments = [
    {"id": "TRK-001", "from_lat": 21.0285, "from_lon": 105.8542, "to_lat": 10.8231, "to_lon": 106.6297, "depart": "2026-06-10 08:00:00", "deadline": "2026-06-11 12:00:00"}, # Đúng chuẩn
    {"id": "TRK-002", "from_lat": 21.0285, "from_lon": 105.8542, "to_lat": 16.0544, "to_lon": 108.2022, "depart": "2026-06-10 09:30:00", "deadline": "2026-06-10 15:00:00"}, # Quá hạn ETA
]


def main():

    print("====== HỆ THỐNG ĐIỀU PHỐI RIKKEI LOGISTICS =======")

    create_log_dir("logs")

    print(
        "[INFO] Khởi tạo hệ thống lưu trữ log hành trình... Thành công."
    )

    print("-" * 75)

    for shipment in shipments:

        distance = calculate_distance(
            shipment["from_lat"],
            shipment["from_lon"],
            shipment["to_lat"],
            shipment["to_lon"]
        )

        eta = predict_eta(
            shipment["depart"],
            distance
        )

        deadline = datetime.strptime(
            shipment["deadline"],
            "%Y-%m-%d %H:%M:%S"
        )

        print(f"[CHUYẾN XE {shipment['id']}]")
        print(f" + Khoảng cách vận chuyển: {distance:.2f} km")
        print(f" + Thời gian khởi hành: {shipment['depart']}")
        print(f" + Dự kiến cập bến (ETA): {eta}")

        if eta <= deadline:
            print(
                " + Trạng thái: 🟢 AN TOÀN "
                "(Kịp tiến độ trước deadline)"
            )
        else:
            print(
                f" + Trạng thái: 🔴 CẢNH BÁO "
                f"(Trễ hạn! Deadline yêu cầu lúc "
                f"{deadline.strftime('%H:%M:%S')})"
            )

        print()

    print("=" * 56)


if __name__ == "__main__":
    main()