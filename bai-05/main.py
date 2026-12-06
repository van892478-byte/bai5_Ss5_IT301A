from vi_dien_tu import make_txs, make_big_txs, money, balance, largest_spend, add_tx, benchmark, recursion_fails

DS_CO = (200, 400, 800)


def show_menu():
    print()
    print("===== ZALOPAY - LỊCH SỬ VÍ =====")
    print("1. Xem số dư và khoản chi lớn nhất")
    print("2. Nạp hoặc chi")
    print("3. Nạp lịch sử dài (giả lập)")
    print("4. Đo đệ quy và vòng lặp")
    print("5. Thoát")


def summary(txs):
    so_du, cach_tinh = balance(txs)
    print(f"Số dư: {money(so_du)} (tính bằng {cach_tinh}, {len(txs)} giao dịch)")
    if cach_tinh == "đệ quy":
        gd_lon_nhat = largest_spend(txs)
        if gd_lon_nhat is None:
            print("Khoản chi lớn nhất: (không có)")
        else:
            print(f"Khoản chi lớn nhất: {gd_lon_nhat[0]} {money(gd_lon_nhat[2])}")


def benchmark_menu():
    ds_ket_qua = benchmark(DS_CO)
    print("n | đệ quy (ms) | vòng lặp (ms)")
    chi_so = 0
    while chi_so < len(ds_ket_qua):
        kich_co, tg_rec, tg_loop = ds_ket_qua[chi_so]
        print(f"{kich_co} | {tg_rec:.3f} | {tg_loop:.3f}")
        chi_so += 1
    if recursion_fails(5000):
        print("Đệ quy với 5000 giao dịch: gặp RecursionError")
    else:
        print("Đệ quy với 5000 giao dịch: chạy được")


def main():
    ds_gd = make_txs()
    while True:
        show_menu()
        lua_chon = input("Chọn chức năng (1-5): ").strip()
        match lua_chon:
            case "1":
                summary(ds_gd)
            case "2":
                loai_nhap = input("Loại (NAP/CHI): ")
                tien_nhap = input("Số tiền (đồng): ")
                try:
                    gd_moi = add_tx(ds_gd, loai_nhap, tien_nhap)
                    so_du, _ = balance(ds_gd)
                    print(f"Đã ghi {gd_moi[0]}. Số dư: {money(so_du)}")
                except ValueError as loi:
                    print(f"Lỗi: {loi}")
            case "3":
                ds_gd = make_txs() + make_big_txs(20000)
                print(f"Đã nạp lịch sử {len(ds_gd)} giao dịch.")
            case "4":
                benchmark_menu()
            case "5":
                print("Đã đăng xuất ví. Tạm biệt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
