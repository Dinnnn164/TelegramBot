import telebot
from telebot import types
import os
import random
from datetime import datetime

BOT_TOKEN = os.getenv('BOT_TOKEN', '8347772142:AAH-U46M-TCOwXhQj39ICUDjxwK2ZA7ndaU')
bot = telebot.TeleBot(BOT_TOKEN)

MACHINE_PARTS = {
    'Голка': {
        'image': 'images/golka.jpg',
        'description': '🪡 Голка – основний робочий елемент, що проколює тканину та проводить верхню нитку через неї. Від правильного вибору голки залежить якість шиття.',
        'tips': 'Завжди використовуйте гостру голку відповідного розміру для вашої тканини. Тупа голка може пошкодити матеріал.'
    },
    'Човниковий механізм': {
        'image': 'images/chovnykovyy_mekhanizm.jpg',
        'description': '🔄 Човниковий механізм – серце швейної машинки, що утворює стібок, переплітаючи верхню і нижню нитки. Забезпечує міцність з\'єднання.',
        'tips': 'Регулярно чистіть човниковий механізм від пилу та залишків ниток для безперебійної роботи.'
    },
    'Шпулька': {
        'image': 'images/shpulyka.jpg',
        'description': '🧵 Шпулька – невелика котушка, що містить нижню нитку та подає її в човниковий механізм для утворення стібка.',
        'tips': 'Намотуйте нитку на шпульку рівномірно, не перенаповнюйте її. Використовуйте якісні нитки.'
    },
    'Транспортир': {
        'image': 'images/transportir.jpg',
        'description': '⚙️ Транспортир (зубчаста рейка) – механізм, що переміщує тканину під голкою з заданою швидкістю та точністю.',
        'tips': 'Тримайте транспортир чистим. При шитті товстих тканин може знадобитися його регулювання.'
    },
    'Притискна лапка': {
        'image': 'images/prytyskna_lapka.jpg',
        'description': '👟 Притискна лапка – притискає тканину до транспортера, забезпечуючи рівномірне просування матеріалу.',
        'tips': 'Існують різні типи лапок для різних операцій. Вибирайте правильну лапку для кожного виду роботи.'
    },
    'Регулятор довжини стібка': {
        'image': 'images/regulyator_dovzhyny.jpg',
        'description': '📏 Регулятор довжини стібка – дозволяє встановити оптимальну довжину стібка залежно від типу тканини та виду шиття.',
        'tips': 'Для тонких тканин використовуйте короткі стібки (1.5-2мм), для товстих - довші (3-4мм).'
    },
    'Регулятор натягу': {
        'image': 'images/regulyator_natyagu.jpg',
        'description': '🎛️ Регулятор натягу верхньої нитки – контролює силу натягу нитки для отримання рівномірного та міцного стібка.',
        'tips': 'Правильний натяг - коли стібок виглядає однаково з обох сторін тканини. Регулюйте поступово.'
    },
    'Махове колесо': {
        'image': 'images/makhove_koleso.jpg',
        'description': '🎡 Махове колесо – дозволяє вручну керувати рухом голки, корисно для точного позиціонування та початку шиття.',
        'tips': 'Завжди обертайте махове колесо на себе. Це допоможе уникнути заплутування ниток.'
    },
    'Педаль': {
        'image': 'images/pedal.jpg',
        'description': '🦶 Педаль – ножний контролер швидкості машини, дозволяє плавно регулювати темп шиття.',
        'tips': 'Починайте шити повільно, поступово збільшуючи швидкість. Практикуйте контроль педалі.'
    }
}

