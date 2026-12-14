PHI_MOI_GIO = 4000
SUC_CHUA = 3
GIA_CO_BAN = {"xe_may": 3000, "o_to": 20000}
bai_xe = []


def gui_xe(bien_so, loai, gio_vao):
    if len(bai_xe) >= SUC_CHUA:
        return False
    if loai not in GIA_CO_BAN:
        return False
    for xe in bai_xe:
        if xe["bien_so"] == bien_so:
            return False
    bai_xe.append({"bien_so": bien_so, "loai": loai, "gio_vao": gio_vao})
    return True


def xem_bai_xe():
    for xe in bai_xe:
        print(
            f"Biển số: {xe['bien_so']} | "
            f"Loại xe: {xe['loai']} | Giờ vào: {xe['gio_vao']}"
        )
    return SUC_CHUA - len(bai_xe)


def lay_xe(bien_so, gio_ra):
    pass


if __name__ == "__main__":
    print("Quản lý nhà gửi xe")
    print("Gửi xe hợp lệ:", gui_xe("43A-111.11", "o_to", 7))
    print("Gửi trùng biển số:", gui_xe("43A-111.11", "o_to", 8))
    print("Gửi loại xe sai:", gui_xe("43B-222.22", "xe_dap", 8))
    print("Số chỗ trống hiện tại:", xem_bai_xe())
