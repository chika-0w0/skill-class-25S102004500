HOC_PHI = 60000

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]

def dang_ky(ma_lop, ma_sv):
    for l in lop:
        if l["ma"] == ma_lop:
            if len(l["ds_sv"]) >= l["si_so"] or ma_sv in l["ds_sv"]:
                return False
            l["ds_sv"].append(ma_sv)
            return True
    return False

def xem_lop():
    tong_hoc_phi = 0
    for l in lop:
        so_sv = len(l["ds_sv"])
        print(f"{l['ma']} - {l['ten']}: {so_sv}/{l['si_so']}")
        tong_hoc_phi += so_sv * HOC_PHI
    return tong_hoc_phi

def chuyen_lop(ma_sv, lop_cu, lop_moi):
    if lop_cu == lop_moi:
        return False

    obj_cu = None
    obj_moi = None
    for l in lop:
        if l["ma"] == lop_cu:
            obj_cu = l
        elif l["ma"] == lop_moi:
            obj_moi = l

    if obj_cu is None or obj_moi is None:
        return False
    if ma_sv not in obj_cu["ds_sv"]:
        return False
    if len(obj_moi["ds_sv"]) >= obj_moi["si_so"] or ma_sv in obj_moi["ds_sv"]:
        return False

    obj_cu["ds_sv"].remove(ma_sv)
    obj_moi["ds_sv"].append(ma_sv)
    return True

if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")
    print(dang_ky("L01", "25S1020045"))  # True
    print(dang_ky("L01", "25S1020045"))  # False (trùng)
    print("Chuyển lớp:", chuyen_lop("25S1020045", "L01", "L03"))
    print("Tổng học phí:", xem_lop())