INSTRUCTIONS = {
    'Підготовка до роботи': '''
🔧 **ПІДГОТОВКА ШВЕЙНОЇ МАШИНКИ:**

1️⃣ **Встановлення голки:**
    • Вимкніть машину
    • Підніміть голку у верхнє положення
    • Ослабте гвинт кріплення голки
    • Вставте нову голку плоскою стороною назад
    • Затягніть гвинт

2️⃣ **Заправка верхньої нитки:**
    • Встановіть котушку на стержень
    • Проведіть нитку через направляючі
    • Пропустіть через регулятор натягу
    • Заправте у вушко голки

3️⃣ **Підготовка шпульки:**
    • Намотайте нитку на шпульку
    • Вставте шпульку у човниковий механізм
    • Витягніть кінець нитки

4️⃣ **Перевірка:**
    • Перевірте натяг ниток
    • Зробіть пробний стібок
    • Відрегулюйте при необхідності
    ''',
    
    'Основи шиття': '''
✂️ **ОСНОВИ РОБОТИ НА ШВЕЙНІЙ МАШИНЦІ:**

🎯 **Перші кроки:**
    • Сядьте прямо, ноги на підлозі
    • Тримайте тканину двома руками
    • Не тягніть і не штовхайте тканину
    • Дозвольте транспортеру робити свою роботу

📐 **Техніка шиття:**
    • Починайте повільно
    • Тримайте постійну швидкість
    • Зупиняйтесь з голкою в тканині при поворотах
    • Використовуйте зворотний хід для закріплення

🔍 **Контроль якості:**
    • Перевіряйте натяг ниток
    • Слідкуйте за рівністю стібків
    • Регулярно чистіть машину
    • Змінюйте голки після 8-10 годин роботи
    ''',
    
    'Догляд за машинкою': '''
🧹 **ДОГЛЯД ЗА ШВЕЙНОЮ МАШИНКОЮ:**

🔧 **Щоденний догляд:**
    • Вимикайте машину після роботи
    • Накривайте чохлом від пилу
    • Прибирайте обрізки ниток
    • Перевіряйте стан голки

🧽 **Тижневий догляд:**
    • Чистіть човниковий механізм
    • Видаляйте пил м'якою щіткою
    • Перевіряйте натяг ременів
    • Змащуйте рухомі частини (за інструкцією)

🔍 **Місячний огляд:**
    • Перевіряйте всі гвинти та кріплення
    • Чистіть внутрішні механізми
    • Перевіряйте електричні з'єднання
    • При необхідності зверніться до майстра

⚠️ **Ознаки проблем:**
    • Нерівні стібки
    • Обрив ниток
    • Незвичайні звуки
    • Заїдання механізмів
    '''
}

TIPS = [
    "💡 Завжди робіть пробний стібок на зайвому шматку тканини перед початком роботи.",
    "🎯 Використовуйте правильну комбінацію голки та нитки для вашого типу тканини.",
    "📏 Для рівних швів використовуйте лінійку або спеціальні направляючі на машині.",
    "🔄 Регулярно змінюйте голки - тупа голка може зіпсувати тканину.",
    "🧵 Якісні нитки економлять час та нерви - не економте на них.",
    "⚡ Починайте шити на низькій швидкості, поступово збільшуючи темп.",
    "🎨 Експериментуйте з різними типами стібків на зразках тканини.",
    "📚 Ведіть журнал налаштувань для різних типів тканин.",
    "🔧 Тримайте робоче місце чистим та організованим.",
    "👥 Не соромтеся просити поради у досвідчених швачок!"
]

