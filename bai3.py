class MemberCard:
    point_value_vnd = 1000

    def __init__(self, card_id, name):
        self.card_id = card_id
        self.name = name
        self.__points = 0
        self.__tier = "Standard"

    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier

    @staticmethod
    def is_valid_card_id(card_id):
        if len(card_id) == 4 and card_id.startswith("RC") and card_id[2:].isdigit():
            return True
        return False

    @classmethod
    def update_point_value(cls, new_value):
        if new_value > 0:
            cls.point_value_vnd = new_value
            print("\nCập nhật tỷ giá thành công!")
            print(f"Tỷ giá mới: 1 điểm = {cls.point_value_vnd:,} VNĐ")
        else:
            print("Tỷ giá không hợp lệ!")

    def earn_points(self, bill_amount):
        if bill_amount > 0:
            points_earned = bill_amount // 10000
            self.__points += points_earned
            
            print(f"\nKhách hàng: {self.name}")
            print(f"Hóa đơn: {bill_amount:,} VNĐ")
            print(f"Số điểm được tích: {points_earned}")
            print(f"Tổng điểm hiện tại: {self.__points}")
            
            if self.__points >= 100 and self.__tier == "Standard":
                self.__tier = "VIP"
                print("\nChúc mừng! Khách hàng đã được nâng hạng lên VIP.")
            else:
                print(f"Hạng thẻ hiện tại: {self.__tier}")

    def redeem_points(self, points_to_use):
        if 0 < points_to_use <= self.__points:
            self.__points -= points_to_use
            discount = points_to_use * MemberCard.point_value_vnd
            print(f"\nĐã trừ {points_to_use} điểm.")
            print(f"Khách hàng được giảm giá {discount:,} VNĐ vào hóa đơn!")
            print(f"Số điểm còn lại: {self.__points}")
            print(f"Hạng thẻ hiện tại: {self.__tier}")
        else:
            print("\nKhông thể đổi điểm!")
            print("Số điểm muốn sử dụng vượt quá số điểm hiện có hoặc không hợp lệ.")
            print(f"Điểm hiện tại của khách: {self.__points}")
            print(f"Số điểm sau giao dịch: {self.__points}")

cards_database = []

cards_database.append(MemberCard("RC01", "Nguyen Van A"))
cards_database[0]._MemberCard__points = 150 
cards_database[0]._MemberCard__tier = "VIP"

cards_database.append(MemberCard("RC02", "Tran Thi B"))
cards_database[1]._MemberCard__points = 20

def find_card(card_id):
    for card in cards_database:
        if card.card_id == card_id:
            return card
    return None

while True:
    print("\n" + "="*5 + " HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE " + "="*5)
    print("1. Xem danh sách thẻ thành viên")
    print("2. Đăng ký thẻ mới")
    print("3. Khách mua hàng (Tích điểm)")
    print("4. Khách dùng điểm (Đổi ưu đãi)")
    print("5. Cập nhật tỷ giá quy đổi điểm (Hệ thống)")
    print("6. Thoát chương trình")
    print("======================================================")
    
    choice = input("Chọn chức năng (1-6): ").strip()

    match choice:
        case '1':
            print("\n--- DANH SÁCH THẺ THÀNH VIÊN ---")
            if not cards_database:
                print("Chưa có dữ liệu thành viên.")
            else:
                for card in cards_database:
                    print(f"Mã: {card.card_id} | Tên: {card.name:<15} | Điểm: {card.points:<3} | Hạng: {card.tier}")

        case '2':
            print("\n--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")
            card_id = input("Nhập mã thẻ: ").strip()
            
            if find_card(card_id):
                print("\nMã thẻ đã tồn tại trong hệ thống!\nVui lòng kiểm tra lại.")
            elif not MemberCard.is_valid_card_id(card_id):
                print("\nMã thẻ không hợp lệ! Vui lòng nhập định dạng RC + 2 chữ số (VD: RC03, RC99).")
            else:
                name = input("Nhập tên khách hàng: ").strip().title()
                new_card = MemberCard(card_id, name)
                cards_database.append(new_card)
                print("\nĐăng ký thẻ thành viên thành công!")
                print(f"Mã thẻ: {new_card.card_id}")
                print(f"Tên khách hàng: {new_card.name}")
                print(f"Điểm ban đầu: {new_card.points}")
                print(f"Hạng thẻ: {new_card.tier}")

        case '3':
            print("\n--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")
            card_id = input("Nhập mã thẻ: ").strip()
            card = find_card(card_id)
            
            if card:
                try:
                    bill_amount = int(input("Nhập tổng tiền hóa đơn: "))
                    card.earn_points(bill_amount)
                except ValueError:
                    print("Lỗi: Tổng tiền hóa đơn phải là số nguyên!")
            else:
                print("Không tìm thấy mã thẻ trong hệ thống.")

        case '4':
            print("\n--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")
            print(f"Tỷ giá hiện tại là: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
            card_id = input("Nhập mã thẻ: ").strip()
            card = find_card(card_id)
            
            if card:
                try:
                    points_to_use = int(input("Nhập số điểm muốn sử dụng: "))
                    card.redeem_points(points_to_use)
                except ValueError:
                    print("Lỗi: Số điểm phải là số nguyên!")
            else:
                print("Không tìm thấy mã thẻ trong hệ thống.")

        case '5':
            print("\n--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")
            print(f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
            try:
                new_rate = int(input("Nhập tỷ giá mới cho 1 điểm: "))
                MemberCard.update_point_value(new_rate)
            except ValueError:
                print("Lỗi: Tỷ giá phải là số nguyên!")

        case '6':
            print("\nCảm ơn bạn đã sử dụng hệ thống thẻ thành viên Rikkei Coffee!")
            break

        case _:
            print("\nLựa chọn không hợp lệ, vui lòng chọn từ 1-6.")