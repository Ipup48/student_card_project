import sys
from pathlib import Path

# เพิ่ม path สำหรับป้องกันการ import พลาดกรณีรันข้ามโฟลเดอร์
sys.path.insert(0, str(Path(__file__).parent))

from src.models.student import Student
from src.services.card_service import CardService
from src.views.card_renderer import CardRenderer

def main():
    """ฟังก์ชันหลักของระบบทดสอบ"""
    print("=" * 60)
    print("ระบบจัดการบัตรนักศึกษา - มหาวิทยาลัยราชภัฏนครปฐม")
    print("=" * 60)
    
    # สร้าง Service ตัวจัดการ
    service = CardService()
    
    # จำลองข้อมูลนักศึกษา
    student_data = {
        "student_id": "674259022",
        "first_name_th": "วุฒิชัย",
        "last_name_th": "จันทร์มีชัย",
        "first_name_en": "Wuttichai",
        "last_name_en": "Janmeechai",
        "faculty": "คณะวิทยาศาสตร์และเทคโนโลยี",
        "photo_path": "assets/profile.jpg",
    }
    
    # 1. สร้างนักศึกษา
    student = service.create_student(**student_data)
    print(f"\n✅ สร้างข้อมูลนักศึกษาสำเร็จ: {student}")
    
    # 2. สร้างบัตร
    card = service.create_card(student, expire_years=4, card_type="VISA")
    print(f"✅ ออกบัตรนักศึกษาสำเร็จ: {card}")
    
    # 3. ตรวจสอบบัตรความถูกต้อง
    validation = service.validate_card(card)
    print(f"\n🔍 ผลการตรวจสอบบัตร:")
    print(f"  - Valid Status: {validation['is_valid']}")
    if validation['errors']:
        print(f"  - Errors: {validation['errors']}")
    if validation['warnings']:
        print(f"  - Warnings: {validation['warnings']}")
        
    # 4. แสดงข้อมูลการ์ดพื้นฐาน
    print(f"\n💳 ข้อมูลสเปกบัตร:")
    print(f"  - Card Number: {card.formatted_card_number}")
    print(f"  - CVV: {card.cvv}")
    print(f"  - Issue Date: {card.issue_date.strftime('%d/%m/%Y')}")
    print(f"  - Expire Date (Thai Format): {card.expire_date_thai}")
    print(f"  - Days Until Expire: {card.get_days_until_expire()} วัน")
    
    # 5. แสดงบัตรในรูปแบบ Console Text
    renderer = CardRenderer(card)
    print(f"\n📸 ภาพจำลองหน้าบัตรบน Console:")
    print(renderer.render_text())
    
    # 6. สร้างและบันทึกไฟล์ HTML สำหรับแสดงผลบนบราวเซอร์
    html_content = renderer.render_html()
    output_file = "student_card.html"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"\n🌐 สร้างไฟล์สำหรับบราวเซอร์สำเร็จ: {output_file}")
    
    # 7. สรุปผลสถิติระบบ
    stats = service.get_statistics()
    print(f"\n📊 สรุปสถิติหลังรันระบบ:")
    print(f"  - บัตรทั้งหมดในระบบ: {stats['total_cards']} ใบ")
    print(f"  - บัตรที่ยังใช้งานได้: {stats['active_cards']} ใบ")
    print(f"  - บัตรที่หมดอายุ: {stats['expired_cards']} ใบ")

if __name__ == "__main__":
    main()