import tkinter as tk
import random 
# Настройки игры
WIDTH=800
HEIGHT=600
DIRECTIONS=["Right","Left","Up","Down"]
SIZE=10
DELAY=200
# Главное окно
root=tk.Tk()
root.title("Змейка")
# Загрузка изображения
image=tk.PhotoImage(file="snake.png")
root.resizable(False,False)
root.iconphoto(False,image)
# Фрейм для счёта
score_frame=tk.Frame(root,bg="black",height=20,borderwidth=2,relief="ridge")
score_frame.pack(fill="x")
# Метка со счётом
label_score=tk.Label(score_frame,text="Счёт: 0",bg="blue",font=("Arial",12))
label_score.pack(side="left",anchor="ne",padx=5, pady=5)
#  Игровое поле
canvas=tk.Canvas(root,width=WIDTH,height=HEIGHT-20,bg="black",highlightthickness=0)
canvas.pack()
# Змейка

direction="Right"
score=0
game_over=False
# Создание змейки
def create_snake():
     while True:
        head_x=random.randint(10,((WIDTH//SIZE)-20))*SIZE
        head_y=random.randint(10,((HEIGHT-20)//SIZE)-10)*SIZE
        return [(head_x,head_y),(head_x-SIZE,head_y),(head_x-2*SIZE,head_y)]
        
snake=create_snake()
# Создание еды
def create_food():
    while True:
        x=random.randint(0,((WIDTH//SIZE)-1))*SIZE
        y=random.randint(0,((HEIGHT-20)//SIZE)-1)*SIZE
        if (x,y) not in snake:
            return (x,y)
# Рисование еды
def draw_food():
    canvas.create_rectangle(food[0],food[1],food[0]+SIZE,food[1]+SIZE,fill="red")
food=create_food()
# Рисование змейки
def draw_snake():
    for segment in snake:
        canvas.create_rectangle(segment[0],segment[1],segment[0]+SIZE,segment[1]+SIZE,fill="pink")
# Нажатие клавиши
def key_press(event):
    global direction
    key=event.keysym
    if key in DIRECTIONS:
        if (key=="Right" and direction !="Left" or
            key=="Left"and direction !="Right" or
            key=="Up" and direction !="Down" or
            key=="Down" and direction !="Up"):
            direction=key
root.bind("<KeyPress>",key_press)
# Движение змейки
def move_snake():
    head_x,head_y=snake[0]
    if direction=="Up":
        new_head=(head_x,head_y-SIZE)
    if direction=="Down":
        new_head=(head_x,head_y+SIZE)
    if direction=="Right":
        new_head=(head_x+SIZE,head_y)
    if direction=="Left":
        new_head=(head_x-SIZE,head_y)  
    snake.insert(0,new_head)
    if  not  check_food(): 
        snake.pop()  
# Поедание еды
def check_food():
    global score,food
    if snake[0]==food:
        score+=1
        change_score()
        food=create_food()
        return True
    return False
# Изменение счёта
def change_score():
    label_score.config(text=f"Счёт: {score}")
# Конец игры
def end_game():
    global game_over
    if snake[0][0]>=WIDTH or snake[0][0]<0 or snake[0][1]==HEIGHT-20 or snake[0][1]<0 or snake[0] in snake[1:]:
        game_over=True
        
        canvas.delete("all")
        canvas.create_text(WIDTH//2, HEIGHT//2, text=f"Игра окончена, ваш счёт: {score}", fill="red", font=("Arial", 24))
        button_new_game=tk.Button(root,text="Новая игра",bg="green",font=("Arial", 12),command=restart_game)
        canvas.create_window(WIDTH//2,HEIGHT//2+50,window=button_new_game)



        return False
    return True
# Новая игра
def restart_game():
    global direction,food,score,snake,game_over
    game_over=False
    food=create_food()
    snake=create_snake()
    score=0
    change_score()
    game_loop()
    
# Игровой цикл
def game_loop():
    if game_over:     
        return
    global snake,score,food
    canvas.delete("all")
    draw_snake()
    draw_food()   
    move_snake()
    end_game()
    root.after(DELAY,game_loop)
# Старт
draw_snake()
draw_food()
move_snake()

root.after(DELAY,game_loop)
tk.mainloop()
