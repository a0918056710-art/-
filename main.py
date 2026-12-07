import random

# ==================================
# 1. 遊戲初始化模組
# ==================================

def setup_game():
    print("================================")
    print("       校園生存大作戰")
    print("================================")
    print("遊戲共進行300回合")
    print("累積學分，成為校園生存高手！")

    players = create_players()
    board = initialize_board()

    return players, board


def create_players():
    players = []

    num = int(input("請輸入玩家人數（2~4人）："))

    while num < 2 or num > 4:
        print("玩家人數必須為2~4人！")
        num = int(input("請重新輸入："))

    for i in range(num):
        name = input("請輸入玩家名稱：")

        player = {
            "name": name,
            "money": 500,
            "credits": 0,
            "position": 0,
            "bag": []
        }

        players.append(player)

    return players


def initialize_board():
    board = [
        "起點",
        "宿舍",
        "圖書館",
        "教室",
        "隨機事件",
        "教室",
        "餐廳",
        "便利商店",
        "隨機事件",
        "教室",
        "隨機事件",
        "圖書館",
        "餐廳",
        "任務格",
        "便利商店",
        "隨機事件",
        "任務格",
    ]

    return board


# ==================================
# 2. 玩家管理模組
# ==================================

def show_player_status(player):
    print("\n--- 玩家狀態 ---")
    print("玩家：", player["name"])
    print("金錢：", player["money"])
    print("學分：", player["credits"])
    print("目前位置：", player["position"])


def update_player_money(player, amount):
    player["money"] += amount

    if player["money"] < 0:
        player["money"] = 0


def update_player_credits(player, amount):
    player["credits"] += amount

    if player["credits"] < 0:
        player["credits"] = 0


# ==================================
# 3.玩家背包模組
# ==================================

def show_backpack(player):

    print("\n===== 玩家背包 =====")

    if len(player["bag"]) == 0:

        print("目前背包沒有道具！")

    else:

        for i, item in enumerate(player["bag"]):

            print(i + 1, ".", item)

    print("====================")

# ==================================
# 4. 棋盤移動模組
# ==================================

def roll_dice():
    dice = random.randint(1, 6)
    print("骰子點數：", dice)
    return dice


def move_player(player, steps, board):
    player["position"] = (
        player["position"] + steps
    ) % len(board)

    print("移動後的位置：", board[player["position"]])


def check_tile(player, board):
    tile = board[player["position"]]

    print("\n你目前停留在：", tile)

    print("\n你目前停留在：", tile)

    if tile == "宿舍":
        update_player_money(player ,50)

    elif tile == "圖書館":
        update_player_credits(player ,1)
        print("用功讀書！獎勵1學分")
    
    elif tile == "教室":
        update_player_credits(player,1)
        print("認真聽講！獲得1學分")
        
    elif tile == "餐廳":
        update_player_money(player ,-60)
        print("抵達餐廳～去吃個飯吧！")
        
    elif tile == "便利商店":
        enter_store(player)
        
    elif tile == "任務格":
        generate_task(player)

    else:
        trigger_random_event(player)

# ==================================
# 5. 便利商店模組
# ==================================

# 完整商品資料（保存原始價格）
all_items = {

    "1": {"name": "行動電源", "price": 60},
    "2": {"name": "便當券", "price": 50},
    "3": {"name": "保溫瓶", "price": 40},
    "4": {"name": "手作材料", "price": 40},
    "5": {"name": "筆記本", "price": 40},
    "6": {"name": "悠遊卡", "price": 70},
    "7": {"name": "校園地圖", "price": 20},
    "8": {"name": "電腦保護套", "price": 70},
    "9": {"name": "便利雨傘", "price": 30},
    "10": {"name": "耳機", "price": 60},
    "11": {"name": "小點心", "price": 30},
    "12": {"name": "護身小吊飾", "price": 30},
    "13": {"name": "參考書", "price": 80},
    "14": {"name": "螢光筆", "price": 20},
    "15": {"name": "折價券", "price": 40},
    "16": {"name": "校園紀念品", "price": 50},
    "17": {"name": "學生證套", "price": 20},
    "18": {"name": "資料夾", "price": 30},
    "19": {"name": "讀書計時器", "price": 50},
    "20": {"name": "幸運餅乾", "price": 30}

}


