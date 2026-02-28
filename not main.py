import random
from colorama import init,Fore
init(autoreset=True)

def show(board):
  c=lambda x:Fore.RED + x if x=="X" else Fore.BLUE + x if x=="O" else Fore.YELLOW+x
  print()
  for i in range(0,9,3):
    print(f"{c(board[i])} | {c(board[i+1])} | {c(board[i+2])} ")
    if i <6:
      print(Fore.CYAN+"--+--+--")
  print()
def win(b,s):
  w=[
    (0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)
  ]
  return any(b[a]==b[b1]==b[c] for a,b1,c in w)
def move(board,symbol):
  while True:
    try:
      m=int(input("move(1,9):"))
      if 1<=m<=9 and board[m-1].isdigit():
        board[m-1]=symbol
        break
    except:
      pass
    print("invalid move")
def ai(board,ai_s,p_s):
  for s in [ai_s,p_s]:
    for i in range(9):
      if board [i].isdigit():
        t=board.copy()
        t[i]=s 
        if win(t,s):
          board[i]=ai_s
          return
  board[random.choice([i for i in range(9) if board[i].isdigit()])]=ai_s
def game():
    name=input("Name: ")
    while True:
        b=[str(i) for i in range(1,10)]
        p=input("X or O? ").upper()
        a='O' if p=='X' else 'X'
        turn='P'
        while True:
            show(b)
            if turn=='P':
                move(b,p)
                if win(b,p): print(name,"wins!"); break
                turn='A'
            else:
                ai(b,a,p)
                if win(b,a): print("AI wins!"); break
                turn='P'
            if all(not x.isdigit() for x in b):
                print("Tie!"); break
        if input("Play again? ").lower()!="yes":
                break
game()