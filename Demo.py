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
        revenue = self.price * self.quantity_sold - self.discount
        self.total_revenue = max(0, revenue)

    def classify_revenue(self):
        if self.total_revenue < 5000000:
            self.revenue_type = "Thấp"
        elif self.total_revenue < 20000000:
            self.revenue_type = "Trung bình"
        elif self.total_revenue < 50000000:
            self.revenue_type = "Khá"
        else:
            self.revenue_type = "Cao"

class ProductManager:
    def __init__(self):
        self.products = []

    def find_by_id(self, product_id):
        for product in self.products:
            if product.id == product_id:
                return product
        return None
    
    def input_float(self, message):
        while True:
            try:
                value = float(input(message))
                if value < 0:
                    print("Giá trị phải >= 0!")
                    continue
                return value
            except ValueError:
                print("Vui lòng nhập số hợp lệ!")

    def input_int(self, message):
        while True:
            try:
                value = int(input(message))
                if value < 0 or value > 10000:
                    print("Số lượng phải từ 0 đến 10000!")
                    continue
                return value
            except ValueError:
                print("Vui lòng nhập số nguyên hợp lệ!")

    def show_all(self):
        if not self.products:
            print("Danh sách sản phẩm đang rỗng!")
            return
        print("-" * 120)
        print("{:<10}| {:<20}| {:<12}| {:<12}| {:<12}| {:<15}| {:<15}".format(
            "Mã SP", "Tên sản phẩm", "Giá bán", "SL bán", "Giảm giá", "Doanh thu", "Loại DT"
        ))
        print("-" * 120)
        for product in self.products:
            print("{:<10}| {:<20}| {:<12,.0f}| {:<12}| {:<12,.0f}| {:<15,.0f}| {:<15}".format(
                product.id,
                product.name,
                product.price,
                product.quantity_sold,
                product.discount,
                product.total_revenue,
                product.revenue_type
            ))

    def add_product(self):
        product_id = input("Nhập mã sản phẩm: ").strip().upper()
        if product_id == "":
            print("Mã sản phẩm không được rỗng!")
            return
        if self.find_by_id(product_id):
            print("Mã sản phẩm đã tồn tại!")
            return
        name = input("Nhập tên sản phẩm: ").strip()
        if name == "":
            print("Tên sản phẩm không được rỗng!")
            return
        price = self.input_float("Nhập giá bán: ")
        quantity_sold = self.input_int("Nhập số lượng đã bán: ")
        discount = self.input_float("Nhập giảm giá: ")
        product = Product(product_id, name, price, quantity_sold, discount)
        product.calculate_revenue()
        product.classify_revenue()
        self.products.append(product)
        print("Thêm sản phẩm thành công!")

    def update_product(self):
        product_id = input("Nhập mã sản phẩm cần cập nhật: ").upper()
        product = self.find_by_id(product_id)
        if not product:
            print("Không tìm thấy sản phẩm cần cập nhật!")
            return
        product.price = self.input_float("Giá bán mới: ")
        product.quantity_sold = self.input_int("Số lượng bán mới: ")
        product.discount = self.input_float("Giảm giá mới: ")
        product.calculate_revenue()
        product.classify_revenue()
        print("Cập nhật sản phẩm thành công!")

    def delete_product(self):
        product_id = input("Nhập mã sản phẩm cần xóa: ").upper()
        product = self.find_by_id(product_id)
        if not product:
            print("Không tìm thấy sản phẩm cần xóa!")
            return
        confirm = input("Bạn có chắc muốn xóa sản phẩm này không? (Y/N): ")
        if confirm.lower() == "y":
            self.products.remove(product)
            print("Xóa sản phẩm thành công!")
        elif confirm.lower() == "n":
            print("Đã hủy thao tác xóa!")
        else:
            print("Lựa chọn không hợp lệ!")

    def search_product(self):
        keyword = input("Nhập từ khóa tìm kiếm: ").lower()
        found = False
        for product in self.products:
            if keyword in product.name.lower():
                found = True
                print(f"{product.id} - {product.name} - {product.total_revenue:,.0f}")
        if not found:
            print("Không tìm thấy sản phẩm phù hợp!")

    def statistics(self):
        if not self.products:
            print("Chưa có dữ liệu để thống kê!")
            return
        result = {
            "Thấp": 0,
            "Trung bình": 0,
            "Khá": 0,
            "Cao": 0
        }
        for product in self.products:
            result[product.revenue_type] += 1
        print("-" * 40)
        print("{:<20} {:<10}".format("Loại doanh thu", "Số lượng"))
        print("-" * 40)
        for key, value in result.items():
            print("{:<20} {:<10}".format(key, value))

def show_menu():
    manager = ProductManager()
    while True:
        choice = input('''
        ================ MENU ================
        1. Hiển thị danh sách sản phẩm
        2. Thêm sản phẩm mới
        3. Cập nhật sản phẩm
        4. Xóa sản phẩm
        5. Tìm kiếm sản phẩm
        6. Thống kê doanh thu
        7. Thoát
        =====================================
        Nhập lựa chọn của bạn: ''').strip()
        match choice:
            case "1":
                manager.show_all()
            case "2":
                manager.add_product()
            case "3":
                manager.update_product()
            case "4":
                manager.delete_product()
            case "5":
                manager.search_product()
            case "6":
                manager.statistics()
            case "7":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý sản phẩm!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")
show_menu()