# 目前商店庫存（遊戲開始時全部都有）
items = {
    key: value.copy()
    for key, value in all_items.items()
}


# 顯示商店商品
def show_item_shop():

    print("\n===== 便利商店 =====")

    if len(items) == 0:

        print("目前商品已售完！")

    else:

        for key, item in items.items():

            print(key, item["name"], item["price"], "元")

    return items


# 購買道具
def buy_item(player, item):

    if player["money"] >= item["price"]:

        update_player_money(player, -item["price"])

        player["bag"].append(item["name"])

        # 從商店移除已購買的商品
        for key, value in items.items():

            if value["name"] == item["name"]:

                del items[key]
                break

        print("成功購買：", item["name"])
        print("道具已放入背包！")

        show_backpack(player)

    else:

        print("金幣不足，無法購買！")


# 進入便利商店
def enter_store(player):

    answer = input("是否要購買道具？(y/n)：")

    if answer == "y":

        shop_items = show_item_shop()

        if len(shop_items) == 0:
            return

        choice = input("請輸入想購買的道具編號：")

        if choice in shop_items:

            buy_item(player, shop_items[choice])

        else:

            print("沒有這項道具！")

    else:

        print("你選擇不購買道具。")


# 道具使用後，放回商店
def return_item_to_shop(used_item):

    for key, item in all_items.items():

        if item["name"] == used_item:

            items[key] = item.copy()

            print(used_item, "已重新上架！")

            break        
# ==================================
# 6. 任務系統模組
# ==================================

def generate_task(player):
    tasks = [
        "自我介紹-用15秒介紹自己",
        "情緒辨識-說出一種情緒，並舉出一個可能引發這種情緒的情境",
        "校園求助-說出一個大學裡可以尋求協助的單位",
        "時間管理-說出一個幫助自己準時完成作業或出門的方法",
        "友善邀請-用一句話邀請同學一起吃飯或參加活動",
        "壓力調適-說出一種健康的放鬆方式",
        "合作解方-說出一種讓分組報告更順利的方法",
        "課堂提問-示範提出一個有禮貌、清楚的課堂問題",
        "記憶挑戰-在10秒內說出3種校園中常見的物品",
        "優點發現-說出自己的一項優點或曾經努力完成的一件事",
        "傾聽練習-假設同學因報告而緊張，說一句能表達理解與支持的話",
        "預算規劃-假設午餐預算為100元，說出一種合理的花費安排",
        "讀書策略-說出一種能幫助自己理解或記住課程內容的方法",
        "社交破冰-想出一個適合與新同學聊天的話題",
        "禮貌拒絕-示範一句委婉拒絕邀約、又不傷害對方的說法",
        "團隊鼓勵-對隊友說一句具體、真誠的鼓勵",
        "目標設定-說出一個自己在本週可以完成的小目標",
        "校園安全-說出一項在校園中值得注意的安全事項",
        "資訊查證-說出一種判斷網路資訊是否可信的方法",
        "休息提醒-說出一個在長時間讀書時幫助自己適度休息的方法",
        "同理心-假設同學報告失利，說出他可能有的感受，以及你可以如何回應",
        "問題解決-說出遇到困難時，可以採取的第一個實際行動",
        "簡報技巧-說出一個讓上台報告更清楚或更自然的小技巧",
        "人際界線-說出一個尊重自己與他人界線的做法",
        "健康飲食-說出一項能讓日常飲食更均衡的原則",
        "校園探索-說出圖書館的一項功能或可以提供的服務",
        "學習反思-說出一件你今天可能從課堂或生活中學到的事",
        "衝突溝通-說出一種表達不同意見、同時尊重對方的方式",
        "善意行動-想出一個自己今天就能做到的小小善意行動",
        "勇敢發問-提出一個你對大學生活、學習或校園資源的好奇問題"
    ]

    task = random.choice(tasks)

    print("\n【校園任務】")
    print("你的任務是：", task)

    complete_task(player)


