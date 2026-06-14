import logging
import sys
import unittest

# CẤU HÌNH HỆ THỐNG GHI LOG
logging.basicConfig(
    filename="roster_app.log",
    level=logging.INFO,
    format="[%(asctime)s] - [%(levelname)s] - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    encoding="utf-8"
)

# DỮ LIỆU ĐỘI HÌNH KHỞI TẠO BAN ĐẦU
roster = [
    {
        "player_id": "P01",
        "name": "Faker",
        "role": "Mid Lane",
        "salary": 5000.0,
        "status": "Active"
    },
    {
        "player_id": "P02",
        "name": "Oner",
        "role": "Jungle",
        "salary": 3500.0,
        "status": "Active"
    },
    {
        "player_id": "P03",
        "name": "Ruler",
        "role": "ADC",
        "salary": 6000.0,
        "status": "Benched"
    }
]

# HÀM PHỤ TRỢ (HELPER FUNCTIONS)

def calculate_actual_pay(player_dict):
    """
    Tính toán số lương thực nhận dựa trên trạng thái thi đấu của tuyển thủ.

    Active nhận 100% lương gốc, Benched nhận 50% lương gốc.

    Args:
        player_dict (dict): Dictionary chứa hồ sơ thông tin tuyển thủ.

    Returns:
        float: Số tiền lương thực tế tuyển thủ nhận được.
    """
    salary = float(player_dict["salary"])
    status = player_dict.get("status", "Unknown")
    
    if status == "Active":
        return salary
    elif status == "Benched":
        return salary * 0.5
    else:
        return 0.0


def get_valid_salary_input(prompt_message):
    """
    Yêu cầu người dùng nhập giá trị lương là một số dương hợp lệ.

    Args:
        prompt_message (str): Câu lệnh hướng dẫn hiển thị trên terminal.

    Returns:
        float: Giá trị tiền lương hợp lệ sau khi bẫy lỗi.
    """
    while True:
        try:
            user_input = input(prompt_message).strip()
            salary_value = float(user_input)
            if salary_value <= 0:
                print("Lương phải là số dương. Vui lòng nhập lại.")
                continue
            return salary_value
        except ValueError:
            print("Lương phải là số. Vui lòng nhập lại.")
            logging.warning("Failed to sign/update player - Invalid salary input")


# CÁC HÀM NGHIỆP VỤ CHÍNH (BUSINESS LOGIC)

def display_roster(roster_list):
    """Hiển thị bảng danh sách toàn bộ tuyển thủ trong đội hình hiện tại."""
    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    if not roster_list:
        print("Đội hình hiện đang trống.")
        logging.info("Coach viewed the team roster (Empty).")
        return

    print(f"{'ID':<8} | {'Tên tuyển thủ':<22} | {'Vị trí':<15} | {'Lương':<12} | Trạng thái")
    print("-" * 80)
    
    for player in roster_list:
        # Bẫy lỗi Edge Case khuyết thiếu key ẩn bằng phương thức .get() phòng vệ
        player_id = player.get("player_id", "Unknown")
        name = player.get("name", "Unknown")
        role = player.get("role", "Unknown")
        salary = player.get("salary", 0.0)
        status = player.get("status", "Unknown")
        
        display_name = f"{name} [DỰ BỊ]" if status == "Benched" else name
        print(f"{player_id:<8} | {display_name:<22} | {role:<15} | {salary:,.1f}        | {status}")
        
    logging.info("Coach viewed the team roster.")


def sign_player(roster_list):
    """Chiêu mộ thêm một tuyển thủ mới vào danh sách đội hình quản lý."""
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    player_id = input("Nhập mã tuyển thủ: ").strip().upper()
    
    if not player_id:
        print("Mã tuyển thủ không được để trống.")
        return

    for player in roster_list:
        if player.get("player_id", "").upper() == player_id:
            print(f"Lỗi: Mã tuyển thủ {player_id} đã tồn tại.")
            logging.warning(f"Failed to sign player - Duplicate player ID {player_id}")
            return

    name = input("Nhập tên tuyển thủ: ").strip().title()
    role = input("Nhập vị trí thi đấu: ").strip().title()
    salary = get_valid_salary_input("Nhập mức lương hàng tháng: ")

    new_player = {
        "player_id": player_id,
        "name": name,
        "role": role,
        "salary": salary,
        "status": "Active"
    }
    roster_list.append(new_player)
    print(f"\nThành công: Đã chiêu mộ tuyển thủ {name}.")
    logging.info(f"Signed new player {name} with salary {salary}")


