import telebot as tg  # 'School, University, Enterprise' model SUEmodel
from telebot import types  # https://t.me/SUEmodel_bot
from config import BOT_TOKEN, ADMIN_IDS
from role import set_admins

bot = tg.TeleBot(BOT_TOKEN)
set_admins(ADMIN_IDS)

global step
# Структура: {user_id: {'step': int, 'answers': list}}
user_data = {}

questions = [
    "Вопрос 1: Какая работа точно НЕ для вас?",
    "Вопрос 2: Вы с друзьями организуете мероприятие и хотите на нём заработать. Какие задачи возьмёте на себя?",
    "Вопрос 3: Какая карьерная траектория вас больше привлекает?",
    "Вопрос 4: К чему вы проявляли способности в школе?",
    "Вопрос 5: Какой способ вы выберете, чтобы выучить новую тему для важного экзамена?",
    "Вопрос 6: Представьте, что в мире осталось 2 типа работы. Что выберете?",
    "Вопрос 7: Вы работаете над важным проектом. С коллегой возникли разногласия: вы уверены в своём решении, он — в своём. Руководитель просит найти компромисс. Как поступите?",
    "Вопрос 8: Вы — доброволец для колонизации новой планеты. Вас распределяют в одну из 5 команд. Куда бы вы пошли?",
    "Вопрос 9: Как чаще всего вы получаете информацию?",
    "Вопрос 10: Какой ритм работы вам ближе?"
]

options = [
    ['Работа с людьми, улаживание конфликтов и тому подобное',
     'Работа, требующая внимательности и сосредоточенности',
     'Работа в условиях высокой конкуренции, когда нужно доказывать, что ты лучший из многих',
     'Работа в условиях стресса и неопределённости',
     'Нет подходящего ответа'],
    ['Планирование расходов и прибыли, разработка бюджета',
     'Разработка визуальной концепции мероприятия, дизайн помещения',
     'Поиск и закупка всего необходимого для мероприятия',
     'Организация рекламы, продвижение в соцсетях',
     'Разработка креативной концепции, постановка шоу',
     'Техническая часть (планирование оборудования для звука, света)',
     'Координация всех служб, общее управление и контроль',
     'Музыкальное оформление мероприятия'],
    ['Вырасти из специалиста в руководителя высокого уровня',
     'Стать высококлассным специалистом, экспертом в своей области',
     'Набраться опыта и начать своё дело, работать на себя'],
    ['К рисованию, прикладному творчеству',
     'К музыке, пению', 'К биологии и/или химии',
     'К точным наукам (математика, физика, информатика)',
     'К гуманитарным наукам (языки, литература, история, обществознание)'],
    ['Послушать лекцию и объяснение преподавателя, вникнуть в суть',
     'Найти или сделать схемы и иллюстрации, чтобы визуально закрепить материал',
     'Проанализировать и структурировать информацию, чтобы запомнить логику и взаимосвязи'],
    ['Стабильная и востребованная, но с рутинными задачами',
     'Творческая и яркая, но с высокой конкуренцией'],
    ['Настаиваю на своём: уверен в правоте и готов подробно объяснить свою позицию',
     'Попытаюсь договориться, но с надеждой на свой вариант: готов рассмотреть идею коллеги, если это важно для команды',
     'Буду искать компромисс: обсудим оба подхода и выберем лучшее решение для всех'],
    ['Инноваторы — разрабатываем технологии, системы жизнеобеспечения и новые энергетические решения',
     'Творцы — создаём искусство, проектируем общественные пространства и формируем культуру колонии',
     'Стратеги — строим правила, управляем ресурсами и выстраиваем эффективную систему жизни',
     'Исследователи — изучаем планету, исследуем ресурсы, преодолеваем экстремальные условия',
     'Дипломаты — налаживаем отношения внутри колонии и устанавливаем контакт с возможными формами жизни'],
    ['Читаю книги, статьи, треды', 'Слушаю аудиокниги и подкасты', 'Смотрю видео'],
    ['Люблю полностью погружаться в одну задачу', 'Предпочитаю переключаться между разными делами',
     'Комфортно работаю над несколькими задачами одновременно']
]


def show_main_menu(user_id):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton('🆘 Какую профессию мне лучше выбрать?')
    btn2 = types.KeyboardButton('👫 Кто авторы?')
    # btn3 = types.KeyboardButton('❓ FAQ')
    # btn4 = types.KeyboardButton('🏅 Мои результаты')
    markup.add(btn1, btn2)
    bot.send_message(user_id, '❓ Задайте интересующий вас вопрос', reply_markup=markup)


def run_test_step(user_id, answer_text=None):
    if user_id not in user_data:
        user_data[user_id] = {'step': 0, 'answers': []}
        step = 0
        bot.send_message(user_id,
                         '👍 Для этого я могу предложить тебе небольшой тест, это займет примерно 8 минут.\n'
                         '🚫 Если захочешь прекратить, напиши: "Прекратить".')
    else:
        step = user_data[user_id]['step']
        if answer_text in options[user_data[user_id]['step']]:
            user_data[user_id]['answers'].append(answer_text)
            step += 1
            user_data[user_id]['step'] = step
        else:
            bot.send_message(user_id, '❌ Выберете один из предложенных ответов')

    if step >= len(questions):
        # Тест окончен
        answers = user_data[user_id]['answers']
        bot.send_message(user_id, f"✅ Тест завершён! Ваши ответы: {answers}")

        del user_data[user_id]
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        btn_back = types.KeyboardButton('↪️ Вернуться в главное меню')
        markup.add(btn_back)
        bot.send_message(user_id, "Выберите действие:", reply_markup=markup)
        return

    question_text = f"Вопрос {step + 1}/{len(questions)}\n{questions[step]}"
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    for opt in options[step]:
        markup.add(types.KeyboardButton(opt))
    bot.send_message(user_id, question_text, reply_markup=markup)


@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("👋 Поздороваться")
    markup.add(btn1)
    bot.send_message(message.from_user.id, "👋 Привет! Я твой бот-помощник!", reply_markup=markup)


@bot.message_handler(commands=['menu'])
def return_menu(message):
    user_id = message.from_user.id
    if user_id in user_data:
        del user_data[user_id]

    show_main_menu(user_id)


@bot.message_handler(content_types=['text'])
def handle_text(message):
    user_id = message.from_user.id
    text = message.text

    if user_id in user_data:
        if text.lower() == 'прекратить':
            del user_data[user_id]
            bot.send_message(user_id, "Тест прекращён.", reply_markup=types.ReplyKeyboardRemove())
            # Показываем главное меню
            show_main_menu(user_id)
            return
        elif text.lower() == 'начать тест заново':
            del user_data[user_id]
            # Запускаем тест с самого начала
            run_test_step(user_id)
            return
        # Обычный ответ на вопрос теста
        run_test_step(user_id, text)
        return

    if text == '👋 Поздороваться' or text == '↪️ Вернуться в главное меню' or text.lower() == 'прекратить':
        show_main_menu(user_id)

    elif text == '🆘 Какую профессию мне лучше выбрать?':
        run_test_step(user_id)

    elif text == '👫 Кто авторы?':
        bot.send_message(user_id, 'Авторы: Народное творчество')

    # elif text == '❓ FAQ':
    #    bot.send_message(user_id, 'Часто задаваемые вопросы: ...')


bot.polling(none_stop=True, interval=0)