QUIZ_QUESTIONS = [
    {
        'question': 'Яка деталь швейної машини проколює тканину?',
        'options': ['Шпулька', 'Голка', 'Лапка', 'Транспортир'],
        'correct': 1,
        'explanation': 'Голка - це основний робочий елемент, що проколює тканину та проводить нитку.'
    },
    {
        'question': 'Що робить човниковий механізм?',
        'options': ['Переміщує тканину', 'Утворює стібок', 'Регулює натяг', 'Тримає голку'],
        'correct': 1,
        'explanation': 'Човниковий механізм переплітає верхню і нижню нитки, утворюючи міцний стібок.'
    },
    {
        'question': 'Для чого потрібен регулятор натягу?',
        'options': ['Змінювати швидкість', 'Контролювати натяг нитки', 'Переміщати тканину', 'Змінювати довжину стібка'],
        'correct': 1,
        'explanation': 'Регулятор натягу контролює силу натягу верхньої нитки для рівномірного стібка.'
    },
    {
        'question': 'Що таке шпулька?',
        'options': ['Деталь, що притискає тканину', 'Котушка з нижньою ниткою', 'Регулятор швидкості', 'Механізм переміщення'],
        'correct': 1,
        'explanation': 'Шпулька - це невелика котушка, що містить нижню нитку для утворення стібка.'
    },
    {
        'question': 'Як часто рекомендується змінювати голку?',
        'options': ['Кожні 2-3 години', 'Кожні 8-10 годин', 'Кожні 20 годин', 'Тільки коли зламається'],
        'correct': 1,
        'explanation': 'Голку рекомендується змінювати кожні 8-10 годин роботи для якісного шиття.'
    },
    {
        'question': 'Що робить транспортир (зубчаста рейка)?',
        'options': ['Регулює натяг нитки', 'Переміщує тканину', 'Тримає голку', 'Контролює швидкість'],
        'correct': 1,
        'explanation': 'Транспортир переміщує тканину під голкою з заданою швидкістю та точністю.'
    },
    {
        'question': 'Для чого використовується махове колесо?',
        'options': ['Регулювання швидкості', 'Ручне керування голкою', 'Зміна напрямку шиття', 'Включення/виключення'],
        'correct': 1,
        'explanation': 'Махове колесо дозволяє вручну керувати рухом голки для точного позиціонування.'
    },
    {
        'question': 'Як правильно обертати махове колесо?',
        'options': ['Від себе', 'На себе', 'В будь-який бік', 'Тільки за годинниковою стрілкою'],
        'correct': 1,
        'explanation': 'Махове колесо завжди обертають на себе, щоб уникнути заплутування ниток.'
    },
    {
        'question': 'Що робить притискна лапка?',
        'options': ['Регулює натяг', 'Притискає тканину до транспортера', 'Тримає голку', 'Контролює швидкість'],
        'correct': 1,
        'explanation': 'Притискна лапка притискає тканину до транспортера для рівномірного просування.'
    },
    {
        'question': 'Яка довжина стібка рекомендується для тонких тканин?',
        'options': ['3-4 мм', '1.5-2 мм', '5-6 мм', '0.5-1 мм'],
        'correct': 1,
        'explanation': 'Для тонких тканин використовують короткі стібки (1.5-2 мм), для товстих - довші.'
    },
    {
        'question': 'Що означає правильний натяг ниток?',
        'options': ['Нитки туго натягнуті', 'Стібок виглядає однаково з обох сторін', 'Верхня нитка слабка', 'Нижня нитка туга'],
        'correct': 1,
        'explanation': 'Правильний натяг - коли стібок виглядає однаково з обох сторін тканини.'
    },
    {
        'question': 'Як часто потрібно чистити човниковий механізм?',
        'options': ['Щомісяця', 'Щотижня', 'Щодня', 'Кожні 2-3 дні'],
        'correct': 1,
        'explanation': 'Човниковий механізм рекомендується чистити щотижня для безперебійної роботи.'
    },
    {
        'question': 'Що робити, якщо нитка часто рветься?',
        'options': ['Збільшити швидкість', 'Перевірити голку та натяг', 'Зменшити тиск лапки', 'Змінити напрямок шиття'],
        'correct': 1,
        'explanation': 'При частому обриві нитки перевірте стан голки та регулювання натягу.'
    },
    {
        'question': 'Для чого використовується зворотний хід?',
        'options': ['Пришвидшити шиття', 'Закріпити початок і кінець шва', 'Змінити напрямок', 'Вирівняти тканину'],
        'correct': 1,
        'explanation': 'Зворотний хід використовують для закріплення початку та кінця шва.'
    },
    {
        'question': 'Як правильно розташовувати руки під час шиття?',
        'options': ['Тягнути тканину', 'Тримати тканину двома руками', 'Штовхати тканину', 'Не чіпати тканину'],
        'correct': 1,
        'explanation': 'Тримайте тканину двома руками, але не тягніть і не штовхайте її - дозвольте транспортеру робити свою роботу.'
    }
]

user_states = {}

def create_main_menu():
    """Створює головне меню бота"""
    markup = types.InlineKeyboardMarkup(row_width=2)
    
    parts_btn = types.InlineKeyboardButton('🔧 Деталі машинки', callback_data='parts_menu')
    instructions_btn = types.InlineKeyboardButton('📖 Інструкції', callback_data='instructions_menu')
    tips_btn = types.InlineKeyboardButton('💡 Поради', callback_data='random_tip')
    quiz_btn = types.InlineKeyboardButton('🧠 Тест знань', callback_data='start_quiz')
    help_btn = types.InlineKeyboardButton('❓ Допомога', callback_data='help')
    
    markup.add(parts_btn, instructions_btn)
    markup.add(tips_btn, quiz_btn)
    markup.add(help_btn)
    
    return markup

