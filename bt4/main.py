"""
main.py
Ứng dụng CLI quản lý đội hình Rikkei Esports.
"""

import logging
import os
import traceback
from typing import Dict, List

# Giả định các hàm này nằm trong utils/helpers.py như yêu cầu ban đầu
from utils.helpers import calculate_actual_pay, determine_status_display

LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "roster_app.log")

def setup_logging() -> None:
    os.makedirs(LOG_DIR, exist_ok=True)
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)
    if logger.handlers:
        return
    formatter = logging.Formatter("%(asctime)s - [%(levelname)s] - %(message)s")
    file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

# Dữ liệu mẫu
roster: List[Dict] = [
    {"player_id": "P01", "name": "Faker", "role": "Mid Lane", "salary": 5000.0, "status": "Active"},
    {"player_id": "P02", "name": "Oner", "role": "Jungle", "salary": 3500.0, "status": "Active"},
    {"player_id": "P03", "name": "Ruler", "role": "ADC", "salary": 6000.0, "status": "Benched"},
]

def _normalize_id(raw_id: str) -> str:
    return raw_id.strip().upper() if raw_id else ""

def display_roster(roster_list: List[Dict]) -> None:
    if not roster_list:
        print("Đội hình hiện đang trống.")
        return

    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print(f"{'ID':<9}| {'Tên tuyển thủ':<20}| {'Vị trí':<15}| {'Lương':>12} | {'Trạng thái'}")
    print("-" * 80)
    for player in roster_list:
        try:
            pid = player["player_id"]
            name = player["name"]
            role = player["role"]
            salary = float(player["salary"])
            status = player["status"]
            display_name = determine_status_display(name, status)
            print(f"{pid:<9}| {display_name:<20}| {role:<15}| {salary:>12,.1f} | {status}")
        except KeyError as e:
            logging.error("Missing key in player data: %s", e)
            print(f"Lỗi: Tuyển thủ thiếu dữ liệu {e}.")
        except ValueError:
            logging.error("Invalid data format for player: %s", player.get("name"))
            print("Lỗi: Dữ liệu lương không hợp lệ.")
    logging.info("Coach viewed the team roster.")

def _read_positive_float(prompt: str) -> float:
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Lương phải là số dương.")
                continue
            return value
        except ValueError:
            print("Vui lòng nhập một số hợp lệ.")

def sign_player(roster_list: List[Dict]) -> None:
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    raw_id = input("Nhập mã tuyển thủ: ")
    player_id = _normalize_id(raw_id)
    if not player_id or any(p.get("player_id") == player_id for p in roster_list):
        print("Mã không hợp lệ hoặc đã tồn tại.")
        return
    name = input("Nhập tên: ").strip()
    role = input("Nhập vị trí: ").strip()
    salary = _read_positive_float("Nhập lương: ")
    roster_list.append({"player_id": player_id, "name": name.title(), "role": role.title(), "salary": salary, "status": "Active"})
    print(f"Đã chiêu mộ {name}.")
    logging.info("Signed player %s", player_id)

def update_player_status(roster_list: List[Dict]) -> None:
    pid = _normalize_id(input("Nhập mã cần cập nhật: "))
    player = next((p for p in roster_list if p.get("player_id") == pid), None)
    if not player:
        print("Không tìm thấy.")
        return
    # Logic cập nhật lương/trạng thái (giữ nguyên logic gốc của bạn)
    choice = input("1. Lương, 2. Trạng thái: ")
    if choice == "1":
        player["salary"] = _read_positive_float("Lương mới: ")
    elif choice == "2":
        player["status"] = "Benched" if player["status"] == "Active" else "Active"
    logging.info("Updated player %s", pid)

def generate_payroll_report(roster_list: List[Dict]) -> None:
    print("\n--- BÁO CÁO QUỸ LƯƠNG ---")
    total = 0.0
    try:
        print(f"{'ID':<9}| {'Tên':<15}| {'Trạng thái':<10}| {'Lương gốc':>12} | {'Thực nhận':>15}")
        print("-" * 80)
        for player in roster_list:
            pid = player["player_id"]
            name = player["name"]
            status = player["status"]
            salary = float(player["salary"])
            actual = calculate_actual_pay(player)
            total += actual
            print(f"{pid:<9}| {name:<15}| {status:<10}| {salary:>12,.1f} | {actual:>12,.1f}")
        print("-" * 80)
        print(f"Tổng quỹ lương: {total:,.1f}")
    except KeyError as e:
        logging.error("Payroll report failed: Missing %s", e)
        print(f"Lỗi báo cáo: Thiếu dữ liệu {e}.")
    except Exception:
        logging.error("Report error: %s", traceback.format_exc())

def main() -> None:
    setup_logging()
    while True:
        print("\n1. Xem đội hình | 2. Chiêu mộ | 3. Cập nhật | 4. Báo cáo | 5. Thoát")
        choice = input("Chọn: ")
        if choice == "1": display_roster(roster)
        elif choice == "2": sign_player(roster)
        elif choice == "3": update_player_status(roster)
        elif choice == "4": generate_payroll_report(roster)
        elif choice == "5": break

if __name__ == "__main__":
    main()
