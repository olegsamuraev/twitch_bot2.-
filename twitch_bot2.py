import irc.client
import random

NICKNAME = "AOMAKYU"
TOKEN = "oauth:qgdhhqgtc2w9snphx33zj2947o2h5c"
CHANNEL = "#o_LILIT_o"

COMMANDS = {
    "!тг": "Мой тг - https://t.me/lilit_gta5rp",
    "!ютуб": "Мой ютуб - http://youtube.com/@LILIT2000",
    "!донат": "Донатик - Поддержка стримера - https://www.donationalerts.com/r/o_lilit_o",
    "!редукс": "Все можы со сборки тут - https://ntw.graphics/?utm_source=youtube&utm_medium=social&utm_campaign=lilit",
    "!mem": "Мемы - https://memealerts.com/677bc7a0d3f243d3fdcb49ad",
    "!промо": "PROMO на всех ерверах GTA5RP - LILIT",
}

# Розыгрыш
giveaway_active = False
participants = set()
giveaway_word = None

# Цитаты и шутки
QUOTES = [
    "Жизнь — как игра: важно не выиграть, а получить удовольствие.",
    "Лучший момент для начала — прямо сейчас.",
    "Стрим без чата — как шутка без смеха.",
    "Ошибки — это доказательство того, что ты пробуешь.",
    "Кто не рискует — тот не получает клипов на Twitch.",
    "Секрет успеха — в постоянстве.",
    "Каждый день можно стать чуточку лучше, чем вчера.",
    "Не сравнивай себя с другими — сравнивай с собой вчерашним.",
    "Дорога к победе вымощена маленькими шагами.",
    "Только те, кто видит невидимое, могут достичь невозможного.",
    "Побеждает не самый сильный, а самый настойчивый.",
    "Всегда стремись к прогрессу, а не к совершенству.",
    "Даже маленький шаг вперёд лучше, чем стоять на месте.",
    "Сила не в том, чтобы никогда не падать, а в том, чтобы подниматься снова.",
    "Кто верит в себя, тот уже на полпути к цели.",
    "Не важно, насколько медленно ты идёшь, если не останавливаешься.",
    "Будь тем изменением, которое хочешь видеть в мире.",
    "Главное — получать удовольствие от процесса, а не только от результата."
]

JOKES = [
    "Почему компьютер пошёл в спортзал? Чтобы прокачать ядро!",
    "Какой любимый напиток программиста? Java!",
    "Почему бот не спит? Потому что он всегда в онлайне.",
    "Почему геймер опоздал? Он застрял на загрузочном экране.",
    "Почему стримеру не дают кредит? У него слишком много падений FPS.",
    "Как зовут программиста-садовода? Код-огородник.",
    "Почему клавиатура всегда спокойна? У неё много контролей.",
    "Как программисты называют свою вечеринку? C++ вечеринка.",
    "Почему интернет-пакеты всегда честные? Потому что они ничего не скрывают.",
    "Какая любимая игра у математика? Counter-Count.",
    "Почему ноутбук ушёл от компьютера? Он нашёл себе зарядку получше.",
    "Что сказал сервер, когда устал? 'Я ложусь в спящий режим.'",
    "Почему JavaScript разработчики грустные? Потому что у них нет классов.",
    "Что говорит видеокарта, когда её перегружают? 'Я больше так не вывожу!'",
    "Почему микрофон популярный? Потому что у него всегда есть слушатели.",
    "Что делает монитор, когда ему скучно? Включает скринсейвер.",
    "Почему у стримера нет секретов? Потому что всё видно в чате.",
    "Как зовут самого дружелюбного робота? Bot-приятель."
]

# Голосование
poll_active = False
poll_question = ""
poll_options = []
poll_votes = {}

def on_connect(connection, event):
    connection.join(CHANNEL)
    print(f"✅ Подключено к {CHANNEL}!")

