from flask import Flask, render_template, redirect, url_for

app = Flask(__name__)
history = {}
@app.route('/')
def index():
    global history
    step = 0
    return render_template('index.html', step=step)
@app.route("/<int:step>:<int:choice>")
def quest(step, choice):
    global history
    message = ''
    if step == 0:
        message = ('Перед тобой две дороги. Налево пойдёшь - золото найдёшь,'
                   ' направо пойдёшь - коня потеряешь. Идём налево?')
    elif step == 1:
        if choice == 1:
            message = ('Ты нашёл золотую монету.'
                     'Видимо остальные кто-то успел стащить.'
                     'Идём в погоню?')
        elif choice == 0:
            message = ('Хорошо, что ты без коня.'
                       'Зато здесь один пасётся, так что теперь ты на коне.'
                       'Начинаем заново?')
        history['1'] = choice
    elif step == 2:
        if history['1'] == 0:
            if choice == 1:
                return redirect(url_for('index'))
            elif choice == 0:
                return redirect(url_for('quest', step=1, choice=0))
        elif history['1'] == 1:
            if choice == 1:
                message = ('Три дня и три ночи ты неустанно шёл по следам.'
                           'Утром, изнемогая от жажды, ты пришёл на болота к Бабе-Яге.'
                           'Она тебя отпоила, откормила и выдала за тебя Василису Прекрасную.'
                           'Наконец она поделилась награбленным, так что ты теперь соучастник'
                           'сказочной мафии. Начинаем заново?')
            elif choice == 0:
                message = ('Уходя за горизонт ты наткнулся на деревню гномов.'
                           'Глядя на монетку, которую ты подкидывал, они решили, что это ты'
                           'похититель. Теперь тебя ждёт каторга на золотых рудниках, зато будешь'
                           'жить в золоте в буквальном смысле. Начинаем заново?')
        history['2'] = choice
    elif step == 3:
        if choice == 0 and history['2'] == 0:
            return redirect(url_for('quest', step=2, choice=0))
        elif choice == 0 and history['2'] == 1:
            return redirect(url_for('quest', step=2, choice=1))
        else:
            return redirect(url_for('index'))
    step += 1
    return render_template('quest.html',
                           message=message,
                           step=step)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)