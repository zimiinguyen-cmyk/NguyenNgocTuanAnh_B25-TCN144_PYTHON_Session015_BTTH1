inventory_stock = 100
total_revenue = 0.0

def add_stock(amount):
    global inventory_stock

    inventory_stock += amount

    print(f'Đã nhập thành công {amount} sản phẩm.')
    print(f'Tồn kho hiện tại: {inventory_stock}')

def calculate_final_price(quantity, price):
    """
    Tính tổng tiền cuối cùng của đơn hàng.

    Parameters:
    quantity (int): Số lượng sản phẩm.
    price (float): Đơn giá sản phẩm.

    Returns:
    float: Tổng tiền sau giảm giá và thuế.
    """

    subtotal = quantity * price

    discount = 0

    if subtotal >= 1000:
        discount = subtotal * 0.1

    after_discount = subtotal - discount
    vat = after_discount * 0.08

    return after_discount + vat

def process_sale(quantity):

    if quantity > inventory_stock:
        print(f'Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}.')
        return False

    return True

def print_report():

    print('--- BÁO CÁO KINH DOANH ---')
    print(f'Tồn kho hiện tại: {inventory_stock} sản phẩm')
    print(f'Tổng doanh thu: ${total_revenue}')

def main():
    global inventory_stock
    global total_revenue

    while True:
        choice = input('''
========== TECHSTORE MANAGEMENT SYSTEM ==========
1. Nhập thêm hàng vào kho
2. Bán hàng (Tính toán hóa đơn)
3. Xem báo cáo tổng quan
4. Thoát chương trình
=================================================
Chọn chức năng (1-4): ''')

        match choice:
            case '1':
                print('--- NHẬP HÀNG ---')

                amount = input('Nhập số lượng sản phẩm muốn thêm: ')

                if not amount.isdigit():
                    print('Vui lòng nhập số hợp lệ.')
                elif int(amount) <= 0:
                    print('Dữ liệu nhập vào phải lớn hơn 0.')
                else:
                    add_stock(int(amount))

            case '2':
                print('--- BÁN HÀNG ---')

                quantity = input('Nhập số lượng mua: ')
                price = input('Nhập đơn giá ($): ')

                if not quantity.isdigit() or not price.isdigit():
                    print('Vui lòng nhập số hợp lệ.')
                elif int(quantity) <= 0 or float(price) <= 0:
                    print('Dữ liệu nhập vào phải lớn hơn 0.')
                else:
                    quantity = int(quantity)
                    price = float(price)

                    if process_sale(quantity):
                        subtotal = quantity * price

                        discount = 0
                        if subtotal >= 1000:
                            discount = subtotal * 0.1

                        after_discount = subtotal - discount
                        vat = after_discount * 0.08

                        final_total = calculate_final_price(quantity, price)

                        inventory_stock -= quantity
                        total_revenue += final_total

                        print('-> Hóa đơn chi tiết:')
                        print(f'Số lượng: {quantity} | Đơn giá: ${price}')
                        print(f'Tạm tính: ${subtotal}')
                        print(f'Giảm giá (10%): ${discount}')
                        print(f'Thuế VAT (8%): ${vat}')
                        print(f'Tổng thanh toán: ${final_total}')
                        print('Đã bán thành công!')

            case '3':
                print_report()

            case '4':
                print('Đã lưu dữ liệu.')
                print('Thoát chương trình.')
                break

            case _:
                print('Lựa chọn không hợp lệ.')
main()