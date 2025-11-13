from operator import itemgetter

products_list = []

def convert_to_int(str_input):
    if str_input.isdigit():
        return int(str_input)
    else:
        new_str_input = input('Price value is not accepted. Please, enter an integer value: ')
        convert_to_int(new_str_input)

def add_new_product(**info):
    products_list.append(info)
    print("New product's information was inserted successfully.\n")

def get_operation_type():
    return input("If you want to add new product, enter 'a' for adding or 'c' for canceling: ")

adding_flag = True
while adding_flag:
    user_operation = None
    while user_operation not in ('a', 'c'):
        user_operation = get_operation_type()
    
    if user_operation == 'c':
        adding_flag = False
    elif user_operation == 'a':
        print('\nPlease, enter below information:')
        p_name = input('Product Name: ')
        sku = input('SKU: ')
        price = input('Price: ')
        price = convert_to_int(price)
        add_new_product(product_name = p_name, sku = sku, price = price)

# sorted products list in asc and desc
sorted_products_asc = sorted(products_list, key = itemgetter('price'))
sorted_products_desc = sorted(products_list, key = itemgetter('price'), reverse = True)

def show_menu():
    print('\n\nAll products were inserted. Now, you can execute some reports from data:')
    print('For average price of products >> ave')
    print('For min price of products >> min')
    print('For max price of products >> max')
    print('For sort products in asc >> s_a')
    print('For sort products in desc >> s_d')
    print('For close the app >> c')
    user_operation = input('Please, enter your operation: ')
    match user_operation:
        case 'ave':
            sum_price = 0
            for product in products_list:
                for key, value in product.items():
                    if key == 'price':
                        sum_price += value
            print(f'\nThe average price of products is: {sum_price / len(products_list)}')
            show_menu()
        case 'min':
            print('\nThe product of min price:')
            print(sorted_products_asc[0])
            show_menu()
        case 'max':
            print('\nThe product of max price:')
            print(sorted_products_asc[-1])
            show_menu()
        case 's_a':
            print('\nThe sorted list by ASC:')
            print(sorted_products_asc)
            show_menu()
        case 's_d':
            print('\nThe sorted list by DESC:')
            print(sorted_products_desc)
            show_menu()
        case 'c':
            print('\nThank you!')
        case _:
            print('\nYour enter incorrect operation. Please, enter the right one:')
            show_menu()

show_menu()