def create_parts_menu():
    """Створює меню з деталями машинки"""
    markup = types.InlineKeyboardMarkup(row_width=2)
    buttons = [types.InlineKeyboardButton(text=part, callback_data=f'part_{part}') 
               for part in MACHINE_PARTS.keys()]
    markup.add(*buttons)
    
    back_btn = types.InlineKeyboardButton('⬅️ Головне меню', callback_data='main_menu')
    markup.add(back_btn)
    
    return markup

def create_instructions_menu():
    """Створює меню з інструкціями"""
    markup = types.InlineKeyboardMarkup(row_width=1)
    
    for instruction_key in INSTRUCTIONS.keys():
        btn = types.InlineKeyboardButton(instruction_key, callback_data=f'instruction_{instruction_key}')
        markup.add(btn)
    
    back_btn = types.InlineKeyboardButton('⬅️ Головне меню', callback_data='main_menu')
    markup.add(back_btn)
    
    return markup

def create_back_menu(target='main_menu'):
    """Створює меню з кнопкою повернення"""
    markup = types.InlineKeyboardMarkup()
    if target == 'parts_menu':
        back_btn = types.InlineKeyboardButton('⬅️ Назад до деталей', callback_data='parts_menu')
    else:
        back_btn = types.InlineKeyboardButton('⬅️ Головне меню', callback_data='main_menu')
    markup.add(back_btn)
    return markup

@bot.message_handler(commands=['start'])
def start_message(message):
    """Обробник команди /start"""
    welcome_text = """
🎉 **Вітаю у навчальному боті "Швейна машинка"!**

Цей бот допоможе вам:
🔧 Вивчити будову швейної машинки
📖 Отримати інструкції по роботі
💡 Дізнатися корисні поради
🧠 Перевірити свої знання

Відвідайте наш сайт та перегляньте моделі: https://hackneedle.netlify.app/

Оберіть розділ для початку навчання:
    """
    
    bot.send_message(message.chat.id, welcome_text, 
                     reply_markup=create_main_menu(), 
                     parse_mode='Markdown')

@bot.message_handler(commands=['help'])
def help_message(message):
    """Обробник команди /help"""
    help_text = """
❓ **ДОПОМОГА**

**Доступні команди:**
/start - Запустити бота
/help - Показати цю довідку

**Як користуватися:**
1. Натисніть на кнопку у меню
2. Читайте інформацію
3. Використовуйте кнопки для навігації

**Розділи:**
🔧 **Деталі машинки** - Вивчення будови
📖 **Інструкції** - Покрокові керівництва 
💡 **Поради** - Корисні рекомендації
🧠 **Тест знаний** - Перевірка засвоєного

**Підтримка:** @diannchk
    """
    
    bot.send_message(message.chat.id, help_text, 
                     reply_markup=create_back_menu(),
                     parse_mode='Markdown')

