import logging

logging.basicConfig(
    filename="data.log",
    filemode="a", # có nghĩa là ghi đè dữ liệu
    level= logging.DEBUG,
    format = "%(asctime)s - %(levelname)s - %(message)s"
)

def payment(number_bank : str,money : int):
    if money <= 0 :
        print("So tien khong duoc phep am")
        logging.warning(f"Tai khoan {number_bank} thanh toan so tien am")
        return
    try:
        raise ConnectionError("Mat ket noi...")
        print(f"Tài khoản {number_bank} đã thanh toán thành công {money}")
    except Exception as e :
        print(f"Loi he thong {e}")
        return
    else:
        print("Đã thanh toán thành công")
    finally:
        print("Giao dịch hoàn tất")
payment("199199",100000)
# def bangcuuchuong():
#     for i in range(2, 10):
#         print(f"=== BANG CUU CHUONG {i} === ")
#         for j in range(1, 11):
#             result = i*j
#             print(f"{i} x {j} = {result}")
#             raise ValueError("Mat ket noi...")
        
# def main():
#     bangcuuchuong()

# main()