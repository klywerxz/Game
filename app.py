from flask import Flask, render_template, request
import random

app = Flask(__name__)


choice = ['камень', 'ножницы', 'бумага']
def get_computer_choice():
   return random.choice(choice)

def determain_winner(user, computer):
    if user == computer:
        return("Ничья!")
    elif(
        (user == 'камень' and computer == 'ножницы') or
        (user == 'ножницы' and computer == 'бумага') or
        (user == 'бумага' and computer == 'камень')
    ):
        return("Вы выйграли!")
    else:
        return("Выйграл компьютер!")
    
@app.route('/',  methods=['GET', 'POST'])
def index():
    result= None
    user_choice = None
    computer_choice = None

    if request.method == 'POST':
        user_choice = request.form.get('choice')
    if user_choice in choice:
        computer_choice = get_computer_choice()
        result = determain_winner(user_choice, computer_choice)
    else:
        result = "Некорректный выбор."
    
    return render_template('index.html', result = result, user_choise = user_choice, computer_choice = computer_choice)
    
if __name__ == '__main__':
    app.run(debug=True)
