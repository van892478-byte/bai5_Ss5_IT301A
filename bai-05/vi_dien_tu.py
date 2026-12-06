import timeit

RECURSION_SAFE = 500
DU_LIEU_MAU = [
    ["ZP001", "NAP", 500000], ["ZP002", "CHI", 45000], ["ZP003", "CHI", 120000],
    ["ZP004", "NAP", 200000], ["ZP005", "CHI", 89000], ["ZP006", "CHI", 35000],
]


def make_txs():
    return [gd[:] for gd in DU_LIEU_MAU]


def make_big_txs(n):
    return [[f"ZP{chi_so}", "NAP" if chi_so % 3 == 0 else "CHI", 1000 + chi_so % 9 * 1000] for chi_so in range(n)]


def money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def net_rec(txs, i=0):
    if i >= len(txs):
        return 0
    so_tien = txs[i][2] if txs[i][1] == "NAP" else -txs[i][2]
    return so_tien + net_rec(txs, i + 1)


def net_loop(txs):
    """"""
    so_du = 0
    chi_so = 0
    while chi_so < len(txs):
        if txs[chi_so][1] == "NAP":
            so_du += txs[chi_so][2]
        else:
            so_du -= txs[chi_so][2]
        chi_so += 1
    return so_du


def balance(txs):
    if len(txs) <= RECURSION_SAFE:
        return net_rec(txs), "đệ quy"
    return net_loop(txs), "vòng lặp"


def largest_spend(txs, i=0):
    if i >= len(txs):
        return None
    lon_nhat_sau = largest_spend(txs, i + 1)
    if txs[i][1] != "CHI":
        return lon_nhat_sau
    if lon_nhat_sau is None or txs[i][2] >= lon_nhat_sau[2]:
        return txs[i]
    return lon_nhat_sau


def add_tx(txs, kind_text, amount_text):
    loai = kind_text.strip().upper()
    if loai != "NAP" and loai != "CHI":
        raise ValueError("Loại phải là NAP hoặc CHI")

    try:
        so_tien = int(amount_text.strip())
    except ValueError:
        raise ValueError("Số tiền phải là số nguyên dương")

    if so_tien <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    so_du_hien_tai = net_loop(txs)
    if loai == "CHI" and so_tien > so_du_hien_tai:
        raise ValueError(f"Số dư không đủ: còn {money(so_du_hien_tai)}")

    gd_moi = [f"ZP{len(txs) + 1:03d}", loai, so_tien]
    txs.append(gd_moi)
    return gd_moi


def benchmark(sizes, number=20):
    ket_qua = []
    chi_so = 0
    while chi_so < len(sizes):
        kich_co = sizes[chi_so]
        ds_gd = make_big_txs(kich_co)
        tg_rec = timeit.timeit(lambda: net_rec(ds_gd), number=number) * 1000 / number
        tg_loop = timeit.timeit(lambda: net_loop(ds_gd), number=number) * 1000 / number
        ket_qua.append((kich_co, tg_rec, tg_loop))
        chi_so += 1
    return ket_qua


def recursion_fails(n):
    ds_gd = make_big_txs(n)
    try:
        net_rec(ds_gd)
        return False
    except RecursionError:
        return True