def complete_task(player):
    answer = input("是否完成任務？(y/n)：")

    if answer == "y":
        print("恭喜完成任務！")
        give_task_reward(player)

    else:
        print("任務未完成，沒有獎勵。")


def give_task_reward(player):
    credits = 1

    update_player_credits(player, credits)

    print("獲得學分：", credits)


# ==================================
# 7. 隨機事件模組
# ==================================
def trigger_random_event(player):
    events = [
        "早八奇蹟",
        "雨天突襲",
        "社團招募",
        "報告救援",
        "忘記帶學生證",
        "圖書館寶藏",
        "午餐折扣",
        "作業延期",
        "手機沒電",
        "老師加分",
        "臨時小考",
        "二手市集",
        "朋友請飲料",
        "影印資料",
        "社課參與",
         "搭錯公車",
        "圖書逾期",
        "收到獎學金",
         "同學分享筆記",
        "熬夜補作業",
        "校園市集",
         "分組合作順利",
        "忘記繳費",
        "參加講座",
         "臨時打工",
        "運動放鬆",
        "電腦當機",
         "校園導覽志工",
        "買錯教材",
        "期末順利通過",
    ]

    event = random.choice(events)

    print("\n【隨機事件】")
    print("發生事件：", event)

    handle_event(player, event)