@bot.callback_query_handler(func=lambda call: True)
def callback_inline(call):
    """Обробник всіх callback запитів"""
    try:
        if not call.message:
            return
            
        user_id = call.from_user.id
        data = call.data
        
        if data == 'main_menu':
            try:
                bot.delete_message(call.message.chat.id, call.message.message_id)
            except:
                pass
            bot.send_message(
                call.message.chat.id,
                "🏠 **Головне меню**\n\nОберіть розділ для навчання:",
                reply_markup=create_main_menu(),
                parse_mode='Markdown'
            )
        
        elif data == 'parts_menu':
            try:
                bot.delete_message(call.message.chat.id, call.message.message_id)
            except:
                pass
            bot.send_message(
                call.message.chat.id,
                "🔧 **Деталі швейної машинки**\n\nОберіть деталь для вивчення:",
                reply_markup=create_parts_menu(),
                parse_mode='Markdown'
            )
        
        elif data.startswith('part_'):
            part_name = data[5:] 
            part_info = MACHINE_PARTS.get(part_name)
            
            if part_info:
                full_description = f"**{part_name}**\n\n{part_info['description']}\n\n💡 **Порада:** {part_info['tips']}"
                
                try:
                    with open(part_info['image'], 'rb') as photo:
                        try:
                            bot.delete_message(call.message.chat.id, call.message.message_id)
                        except:
                            pass
                        bot.send_photo(
                            call.message.chat.id, 
                            photo, 
                            caption=full_description,
                            reply_markup=create_back_menu('parts_menu'),
                            parse_mode='Markdown'
                        )
                except FileNotFoundError:
                    try:
                        bot.delete_message(call.message.chat.id, call.message.message_id)
                    except:
                        pass
                    bot.send_message(
                        call.message.chat.id, 
                        full_description + "\n\n📷 На жаль, картинка для цієї деталі тимчасово недоступна.",
                        reply_markup=create_back_menu('parts_menu'),
                        parse_mode='Markdown'
                    )
        
        elif data == 'instructions_menu':
            bot.edit_message_text(
                "📖 **Інструкції по роботі**\n\nОберіть розділ:",
                call.message.chat.id,
                call.message.message_id,
                reply_markup=create_instructions_menu(),
                parse_mode='Markdown'
            )
        
        elif data.startswith('instruction_'):
            instruction_key = data[12:] 
            instruction_text = INSTRUCTIONS.get(instruction_key)
            
            if instruction_text:
                bot.edit_message_text(
                    instruction_text,
                    call.message.chat.id,
                    call.message.message_id,
                    reply_markup=create_back_menu(),
                    parse_mode='Markdown'
                )
        
        elif data == 'random_tip':
            tip = random.choice(TIPS)
            bot.edit_message_text(
                f"💡 **Порада дня**\n\n{tip}",
                call.message.chat.id,
                call.message.message_id,
                reply_markup=create_back_menu(),
                parse_mode='Markdown'
            )
        
        elif data == 'start_quiz':
            user_states[user_id] = {
                'quiz_active': True,
                'current_question': 0,
                'correct_answers': 0,
                'questions': random.sample(QUIZ_QUESTIONS, min(5, len(QUIZ_QUESTIONS)))
            }
            try:
                bot.delete_message(call.message.chat.id, call.message.message_id)
            except:
                pass
            show_quiz_question(call.message.chat.id, None, user_id)
        
        elif data.startswith('quiz_answer_'):
            answer_index = int(data[12:])
            handle_quiz_answer(call.message.chat.id, call.message.message_id, user_id, answer_index)
        
        elif data == 'next_question':
            try:
                bot.delete_message(call.message.chat.id, call.message.message_id)
            except:
                pass
            show_quiz_question(call.message.chat.id, None, user_id)
        
        elif data == 'show_results':
            try:
                bot.delete_message(call.message.chat.id, call.message.message_id)
            except:
                pass
            show_quiz_results(call.message.chat.id, None, user_id)
        
        elif data == 'help':
            help_text = """
❓ **ШВИДКА ДОПОМОГА**

**Проблеми з машинкою:**
• Нитка рветься → Перевірте натяг та голку
• Нерівні стібки → Відрегулюйте натяг ниток
• Машинка не шиє → Перевірте заправку ниток

**Навігація ботом:**
• Використовуйте кнопки меню
• Кнопка "Головне меню" завжди поверне на початок
• Команда /start перезапустить бота

**Потрібна додаткова допомога?**
Напишіть @diannchk
            """
            
            bot.edit_message_text(
                help_text,
                call.message.chat.id,
                call.message.message_id,
                reply_markup=create_back_menu(),
                parse_mode='Markdown'
            )
        
        bot.answer_callback_query(call.id)
        
    except Exception as e:
        print(f"Помилка в callback_inline: {e}")
        bot.answer_callback_query(call.id, "Виникла помилка. Спробуйте ще раз.")
        bot.send_message(call.message.chat.id, 
                         "😞 Вибачте, сталася технічна помилка. Спробуйте /start",
                         reply_markup=create_back_menu())
        