def on_pubmsg(connection, event):
    global giveaway_active, participants, giveaway_word, poll_active, poll_question, poll_votes, poll_options
    username = event.source.nick.lower()
    message = event.arguments[0].strip()

    # --- Базовые команды ---
    if message in COMMANDS:
        connection.privmsg(CHANNEL, COMMANDS[message])
        return

    # --- !hug --- (только для olegsamuraev)
    if message.startswith("!hug ") and username == "olegsamuraev":
        parts = message.split(" ", 1)
        if len(parts) > 1:
            target = parts[1].strip()
            connection.privmsg(CHANNEL, f"🤗 @{target}, тебя обнял olegsamuraev!")
        return

    # --- !slap ---
    if message.startswith("!slap "):
        parts = message.split(" ", 1)
        if len(parts) > 1:
            target = parts[1].strip()
            connection.privmsg(CHANNEL, f"👋 @{target} получил оплеуху от @{username}!")
        return

    # --- !love ---
    if message.startswith("!love "):
        parts = message.split(" ", 1)
        if len(parts) > 1:
            target = parts[1].strip()
            connection.privmsg(CHANNEL, f"❤️ @{target}, тебе отправили любовь от @{username}!")
        return

    # --- !lurk (только для olegsamuraev) ---
    if message.strip().lower() == "!lurk" and username == "olegsamuraev":
        connection.privmsg(CHANNEL, f"👀 {username} ушёл в афк, но остаётся на стриме!")
        return

    # --- !back (только для olegsamuraev) ---
    if message.strip().lower() == "!back" and username == "olegsamuraev":
        connection.privmsg(CHANNEL, f"🙌 {username} вернулся в чат!")
        return

    # --- !givervay ---
    if message.lower().startswith("!givervay "):
        if giveaway_active:
            connection.privmsg(CHANNEL, "❗ Розыгрыш уже идёт!")
            return
        parts = message.split(" ", 1)
        if len(parts) < 2:
            connection.privmsg(CHANNEL, "❌ Укажи кодовое слово! Пример: !givervay котик")
            return
        giveaway_word = parts[1].strip().lower()
        giveaway_active = True
        participants.clear()
        connection.privmsg(CHANNEL, f"🎉 РОЗЫГРЫШ НАЧАЛСЯ! ВСЕ ПИШЕМ '{giveaway_word}' В ЧАТ!")
        return

    # --- Участие в розыгрыше ---
    if giveaway_active and message.strip().lower() == giveaway_word:
        if username not in participants:
            participants.add(username)
            print(f"Добавлен участник: {username}")

    # --- Выбор победителя ---
    if message.strip().lower() == "!roll":
        if not giveaway_active:
            connection.privmsg(CHANNEL, "❌ Сейчас розыгрыш не запущен.")
            return
        if not participants:
            connection.privmsg(CHANNEL, "❌ Нет участников в розыгрыше.")
            return
        winner = random.choice(list(participants))
        connection.privmsg(CHANNEL, f"🥳 А вот и наш счастливчик! @{winner}, у тебя 30 секунд!")
        return

    # --- Остановка розыгрыша ---
    if message.strip().lower() == "!stopgivervay":
        if not giveaway_active:
            connection.privmsg(CHANNEL, "❌ Розыгрыш не был запущен.")
            return
        giveaway_active = False
        participants.clear()
        giveaway_word = None
        connection.privmsg(CHANNEL, "✅ Розыгрыш завершён! Спасибо за участие 🙌")
        return

    # --- !poll ---
    if message.startswith("!poll "):
        if poll_active:
            connection.privmsg(CHANNEL, "❗ Голосование уже идёт!")
            return
        parts = message.split(" ", 1)
        if len(parts) < 2:
            connection.privmsg(CHANNEL, "❌ Укажи вопрос и варианты! Пример: !poll Лучший цвет? | красный | синий | зелёный")
            return
        content = parts[1]
        if "|" not in content:
            connection.privmsg(CHANNEL, "❌ Нужно указать варианты через |. Пример: !poll Вопрос | вариант1 | вариант2")
            return
        split_content = [x.strip() for x in content.split("|")]
        poll_question = split_content[0]
        poll_options = split_content[1:]
        poll_active = True
        poll_votes = {}
        options_text = " ".join([f"!{i+1}={opt}" for i, opt in enumerate(poll_options)])
        connection.privmsg(CHANNEL, f"📊 Голосование началось! Вопрос: {poll_question}. Голосуйте: {options_text}")
        return

    if poll_active and message in [f"!{i+1}" for i in range(len(poll_options))]:
        poll_votes[username] = message
        return

    if message.lower() == "!endpoll":
        if not poll_active:
            connection.privmsg(CHANNEL, "❌ Голосование не запущено.")
            return
        results = {}
        for opt_index, opt in enumerate(poll_options, start=1):
            vote_cmd = f"!{opt_index}"
            results[opt] = list(poll_votes.values()).count(vote_cmd)
        result_text = ", ".join([f"{opt}: {count}" for opt, count in results.items()])
        connection.privmsg(CHANNEL, f"✅ Голосование завершено! {result_text}")
        poll_active = False
        poll_question = ""
        poll_options = []
        poll_votes = {}
        return

    # --- !ban и !timeout ---
    if message.startswith("!ban "):
        parts = message.split(" ", 1)
        if len(parts) > 1:
            target = parts[1].strip()
            connection.privmsg(CHANNEL, f"/ban {target}")
        return

    if message.startswith("!timeout "):
        parts = message.split(" ")
        if len(parts) > 1:
            target = parts[1].strip()
            duration = parts[2] if len(parts) > 2 else "600"
            connection.privmsg(CHANNEL, f"/timeout {target} {duration}")
        return

    # --- !joke ---
    if message.lower() == "!joke":
        joke = random.choice(JOKES)
        connection.privmsg(CHANNEL, f"😂 {joke}")
        return

    # --- !quote ---
    if message.lower() == "!quote":
        quote = random.choice(QUOTES)
        connection.privmsg(CHANNEL, f"💬 {quote}")
        return

def main():
    reactor = irc.client.Reactor()
    try:
        c = reactor.server().connect("irc.chat.twitch.tv", 6667, NICKNAME, password=TOKEN)
    except irc.client.ServerConnectionError:
        print("Не удалось подключиться к серверу")
        return

    c.add_global_handler("welcome", on_connect)
    c.add_global_handler("pubmsg", on_pubmsg)
    reactor.process_forever()

if __name__ == "__main__":
    main()


