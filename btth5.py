customer_id = 1
count_customer= 0
count_max = 0
sum = 0
while True:
    price = input(f"khách hàng {customer_id}: Nhập giá trị hóa đơn: ")
    sum += price
    count_customer +=1
    
    if price >= 1000000:
        count_max +=1
    
    again = input("Có muốn nhập tiếp thêm không? (C/K): ")
    if again == "C":
        customer_id +=1
    else:
        break
    
        
        
        
print("--- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ---")
print(f"Tổng số hóa đơn đã xử lý: {customer_id} hóa đơn")
print(f"Tổng doanh thu ngày hôm nay: {sum} VND")
print(f"Số hóa đơn lớn (>=1000000 VND): {count_max} hóa đơn ")
print(f"Tỷ lệ hóa đơn lớn đạt: {(count_max / count_customer) * 100 }% trêm tổng số hóa đơn" )