def update_player_status(roster_list):
    """Cập nhật chi tiết mức lương hoặc trạng thái thi đấu của một tuyển thủ."""
    print("\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---")
    player_id = input("Nhập mã tuyển thủ cần cập nhật: ").strip().upper()
    
    target_player = None
    for player in roster_list:
        if player.get("player_id", "").upper() == player_id:
            target_player = player
            break

    if not target_player:
        print(f"Không tìm thấy tuyển thủ mang mã {player_id}.")
        logging.warning(f"Failed to update player - Player ID {player_id} not found")
        return

    print(f"\nTuyển thủ: {target_player.get('name')}")
    print(f"Vị trí: {target_player.get('role')}")
    print(f"Lương hiện tại: {target_player.get('salary'):,}")
    print(f"Trạng thái hiện tại: {target_player.get('status')}")
    
    print("\nBạn muốn cập nhật:\n1. Cập nhật lương\n2. Cập nhật trạng thái thi đấu")
    choice = input("Chọn chức năng cập nhật (1-2): ").strip()
    
    if choice == "1":
        old_salary = target_player["salary"]
        new_salary = get_valid_salary_input("Nhập mức lương mới: ")
        target_player["salary"] = new_salary
        print(f"\nThành công: Đã cập nhật lương cho tuyển thủ {player_id}.")
        logging.info(f"Updated player {player_id} salary from {old_salary} to {new_salary}")
        
    elif choice == "2":
        print("\nChọn trạng thái mới:\n1. Active\n2. Benched")
        status_choice = input("Nhập lựa chọn trạng thái (1-2): ").strip()
        if status_choice == "1":
            target_player["status"] = "Active"
        elif status_choice == "2":
            target_player["status"] = "Benched"
        else:
            print("Lựa chọn trạng thái không hợp lệ.")
            return
        print(f"\nThành công: Đã cập nhật trạng thái cho tuyển thủ {player_id}.")
        logging.info(f"Updated player {player_id} status to {target_player['status']}")
    else:
        print("Lựa chọn không hợp lệ.")


def generate_payroll_report(roster_list):
    """Tính toán và xuất bảng báo cáo chi tiết tổng quỹ lương hàng tháng."""
    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")
    if not roster_list:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        logging.info("Generated monthly payroll report. Total: 0.0")
        return

    print(f"{'ID':<8} | {'Tên tuyển thủ':<15} | {'Trạng thái':<10} | {'Lương gốc':<12} | Lương thực nhận")
    print("-" * 80)
    
    total_payroll = 0.0
    try:
        for player in roster_list:
            # Gây lỗi nhân tạo hoặc kiểm tra xem dữ liệu có thiếu key không
            salary_raw = player["salary"] 
            actual_pay = calculate_actual_pay(player)
            total_payroll += actual_pay
            
            print(f"{player['player_id']:<8} | {player['name']:<15} | {player['status']:<10} | {salary_raw:,.1f}      | {actual_pay:,.1f}")
            
        print("-" * 80)
        print(f"Tổng quỹ lương hàng tháng: {total_payroll:,.1f}")
        logging.info(f"Generated monthly payroll report. Total: {total_payroll}")
        
    except KeyError as e:
        print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
        print("-" * 80)
        print("Tổng quỹ lương hàng tháng: 0.0")
        logging.error(f"Missing key while generating payroll report: {str(e)}")


# ĐIỀU HƯỚNG MENU HỆ THỐNG KHỞI CHẠY

def main_menu():
    """Vòng lặp tương tác chính của ứng dụng quản lý."""
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====")
        print("1. Xem đội hình thi đấu hiện tại")
        print("2. Chiêu mộ tuyển thủ mới")
        print("3. Cập nhật lương & Trạng thái thi đấu")
        print("4. Báo cáo quỹ lương hàng tháng")
        print("5. Chạy các kịch bản kiểm thử (Unit Test)")
        print("6. Thoát hệ thống")
        print("==================================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()
        
        if choice == "1":
            display_roster(roster)
        elif choice == "2":
            sign_player(roster)
        elif choice == "3":
            update_player_status(roster)
        elif choice == "4":
            generate_payroll_report(roster)
        elif choice == "5":
            print("\n--- BẮT ĐẦU CHẠY KIỂM THỬ ĐƠN VỊ TỰ ĐỘNG ---")
            suite = unittest.TestLoader().loadTestsFromTestCase(TestPayrollLogic)
            unittest.TextTestRunner(verbosity=2).run(suite)
        elif choice == "6":
            print("Đang đóng hệ thống quản lý. Hẹn gặp lại!")
            logging.info("System closed and exited by user.")
            sys.exit()
        else:
            print("Lựa chọn không đúng phạm vi! Vui lòng chọn lại từ 1 đến 6.")
            logging.warning("Invalid menu choice selected")


# LỚP KIỂM THỬ TỰ ĐỘNG (UNIT TEST)

class TestPayrollLogic(unittest.TestCase):
    """Bộ kiểm thử đơn vị chuyên kiểm tra tính chính xác của thuật toán tiền lương."""

    def test_active_player_full_salary(self):
        """Kiểm thử tuyển thủ Active: Trả về chính xác 100% lương gốc."""
        active_player = {
            "player_id": "P01",
            "name": "Faker",
            "salary": 5000.0,
            "status": "Active"
        }
        actual_pay = calculate_actual_pay(active_player)
        self.assertEqual(actual_pay, 5000.0, "Sai sót: Tuyển thủ đang hoạt động phải nhận 100% lương.")

    def test_benched_player_half_salary(self):
        """Kiểm thử tuyển thủ Benched: Trả về chính xác 50% mức lương gốc."""
        benched_player = {
            "player_id": "P03",
            "name": "Ruler",
            "salary": 6000.0,
            "status": "Benched"
        }
        actual_pay = calculate_actual_pay(benched_player)
        self.assertEqual(actual_pay, 3000.0, "Sai sót: Tuyển thủ dự bị chỉ được nhận 50% lương.")


if __name__ == "__main__":
    main_menu()