class Product:
    def __init__(self, id, name, price, quantity_sold, discount):
        self.id = id
        self.name = name
        self.price = price
        self.quantity_sold = quantity_sold
        self.discount = discount
        self.total_revenue = 0
        self.revenue_type = ""
    
    def calculate_revenue(self):
        self.total_revenue = self.price * self.quantity_sold - self.discount
    
    def classify_revenue(self):
        if self.total_revenue < 5000000:
            self.revenue_type = "Thap"
        elif self.total_revenue < 20000000:
            self.revenue_type = 'Trung binh'
        elif self.total_revenue < 50000000:
            self.revenue_type = 'Kha'
        else: 
            self.revenue_type = 'Cao'
    
class ProductManager:
    def __init__(self):
        self.products = []

    def add_product(self):
        id = input("Nhap id: ")
        name = input("Nhap ten: ")
        price = float(input("Nhap gia: "))
        quantity_sold = int(input("Nhap so luong: "))
        discount = float(input("Nhap giam gia: "))
        new_product = Product(id, name, price, quantity_sold, discount)
        new_product.calculate_revenue()
        new_product.classify_revenue()
        self.products.append(new_product)
        print("Them thanh cong!")
        
    def show_all(self):
        if not self.products:
            print("Danh sach trong!")
            return
        
        print("----- DANH SACH NHAN VIEN -----")
        for p in self.products:
            print(
                f"Mã sản phẩm: {p.id} |"
                f"Ten: {p.name} |"
                f"Gia: {p.price} |"
                f"So luong da ban: {p.quantity_sold} |"
                f"Giam gia: {p.discount} |"  
                f"Tong doanh thu: {p.total_revenue} |"
                f"Loai doanh thu: {p.revenue_type}"
            )
            
    def update_product(self):
        if not self.products:
            print("Danh sach trong!")
            return
        
        upd_id = input("Nhap id can sua: ")
        for p in self.products:
            if p.id == upd_id:
                p.name = input("Nhap ten moi: ")
                p.price = float(input("Nhap gia moi: "))
                p.quantity_sold = int(input("Nhap so luong moi: "))
                p.discount = float(input("Nhap giam gia moi: "))
                p.calculate_revenue()
                p.classify_revenue()
                print("Cap nhat thanh cong!")
                return
        print("Khong tim thay!") 
        
    def delete_product(self):
        if not self.products:
            print("Danh sach trong!")
            return
        
        del_id = input("Nhap id can xoa: ")
        for p in self.products:
            if p.id == del_id:
                self.products.remove(p)
                print("Xoa thanh cong!")
                return
        print("Khong tim thay!")   
        
    def search_product(self):
        if not self.products:
            print("Danh sach trong!")
            return

        search_id = input("Nhap id can tim: ")
        for p in self.products:
            if p.id == search_id:
                print(
                    f"Mã sản phẩm: {p.id} |"
                    f"Tên: {p.name} |"
                    f"Giá: {p.price} |"
                    f"Số lượng đã bán: {p.quantity_sold} |"
                    f"Giảm giá: {p.discount} |"
                    f"Tổng doanh thu: {p.total_revenue} |"
                    f"Loại doanh thu: {p.revenue_type}"
                )
                return
        print("Khong tim thay san pham!")    
        
    def revenue_statistics(self):
        if not self.products:
            print("Danh sach trong!")
            return

        total_revenue = sum(p.total_revenue for p in self.products)
        max_product = max(self.products, key=lambda p: p.total_revenue)
        min_product = min(self.products, key=lambda p: p.total_revenue)
        low = medium = good = high = 0

        for p in self.products:
            if p.revenue_type == "Thap":
                low += 1
            elif p.revenue_type == "Trung binh":
                medium += 1
            elif p.revenue_type == "Kha":
                good += 1
            else:
                high += 1

        print("\n===== THONG KE DOANH THU =====")
        print(f"Tong doanh thu: {total_revenue} VND")
        print(f"San pham doanh thu cao nhat: {max_product.name} ({max_product.total_revenue} VND)")
        print(f"San pham doanh thu thap nhat: {min_product.name} ({min_product.total_revenue} VND)")
        print("\nSo luong san pham theo loai doanh thu:")
        print(f"Thap: {low}")
        print(f"Trung binh: {medium}")
        print(f"Kha: {good}")
        print(f"Cao: {high}")


manager = ProductManager()

def main():
    while True:
        print('''
================ MENU ================
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật sản phẩm
4. Xóa sản phẩm
5. Tìm kiếm sản phẩm
6. Thống kê doanh thu
7. Thoát
======================================
              ''')
        choice = input("Nhập lựa chọn của bạn: ")
        if not choice.isdigit():
            print("Lua chon chua hop le!")
            continue
        choice = int(choice)
        match choice:
            case 1:
                manager.show_all()
            
            case 2:
                manager.add_product()
            
            case 3:
                manager.update_product()
            
            case 4:
                manager.delete_product()
                
            case 5:
                manager.search_product()
                
            case 6:
                manager.revenue_statistics()
            
            case 7:
                print("Thoat chuong trinh!")
                break
            
            case _:
                print("Lua chon chua hop le!")
                
if __name__ == "__main__":
    main()