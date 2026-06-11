def validate_input(prompt : str, input_type : str = "str"):
    while True:
        user_input = input(prompt).strip()
        if not user_input:
            print("không được để rỗng nhập lại")
            continue
        if input_type == "int":
            try:
                value = int(user_input)
                if value < 0:
                    print("Không được nhỏ hơn 0 không nhập lại")
                    continue
                return value
            except ValueError:
                print("Nhập sai dữ liệu")
        return user_input
def progress_status(difference):
    if difference >= 1 and difference <= 3:
        return "Cần tăng tốc"
    elif difference > 3:
        return "Quá hạn"
    elif difference == 0:
        return "Bình thường"
    else:
        return "Hoàn thành sớm"

def display_work(works):
    if not works:
        print("Danh sách đang trống")
        return
    print(f"{'Mã Định danh':>10} | {'Tên công việc':>10} | {'Tên nhân viên':>10} | {'Số ngày dự kiến hoàn thành':>10} | {'Số ngày thực tế':>10} | {'Mã phòng':>10} | {'Chỉ số trên lệch':>10} | {'Trạng thái tiến độ':>10} | ")
    for work in works:
        print(f"{work.get("id"):>10} | {work.get("name_work"):>10} | {work.get("name"):>10} | {work.get("expected_day"):>10} | {work.get("actual_day"):>10} | {work.get("difference"):>10} | {work.get("status"):>10}")
def add_work(works):

    while True:
        id_input = validate_input("Nhập id mới muốn thêm: ")
        for work in works:
            if id_input.lower() == work.get("id").lower():
                print("id bị trùng")
                break
        else:
            break
    na_wk = validate_input("Nhập tên công việc: ")
    name = validate_input("Nhập tên người thực hiện: ")
    ex_day = validate_input("Nhập số ngày dự kiến hoàn thành: ","int")
    ac_day = validate_input("Số ngày thực hiện: ", "int")
    dif = ex_day - ac_day
    sta = progress_status(dif)
    new_work = {
        "id": id_input,
        "name_work" : na_wk,
        "name" : name,
        "expected_day" : ex_day,
        "actual_day" : ac_day,
        "difference" : dif,
        "status" : sta
    }
    works.append(new_work)
    print("Thêm mới công việc thành công")
def ud_work(works):
    if not works:
        print("Danh sách đang trống")
        return
    id_input = validate_input("Nhập id muốn cập nhật: ")
    for work in works:
        if id_input.lower() == work.get("id").lower():
            name = validate_input("Nhập tên người thực hiện: ")
            ex_day = validate_input("Nhập số ngày dự kiến hoàn thành: ","int")
            ac_day = validate_input("Số ngày thực hiện: ", "int")
            dif = ex_day - ac_day
            sta = progress_status(dif)
            work['name'] = name
            work['expected_day'] = ex_day
            work['actual_day'] = ac_day
            work['difference'] = dif
            work['status'] = sta
    print("Cập nhật thành công")
def delete_work(works):
    if not works:
        print("Danh sách đang trống")
        return
    id_input = validate_input("Nhập id muốn xóa: ")
    for work in works:
        if id_input.lower() == work.get("id").lower():
            comfirm = input("Nhập Y/N: ").upper()
            if comfirm == "Y":
                works.remove(work)
                print("Xóa Thành công")
                break
            else:
                print("Xóa thất bại")
def find_work(works):
    if not works:
        print("Danh sách đang trống")
        return
    id_input = validate_input("Nhập id muốn tìm: ")
    for work in works:
        if id_input.lower() in work.get("id").lower():
            display_work(works)
            break
        else:
            print("không tìm thấy")
def statistical(works):
    if not works:
        print("Danh sách đang trống")
        return
    completed = 0
    Normal = 0
    speed = 0
    overdue = 0
    for work in works:
        if work.get("difference") == "Hoàn thành sớm":
            completed += 1
        elif work.get("difference") == "Bình thường":
            Normal += 1
        elif work.get("difference") == "Cần tăng tốc":
            speed += 1
        else:
            overdue += 1
    print(f"Thống kê: Hoàn thành sớm{completed} ,Bình thường {Normal} , Cần tăng tốc {speed} ,Chậm tiến độ {overdue}")
    
def menu():
    print("-----------------------------------")
    print("---------- menu ---------")
    print("1. Hiện thị danh sách công việc")
    print("2. Thêm mới công việc")
    print("3. Cập nhật tiến độ thực tế")
    print("4. Xóa công việc khỏi dự án")
    print("5. Tìm kiếm công việc")
    print("6. Thống kê trạng thái tiến độ")
    print("-----------------------------------")
def main():
    works = [
        {
        "id": "TS001",
        "name_work" : "Thiet ke giao dien app",
        "name" : "Nguyen Van A",
        "expected_day" : 10,
        "actual_day" : 14,
        "difference" : 4,
        "status" : "Quá hạn"
        }
    ]
    while True:
        menu()
        choice = input("Nhập lựa chọn của bạn: ")
        match choice:
            case "1":
                display_work(works)
            case "2":
                add_work(works)
            case "3":
                ud_work(works)
            case "4":
                delete_work(works)
            case "5":
                find_work(works)
            case "6":
                statistical(works)
            case "7":
                print("Thoát chương trình")
                break
            case _:
                print("Lỗi nhập dữ liệu")
main()