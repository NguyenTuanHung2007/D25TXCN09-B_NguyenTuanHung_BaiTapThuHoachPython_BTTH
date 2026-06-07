import json
import os

FILE_PATH = 'data.json'
players = []

def load_data():
    global players
    if os.path.exists(FILE_PATH):
        try:
            with open(FILE_PATH, 'r', encoding='utf-8') as file:
                players = json.load(file)
        except:
            players = []
    else:
        players = []

def save_data():
    with open(FILE_PATH, 'w', encoding='utf-8') as file:
        json.dump(players, file, indent=4, ensure_ascii=False)

def calculate_achievement(goals, assists):
    return (goals * 2) + assists

def get_rank(score):
    if score > 40:
        return 'Vang'
    elif score > 20:
        return 'Bac'
    return 'Dong'

def display_all(source=None):
    if source is None:
        load_data()
        source = players
    if not source:
        print('Danh sach trong')
        return
    print('-' * 105)
    print(f"{'Ma CT':<10} | {'Ten Cau Thu':<20} | {'So Tran':<8} | {'Ban Thang':<10} | {'Kien Tao':<10} | {'Diem':<6} | {'Danh Hieu'}")
    print('-' * 105)
    for p in source:
        print(f"{p['ma_ct']:<10} | {p['ten_ct']:<20} | {p['so_tran']:<8} | {p['ban_thang']:<10} | {p['kien_tao']:<10} | {p['diem_thanh_tich']:<6} | {p['danh_hieu']}")
    print('-' * 105)

def get_valid_input(label):
    while True:
        try:
            value = int(input(f'Nhap {label}: '))
            if value >= 0:
                return value
            print('Gia tri phai lon hon hoac bang 0')
        except ValueError:
            print('Vui long nhap so nguyen')

def create_player():
    while True:
        player_id = input('Nhap Ma CT: ')
        is_duplicate = False
        for p in players:
            if p['ma_ct'] == player_id:
                is_duplicate = True
                break
        if is_duplicate:
            print('Ma cau thu da ton tai')
        else:
            break
            
    full_name = input('Nhap Ten cau thu: ')
    matches = get_valid_input('so tran')
    goals = get_valid_input('so ban thang')
    assists = get_valid_input('so kien tao')
    
    total_score = calculate_achievement(goals, assists)
    award = get_rank(total_score)
    
    new_entry = {
        'ma_ct': player_id,
        'ten_ct': full_name,
        'so_tran': matches,
        'ban_thang': goals,
        'kien_tao': assists,
        'diem_thanh_tich': total_score,
        'danh_hieu': award
    }
    players.append(new_entry)
    save_data()
    print('Them cau thu thanh cong')

def modify_player():
    player_id = input('Nhap Ma CT can cap nhat: ')
    for p in players:
        if p['ma_ct'] == player_id:
            print(f'Dang cap nhat cho cau thu: {p["ten_ct"]}')
            p['ban_thang'] = get_valid_input('so ban thang moi')
            p['kien_tao'] = get_valid_input('so kien tao moi')
            p['diem_thanh_tich'] = calculate_achievement(p['ban_thang'], p['kien_tao'])
            p['danh_hieu'] = get_rank(p['diem_thanh_tich'])
            save_data()
            print('Cap nhat thanh cong')
            return
    print('Khong tim thay cau thu')

def remove_player():
    player_id = input('Nhap Ma CT can xoa: ')
    for i in range(len(players)):
        if players[i]['ma_ct'] == player_id:
            confirm = input(f'Ban co chac muon xoa cau thu {players[i]["ten_ct"]}? (y/n): ')
            if confirm.lower() == 'y':
                players.pop(i)
                save_data()
                print('Da xoa cau thu')
            return
    print('Khong tim thay cau thu')

def find_player():
    query = input('Nhap ten hoac Ma CT can tim: ').lower()
    search_results = [p for p in players if query in p['ma_ct'].lower() or query in p['ten_ct'].lower()]
    if not search_results:
        print('Khong tim thay ket qua')
    else:
        display_all(search_results)

def order_players():
    print('1. Sap xep theo Diem thanh tich giam dan')
    print('2. Sap xep theo Ban thang giam dan')
    mode = input('Chon kieu sap xep: ')
    if mode == '1':
        players.sort(key=lambda x: x['diem_thanh_tich'], reverse=True)
        print('Da sap xep theo diem thanh tich giam dan')
    elif mode == '2':
        players.sort(key=lambda x: x['ban_thang'], reverse=True)
        print('Da sap xep theo ban thang giam dan')
    else:
        print('Lua chon khong hop le')

def summary_report():
    report = {'Vang': 0, 'Bac': 0, 'Dong': 0}
    for p in players:
        if p['danh_hieu'] in report:
            report[p['danh_hieu']] += 1
    print('Thong ke so luong cau thu theo danh hieu:')
    for key, val in report.items():
        print(f'{key}: {val}')

def extreme_players():
    if not players:
        print('Danh sach trong')
        return
    highest = max(players, key=lambda x: x['diem_thanh_tich'])['diem_thanh_tich']
    lowest = min(players, key=lambda x: x['diem_thanh_tich'])['diem_thanh_tich']
    
    print(f'Cau thu co diem thanh tich cao nhat ({highest}):')
    for p in players:
        if p['diem_thanh_tich'] == highest:
            print(f"- {p['ten_ct']} (Ma: {p['ma_ct']})")
            
    print(f'Cau thu co diem thanh tich thap nhat ({lowest}):')
    for p in players:
        if p['diem_thanh_tich'] == lowest:
            print(f"- {p['ten_ct']} (Ma: {p['ma_ct']})")

def main_menu():
    load_data()
    while True:
        print('\n--- HE THONG QUAN LY CAU THU ---')
        print('1. Hien thi danh sach cau thu')
        print('2. Them moi cau thu')
        print('3. Cap nhat thong tin cau thu')
        print('4. Xoa cau thu')
        print('5. Tim kiem cau thu')
        print('6. Sap xep danh sach')
        print('7. Thong ke danh hieu')
        print('8. Thong ke so luong theo danh hieu')
        print('9. Cau thu co diem cao nhat va thap nhat')
        print('10. Thoat')
        
        user_choice = input('Chon chuc nang (1-10): ')
        
        if user_choice == '1':
            display_all()
        elif user_choice == '2':
            create_player()
        elif user_choice == '3':
            modify_player()
        elif user_choice == '4':
            remove_player()
        elif user_choice == '5':
            find_player()
        elif user_choice == '6':
            order_players()
        elif user_choice == '7' or user_choice == '8':
            summary_report()
        elif user_choice == '9':
            extreme_players()
        elif user_choice == '10':
            print('Ket thuc chuong trinh')
            break
        else:
            print('Lua chon khong hop le')

if __name__ == '__main__':
    main_menu()