def handle_event(player, event):
    
    #顯示玩家背包
    show_backpack(player)
    
    # 設定會扣除金錢或學分的負面事件

    negative_events = [

        "雨天突襲",

        "忘記帶學生證",

        "手機沒電",

        "臨時小考",

        "搭錯公車",

        "圖書逾期",

        "熬夜補作業",

        "忘記繳費",

        "電腦當機",

        "買錯教材"

    ]

    # 如果抽到負面事件

    if event in negative_events:

        if len(player["bag"]) > 0:

            answer = input("是否使用背包中的道具抵銷懲罰？(y/n)：")

            if answer == "y":

                show_backpack(player)

                choice = int(input("請輸入要使用的道具編號："))

                if 1 <= choice <= len(player["bag"]):

                    used_item = player["bag"].pop(choice - 1)

                    print("成功使用道具：", used_item)

                    print("本次事件懲罰已抵銷！")

                    print("道具已從背包移除。")

                    show_backpack(player)

                    return

                else:

                    print("道具編號錯誤，無法使用！")

            else:

                print("你選擇不使用道具，照常接受事件懲罰。")

        else:

            print("背包沒有道具，無法抵銷懲罰！")
    
    if event == "早八奇蹟":
        update_player_money(player, +50)
        print("獲得50元！")
    elif event == "雨天突襲":
        update_player_money(player, -30)
        print("忘記帶雨傘，只好買一把，支付30元！")
    elif event == "社團招募":
        update_player_credits(player, +1)
        print("你認識了新朋友，獲得1學分！")
    elif event == "報告救援":
        update_player_credits(player, +2)
        print("組員提供關鍵資料，報告更加完整，獲得2學分！")
    elif event == "忘記帶學生證":
        update_player_money(player, -50)
        print("你需要補辦臨時證件，支付50元！")
    elif event == "圖書館寶藏":
        update_player_credits(player, +1)
        print("找到很有幫助的參考資料，獲得1學分！")
    elif event == "午餐折扣":
        update_player_money(player, +30)
        print("餐廳推出學生優惠，獲得30元！")
    elif event == "作業延期":
        update_player_credits(player, +1)
        print("老師延長作業期限，你更能從容地安排時間，獲得1學分！")
    elif event == "手機沒電":
        update_player_money(player, -40)
        print("你急需充電設備，支付40元！")
    elif event == "老師加分":
        update_player_credits(player, +2)
        print("你在課堂中積極參與，獲得2學分！")
    elif event == "臨時小考":
        update_player_credits(player, -1)
        print("準備不過充分，扣除1學分！")
    elif event == "二手市集":
        update_player_money(player, +60)
        print("你成功賣出用不到的物品，獲得60元！")
    elif event == "朋友請飲料":
        update_player_money(player, +20)
        print("朋友請你喝飲料，省下開銷，獲得20元！")
    elif event == "影印資料":
        update_player_money(player, -20)
        print("課堂需要影印講義，支付20元！")
    elif event == "社課參與":
        update_player_credits(player, +1)
        print("你積極參與社團活動，獲得1學分！")
    elif event == "搭錯公車":
        update_player_money(player, -40)
        print("不小心搭錯車，多花了交通費，支付40元！")
    elif event == "圖書逾期":
        update_player_money(player, -30)
        print("忘記歸還圖書，支付30元罰款！")
    elif event == "收到獎學金":
        update_player_money(player, +100)
        print("你的努力獲得肯定，領取100獎學金！")
    elif event == "同學分享筆記":
        update_player_credits(player, +1)
        print("同學分享了完整筆記，幫助你理解課程，獲得1學分！")
    elif event == "熬夜補作業":
        update_player_credits(player, -1)
        print("熬夜影響學習狀態，扣除1學分！")
    elif event == "校園市集":
        update_player_money(player, +20)
        print("你買到便宜又實用的文具，獲得20元！")
    elif event == "分組合作順利":
        update_player_credits(player, +2)
        print("組員分工良好、互相配合，獲得2學分！")
    elif event == "忘記繳費":
        update_player_money(player, -50)
        print("因為忘記期限，支付50元手續費！")
    elif event == "參加講座":
        update_player_credits(player, +1)
        print("你參加校園講座並學到新知，獲得1學分！")
    elif event == "臨時打工":
        update_player_money(player, +80)
        print("你完成一份臨時工作，獲得80元！")
    elif event == "運動放鬆":
        update_player_credits(player, +1)
        print("你透過運動調整狀態，恢復活力，獲得1學分！")
    elif event == "電腦當機":
        update_player_money(player, -60)
        print("報告檔案需要修復，支付60元！")
    elif event == "校園導覽志工":
        update_player_money(player, +50)
        print("你協助新生熟悉校園，獲得50元感謝金！")
    elif event == "買錯教材":
        update_player_money(player, -30)
        print("發現買錯教材，只能轉賣處理，損失30元！")
    elif event == "期末順利通過":
        update_player_credits(player, +2)
        print("你的努力獲得成果，獲得2學分！")

    print("金錢：", player["money"])
    print("學分：", player["credits"])
    print("目前位置：", player["position"])

# ==================================
# 8. 回合控制模組
# ==================================

def player_turn(player, board):
    print("\n==============================")
    print(player["name"], "的回合")
    print("==============================")

    show_player_status(player)

    input("按Enter開始擲骰子...")

    steps = roll_dice()

    move_player(player, steps, board)

    check_tile(player, board)

    show_player_status(player)


def game_round(players, board, round_num):
    print("\n******** 第", round_num, "回合 ********")

    for player in players:
        player_turn(player, board)


def check_game_end(round_num):
    if round_num >= 300:
        return True

    return False


# ==================================
# 9. 遊戲結算模組
# ==================================

def calculate_ranking(players):
    ranking = sorted(
        players,
        key=lambda p: (p["credits"], p["money"]),
        reverse=True
    )

    return ranking


def show_final_results(players):
    print("\n================================")
    print("          遊戲結束")
    print("================================")

    ranking = calculate_ranking(players)

    for i, player in enumerate(ranking):
        print("\n第", i + 1, "名：", player["name"])
        print("學分：", player["credits"])
        print("剩餘金錢：", player["money"])

    print("\n恭喜", ranking[0]["name"], "獲得冠軍！")


# ==================================
# 主程式
# ==================================

def main():

    players, board = setup_game()

    round_num = 1

    while not check_game_end(round_num):

        game_round(players, board, round_num)

        round_num += 1

    show_final_results(players)


# 執行遊戲
main()
