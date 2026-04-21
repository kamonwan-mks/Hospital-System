patient = {} 

def main():
    while True: 
        print("--- ระบบจัดการข้อมูลผู้ป่วย ---") 
        print("1) เพิ่มข้อมูล") 
        print("2) ดึงข้อมูล") 
        print("3) ออกจากโปรแกรม") 
        choice = input("กรุณาเลือกรายการ (1-3): ")
        if choice == '1': 
            add_patient() 
        elif choice == '2': 
            search_hn = input("ป้อนหมายเลข HN ที่ต้องการค้นหา: ") 
            get_patient(search_hn) 
        elif choice == '3': 
            break 
        else: 
            print("กรุณาเลือกรายการให้ถูกต้อง (1, 2 หรือ 3)") 

def add_patient():
    print("--- กรอกข้อมูลผู้ป่วยใหม่ ---") 
    hn = input("รหัส HN: ") 
    fname = input("ชื่อ: ") 
    lname = input("นามสกุล: ")
    gender = input("เพศ: ") 
    age = input("อายุ: ") 
    address = input("ที่อยู่: ") 
    phone = input("เบอร์โทรศัพท์: ") 
    patient[hn] = { 
        "รหัส HN": hn, 
        "ชื่อ": fname, 
        "นามสกุล": lname,
        "เพศ": gender, 
        "อายุ": age, 
        "ที่อยู่": address, 
        "เบอร์โทรศัพท์": phone 
    } 
    print("บันทึกข้อมูลเรียบร้อยแล้ว")

def get_patient(HN):
    print("--- ข้อมูลผู้ป่วย ---")
    if HN in patient:
        data = patient[HN]
        print(f"รหัส HN: {data['รหัส HN']}")
        print(f"ชื่อ-นามสกุล: {data['ชื่อ']} {data['นามสกุล']}")
        print(f"เพศ: {data['เพศ']}")
        print(f"อายุ: {data['อายุ']}")
        print(f"ที่อยู่: {data['ที่อยู่']}")
        print(f"เบอร์โทรศัพท์: {data['เบอร์โทรศัพท์']}")
    else:
        print("ไม่พบข้อมูลผู้ป่วยรหัสนี้ในระบบ")

main()