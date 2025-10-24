import ipywidgets as widgets
from IPython.display import display, clear_output

# Boshlang'ich sozlamalar
board = [" "] * 9
current_player = "X"
game_over = False

# Tugmalar yaratamiz (3x3 panjara)
buttons = [widgets.Button(description=" ", layout=widgets.Layout(width="80px", height="80px")) for _ in range(9)]

# Natijani chiqarish uchun label
status = widgets.Label(value=f"Navbat: {current_player}")

# Qayta o‘ynash tugmasi
reset_button = widgets.Button(description="🔁 Qayta o‘ynash", button_style='info')

# G‘olibni tekshirish funksiyasi
def check_winner():
    win_conditions = [
        (0,1,2), (3,4,5), (6,7,8), # gorizontal
        (0,3,6), (1,4,7), (2,5,8), # vertikal
        (0,4,8), (2,4,6)           # diagonal
    ]
    for a,b,c in win_conditions:
        if board[a] == board[b] == board[c] != " ":
            return board[a]
    if " " not in board:
        return "draw"
    return None

# Tugma bosilganda bajariladigan funksiya
def on_click(b):
    global current_player, game_over
    if game_over:
        return

    i = buttons.index(b)
    if board[i] == " ":
        board[i] = current_player
        b.description = current_player
        b.button_style = 'success' if current_player == "X" else 'danger'

        winner = check_winner()
        if winner:
            game_over = True
            if winner == "draw":
                status.value = "🤝 Durang!"
            else:
                status.value = f"🏆 G‘olib: {winner}!"
            return

        # O‘yinchini almashtiramiz
        current_player = "O" if current_player == "X" else "X"
        status.value = f"Navbat: {current_player}"

# Har bir tugmaga click qo‘shamiz
for b in buttons:
    b.on_click(on_click)

# Qayta o‘ynash funksiyasi
def reset_game(b):
    global board, current_player, game_over
    board = [" "] * 9
    game_over = False
    current_player = "X"
    status.value = f"Navbat: {current_player}"
    for btn in buttons:
        btn.description = " "
        btn.button_style = ""

reset_button.on_click(reset_game)

# 3x3 tartibda ko‘rsatish
grid = widgets.GridBox(buttons, layout=widgets.Layout(
    grid_template_columns="repeat(3, 80px)",
    grid_gap="8px 8px",
    margin="10px"
))

# Hammasini chiqarish
display(status, grid, reset_button)

import ipywidgets as widgets
from IPython.display import display
import random
import time

# Boshlang'ich o'zgaruvchilar
board = [" "] * 9
game_over = False
player_symbol = "X"
ai_symbol = "O"

# Tugmalar
buttons = [widgets.Button(description=" ", layout=widgets.Layout(width="80px", height="80px")) for _ in range(9)]
status = widgets.Label(value="Siz boshlaysiz! (X)")
reset_button = widgets.Button(description="🔁 Qayta o‘ynash", button_style="info")

# G‘olibni tekshirish funksiyasi
def check_winner(b):
    win_conditions = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    for a,b,c in win_conditions:
        if board[a] == board[b] == board[c] != " ":
            return board[a]
    if " " not in board:
        return "draw"
    return None

# Kompyuter yurishi (oddiy AI strategiya)
def ai_move():
    global board, game_over
    if game_over:
        return

    # 1️⃣ Kompyuter g‘alaba topoladimi?
    for i in range(9):
        if board[i] == " ":
            board[i] = ai_symbol
            if check_winner(board) == ai_symbol:
                make_move(i, ai_symbol)
                return
            board[i] = " "

    # 2️⃣ O‘yinchi g‘alaba topishiga to‘sqinlik qilish
    for i in range(9):
        if board[i] == " ":
            board[i] = player_symbol
            if check_winner(board) == player_symbol:
                board[i] = ai_symbol
                make_move(i, ai_symbol)
                return
            board[i] = " "

    # 3️⃣ Markazni olish
    if board[4] == " ":
        make_move(4, ai_symbol)
        return

    # 4️⃣ Burchaklardan birini olish
    corners = [i for i in [0,2,6,8] if board[i] == " "]
    if corners:
        make_move(random.choice(corners), ai_symbol)
        return

    # 5️⃣ Yon joyni olish
    sides = [i for i in [1,3,5,7] if board[i] == " "]
    if sides:
        make_move(random.choice(sides), ai_symbol)
        return

# Harakat qilish funksiyasi
def make_move(index, symbol):
    global game_over
    board[index] = symbol
    buttons[index].description = symbol
    buttons[index].button_style = 'success' if symbol == "X" else 'danger'

    winner = check_winner(board)
    if winner:
        game_over = True
        if winner == "draw":
            status.value = "🤝 Durang!"
        elif winner == player_symbol:
            status.value = "🏆 Siz g‘olibsiz!"
        else:
            status.value = "💻 Kompyuter yutdi!"
        return True
    return False

# Tugma bosilganda bajariladigan funksiya
def on_click(b):
    global game_over
    if game_over:
        return

    i = buttons.index(b)
    if board[i] == " ":
        make_move(i, player_symbol)
        if not game_over:
            status.value = "💻 Kompyuter o‘ylayapti..."
            # AI harakati kechiktiriladi
            time.sleep(0.5)
            ai_move()
            if not game_over:
                status.value = "Sizning navbatingiz!"

# Qayta o‘ynash funksiyasi
def reset_game(b):
    global board, game_over
    board = [" "] * 9
    game_over = False
    status.value = "Siz boshlaysiz! (X)"
    for btn in buttons:
        btn.description = " "
        btn.button_style = ""

# Har bir tugmaga hodisa qo‘shish
for b in buttons:
    b.on_click(on_click)

reset_button.on_click(reset_game)

# Joylashuv (3x3 panjara)
grid = widgets.GridBox(
    buttons,
    layout=widgets.Layout(
        grid_template_columns="repeat(3, 80px)",
        grid_gap="8px 8px",
        margin="10px"
    )
)

# Ko‘rsatish
display(status, grid, reset_button)