def show_quiz_question(chat_id, message_id, user_id):
    """Показує питання тесту"""
    user_state = user_states.get(user_id)
    if not user_state or not user_state.get('quiz_active'):
        bot.send_message(chat_id, "Тест завершено або не розпочато.", reply_markup=create_main_menu())
        return
    
    current_q = user_state['current_question']
    questions = user_state['questions']
    
    if current_q >= len(questions):
        show_quiz_results(chat_id, message_id, user_id)
        return
    
    question_data = questions[current_q]
    
    markup = types.InlineKeyboardMarkup(row_width=1)
    for i, option in enumerate(question_data['options']):
        btn = types.InlineKeyboardButton(f"{i+1}. {option}", callback_data=f'quiz_answer_{i}')
        markup.add(btn)
    
    question_text = f"🧠 **Тест знань** (Питання {current_q + 1}/{len(questions)})\n\n❓ {question_data['question']}"
    
    if message_id:
        bot.edit_message_text(
            question_text,
            chat_id,
            message_id,
            reply_markup=markup,
            parse_mode='Markdown'
        )
    else:
        bot.send_message(chat_id, question_text, reply_markup=markup, parse_mode='Markdown')

def handle_quiz_answer(chat_id, message_id, user_id, answer_index):
    """Обробляє відповідь на питання тесту"""
    user_state = user_states.get(user_id)
    if not user_state or not user_state.get('quiz_active'):
        return
    
    current_q = user_state['current_question']
    questions = user_state['questions']
    question_data = questions[current_q]
    
    is_correct = answer_index == question_data['correct']
    if is_correct:
        user_state['correct_answers'] += 1
    
    result_text = f"{' Правильно!' if is_correct else ' Неправильно'}\n\n💡 **Пояснення:** {question_data['explanation']}"
    
    markup = types.InlineKeyboardMarkup()
    if current_q + 1 < len(questions):
        next_btn = types.InlineKeyboardButton('➡️ Наступне питання', callback_data='next_question')
        markup.add(next_btn)
    else:
        results_btn = types.InlineKeyboardButton('🏆 Показати результати', callback_data='show_results')
        markup.add(results_btn)
    
    try:
        bot.delete_message(chat_id, message_id)
    except:
        pass
    
    bot.send_message(chat_id, result_text, reply_markup=markup, parse_mode='Markdown')
    
    user_state['current_question'] += 1

def show_quiz_results(chat_id, message_id, user_id):
    """Показує результати тесту"""
    user_state = user_states.get(user_id)
    if not user_state:
        return
    
    correct = user_state['correct_answers']
    total = len(user_state['questions'])
    percentage = (correct / total) * 100 if total > 0 else 0
    
    if percentage >= 80:
        grade = "Відмінно! 🌟"
        comment = "Ви чудово знаєте швейну машинку!"
    elif percentage >= 60:
        grade = "Добре! 👍"
        comment = "Непогані знання, але є що покращити."
    else:
        grade = "Потрібно підтягнути знання 📚"
        comment = "Рекомендую повторити матеріал."
    
    result_text = f"""
🏆 **РЕЗУЛЬТАТИ ТЕСТУ**

Правильних відповідей: {correct} з {total}
Відсоток: {percentage:.0f}%

Оцінка: {grade}
{comment}

Дата: {datetime.now().strftime('%d.%m.%Y %H:%M')}
   """
    
    
    user_states[user_id] = {'quiz_active': False}
    
    if message_id:
        bot.edit_message_text(
            result_text,
            chat_id,
            message_id,
            reply_markup=create_back_menu(),
            parse_mode='Markdown'
        )
    else:
        bot.send_message(chat_id, result_text, reply_markup=create_back_menu(), parse_mode='Markdown')

@bot.message_handler(func=lambda message: True)
def handle_text_messages(message):
    """Обробник текстових повідомлень"""
    response_text = """
🤖 Я розумію тільки команди та кнопки меню.

Використовуйте:
• /start - для початку роботи
• /help - для отримання допомоги
• Кнопки в меню для навігації

Натисніть /start щоб почати! 👇
    """
    
    bot.send_message(message.chat.id, response_text, reply_markup=create_back_menu())

@bot.message_handler(content_types=['photo', 'document', 'audio', 'video', 'voice', 'location', 'contact', 'sticker'])
def handle_other_content(message):
    """Обробник інших типів контенту"""
    bot.send_message(
        message.chat.id,
        "🤖 Я можу працювати тільки з командами та кнопками меню.\n"
        "Натисніть /start, щоб почати навчання! 👇",
        reply_markup=create_back_menu()
    )

if __name__ == "__main__":
    bot.remove_webhook()
    print("Бот запущений і працює...")
    bot.polling(none_stop=True)