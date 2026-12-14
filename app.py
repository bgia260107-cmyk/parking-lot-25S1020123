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
    for i, xe in enumerate(bai_xe):
        if xe["bien_so"] == bien_so:
            if gio_ra < xe["gio_vao"]:
                return -1
            so_gio = gio_ra - xe["gio_vao"]
            phi = GIA_CO_BAN[xe["loai"]]
            if so_gio > 2:
                phi += (so_gio - 2) * PHI_MOI_GIO
            bai_xe.pop(i)
            return phi
    return -1


if __name__ == "__main__":
    print("Quản lý nhà gửi xe")
    print("Gửi ô tô lúc 7h:", gui_xe("43A-111.11", "o_to", 7))
    print("Gửi xe máy lúc 8h:", gui_xe("43C1-555.55", "xe_may", 8))
    print("Chỗ trống sau gửi:", xem_bai_xe())
    print("Lấy ô tô lúc 11h:", lay_xe("43A-111.11", 11))
    print("Lấy xe máy giờ ra < vào:", lay_xe("43C1-555.55", 6))
    print("Lấy xe không có trong bãi:", lay_xe("99Z-999.99", 10))
    print("Chỗ trống cuối:", xem_bai_xe())
