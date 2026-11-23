import random
import tkinter as tk
from tkinter import ttk, messagebox

import logic
from storage import load_tasks

SORT_KEYS = {
    "Дата создания": "created_at",
    "Срок выполнения": "deadline",
    "Приоритет": "priority",
}

BG        = "#1e1e2e"   
FG        = "#ff79c6"   
ACCENT    = "#50fa7b" 
BUTTON_BG = "#bd93f9"   
FONT      = ("Comic Sans MS", 10)       
FONT_BOLD = ("Comic Sans MS", 11, "bold")


TITLES = [
    "📝 To-Do список (сигма-режим активирован 🗿)",
    "📝 To-Do список (ачивка 'не завалил сессию' в процессе)",
    "📝 To-Do список (я в домике 🏠)",
    "📝 To-Do список (дедлайн: *дышит в затылок*)",
    "📝 To-Do список (скибиди-доп-доп-доп 🚽)",
    "📝 To-Do список (мама, я IT-специалист!)",
    "📝 To-Do список (сделаю завтра, честно-честно 🤞)",
    "📝 To-Do список (нейросети всё спишут, я верю)",
]

JOKES = [
    "Совет дня: дедлайн — это не дата, это состояние души 💀",
    "Не забудь поесть. И поспать. И сдать лабу. Ну или хотя бы одно из трёх 🍜",
    "Каждый раз, когда ты откладываешь задачу, грустнеет один котик 😿",
    "Ты не прокрастинируешь, ты собираешься с мыслями. Уже третий день 😌",
    "Скибиди туалет — это не повод не сдать лабу 🚽",
    "Ты сигма. Но дедлайн — сигма-сигма 🗿",
    "АУФ! Сдай лабу! АУФ! 🐺",
    "Если задача сложная, съешь её. Или сдай. Или поспи. Главное — не плачь 😭",
    "Нажми F, чтобы проявить уважение к моему дедлайну 🫡",
    "Кофе — это не решение, но звучит уверенно ☕",
    "Твой код работает? Не трогай его. Заклинание работает 🧙",
    "Закрой ютуб. Я серьёзно. Закрой 📵",
    "Оценка 'удовлетворительно' тоже оценка. Жизнь — это не олимпиада 🏅",
    "Ты справишься! Ну или хотя бы попробуешь 🤷",
    "Всё будет чиназес, бро 🤝",
]

ADD_MSGS = [
    "Задача добавлена! Теперь ты официально сигма 🗿",
    "О, ещё одна задача! Ура, наверное 🥲",
    "Добавлено! Теперь у тебя +1 причина не спать 🌙",
    "Записал. Сделаешь — молодец. Не сделаешь — увидимся на пересдаче 😈",
    "Изи катка, задача в списке 💅",
]

EDIT_MSGS = [
    "Изменено! Надеюсь, стало лучше, а не кринж 😬",
    "Готово. Ты в порядке, бро? 👉👈",
    "Обновил. Задача всё ещё ждёт тебя 👀",
]

DELETE_MSGS = [
    "Удалено! Чисто, как в твоей голове перед парой по матеше 🧠",
    "Задача удалена. Совесть — не очень 💀",
    "Удалено. Мы не будем это обсуждать 🤐",
    "Готово. Список стал короче твоей мотивации 🙃",
]

STATUS_MSGS = [
    "Статус обновлён! Прогресс! Ты просто машина 💪",
    "О, движение! Глядишь, и сдашь в срок 😎",
    "Статус изменён. Надеюсь, в лучшую сторону 🤞",
    "Погнали! Двигаемся потихоньку 🚀",
]

SECRET_JOKES = [
    "Ты нашёл секретную кнопку! Вот тебе печенько 🍪",
    "Секретная кнопка. Работает. Ты — тоже, надеюсь 🙃",
    "Поздравляю, ты потратил 1 клик. Дедлайн всё ещё там ⏰",
    "Ничего не произошло, но ты молодец, что нажал ❤️",
    "🦆 (просто утка. тебе нужна передышка)",
    "Ты нажал на кнопку. Я нажал на сердце. Мы квиты 🗿",
    "404: Мотивация не найдена 🚫",
]

NO_TASKS = [
    "Задач нет! Либо ты всё сделал (молодец), либо забыл добавить (ой) 🤔",
    "Пусто. Как и в голове в 3 часа ночи 🌚",
    "Тишина. Ни одной задачи. Наслаждайся, пока можешь 😌",
    "Список пуст. Изи катка, можно отдыхать 🛋️",
]


class App:
    def __init__(self, root):
        self.root = root
        self.root.title(random.choice(TITLES))
        self.root.geometry("1150x560")
        self.root.configure(bg=BG)

        self.tasks = load_tasks()

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TFrame",  background=BG)
        style.configure("TLabel",  background=BG, foreground=FG, font=FONT)
        style.configure("TButton", background=BUTTON_BG, foreground="black",
        font=FONT_BOLD, padding=5)
        style.map("TButton",
        background=[("active", ACCENT), ("pressed", ACCENT)],
        foreground=[("active", "black"), ("pressed", "black")])
        style.configure("Treeview",
        background="#282a36", fieldbackground="#282a36", foreground="#f8f8f2", font=FONT, rowheight=25)
        style.configure("Treeview.Heading", background=BUTTON_BG, foreground="black", font=FONT_BOLD)
        style.map("Treeview.Heading", background=[("active", ACCENT)])
        style.configure("TEntry",  fieldbackground="#44475a", foreground="#f8f8f2", font=FONT)
        style.configure("TCombobox", fieldbackground="#44475a", foreground="#f8f8f2", font=FONT)

        self.create_widgets()
        self.refresh_table()

    def create_widgets(self):
        top = ttk.Frame(self.root)
        top.pack(fill="x", padx=10, pady=10)

        self.search_var   = tk.StringVar()
        self.status_var   = tk.StringVar(value="Все")
        self.priority_var = tk.StringVar(value="Все")
        self.sort_var     = tk.StringVar(value="Дата создания")

        ttk.Label(top, text="🔍 Поиск (ну попробуй найти):").pack(side="left")
        ttk.Entry(top, textvariable=self.search_var, width=18).pack(side="left", padx=5)

        ttk.Label(top, text="📌 Статус:").pack(side="left")
        ttk.Combobox(top, textvariable=self.status_var,
                     values=["Все"] + logic.STATUSES,
                     state="readonly", width=14).pack(side="left", padx=5)

        ttk.Label(top, text="🔥 Приоритет:").pack(side="left")
        ttk.Combobox(top, textvariable=self.priority_var,
                     values=["Все"] + logic.PRIORITIES,
                     state="readonly", width=10).pack(side="left", padx=5)

        ttk.Label(top, text="↕️ Сортировка:").pack(side="left")
        ttk.Combobox(top, textvariable=self.sort_var,
                     values=list(SORT_KEYS),
                     state="readonly", width=16).pack(side="left", padx=5)

        for var in (self.search_var, self.status_var, self.priority_var, self.sort_var):
            var.trace_add("write", lambda *args: self.refresh_table())


        columns  = ("title", "priority", "status", "deadline", "created_at")
        headings = ("Название 📚", "Приоритет 🚨", "Статус 📌", "Срок ⏰", "Создана 📅")
        self.table = ttk.Treeview(self.root, columns=columns, show="headings")
        for col, text in zip(columns, headings):
            self.table.heading(col, text=text)
        self.table.pack(fill="both", expand=True, padx=10)

        self.joke_var = tk.StringVar(value=random.choice(JOKES))
        joke_bar = tk.Label(self.root, textvariable=self.joke_var,
                            bg="#44475a", fg=ACCENT,
                            font=("Comic Sans MS", 9, "italic"),
                            anchor="w", padx=10, pady=3)
        joke_bar.pack(fill="x", padx=10, pady=(0, 4))

        bottom = ttk.Frame(self.root)
        bottom.pack(fill="x", padx=10, pady=(0, 10))
        ttk.Button(bottom, text="➕ Добавить (скибиди-добавить 🚽)",
                   command=self.add_task).pack(side="left", padx=5)
        ttk.Button(bottom, text="✏️ Изменить (я не такой 💅)",
                   command=self.edit_task).pack(side="left", padx=5)
        ttk.Button(bottom, text="🗑️ Удалить (как мотивацию 💀)",
                   command=self.delete_task).pack(side="left", padx=5)

        self.new_status_var = tk.StringVar(value=logic.STATUSES[0])
        ttk.Label(bottom, text="🔄 Новый статус:").pack(side="left", padx=(30, 5))
        ttk.Combobox(bottom, textvariable=self.new_status_var,
                     values=logic.STATUSES,
                     state="readonly", width=14).pack(side="left", padx=5)
        ttk.Button(bottom, text="🚀 Применить (погнали 🗿)",
                   command=self.change_status).pack(side="left", padx=5)

        ttk.Button(bottom, text="🥚 Секретная кнопка",
                   command=self.secret_button).pack(side="right", padx=5)

    def refresh_table(self):
        for row in self.table.get_children():
            self.table.delete(row)

        tasks = logic.search_tasks(self.tasks, self.search_var.get())
        status   = self.status_var.get()
        priority = self.priority_var.get()
        tasks = logic.filter_tasks(
            tasks,
            status=None if status == "Все" else status,
            priority=None if priority == "Все" else priority,
        )
        tasks = logic.sort_tasks(tasks, key=SORT_KEYS[self.sort_var.get()])

        for t in tasks:
            self.table.insert("", "end", iid=str(t["id"]),
                              values=(t["title"], t["priority"], t["status"],
                                      t["deadline"], t["created_at"]))

        if not tasks and self.joke_var:
            self.joke_var.set(random.choice(NO_TASKS))

    def get_selected_id(self):
        selection = self.table.selection()
        if not selection:
            messagebox.showwarning("ЭЭЭЭЙ, АЛЛО 📞",
                                   "Бро, ты забыл выбрать задачу 👉👈\n"
                                   "Кликни по строчке, не стесняйся.")
            return None
        return int(selection[0])

    def delete_task(self):
        task_id = self.get_selected_id()
        if task_id is None:
            return
        if messagebox.askyesno("Точно? 🤔 (кринж если удалишь)",
                               "Удалить задачу?\n\n"
                               "Она тебе ещё пригодится на пересдаче 😅\n"
                               "Ну ладно, удаляю, если что — я не виноват."):
            logic.delete_task(self.tasks, task_id)
            self.refresh_table()
            self.joke_var.set(random.choice(DELETE_MSGS))
            self.root.title(random.choice(TITLES))

    def add_task(self):
        self.open_form(None)

    def edit_task(self):
        task_id = self.get_selected_id()
        if task_id is None:
            return

        selected_task = None
        for task in self.tasks:
            if task["id"] == task_id:
                selected_task = task

        self.open_form(selected_task)

    def change_status(self):
        task_id = self.get_selected_id()
        if task_id is None:
            return

        new_status = self.new_status_var.get()
        logic.change_status(self.tasks, task_id, new_status)
        self.refresh_table()
        self.joke_var.set(random.choice(STATUS_MSGS))
        self.root.title(random.choice(TITLES))

    def secret_button(self):
        messagebox.showinfo("🥚 Секрет (не говори никому)",
                            random.choice(SECRET_JOKES))

    def open_form(self, task):
        window = tk.Toplevel(self.root)
        window.geometry("500x340") 
        window.grab_set()
        window.configure(bg=BG)

        if task is None:
            window.title("🆕 Новая задача (ну начни уже, сигма)")
        else:
            window.title("✏️ Редактирование (опять ошибся? бывает)")

        title_var       = tk.StringVar()
        description_var = tk.StringVar()
        deadline_var    = tk.StringVar()
        priority_var    = tk.StringVar(value="Средний")

        if task is not None:
            title_var.set(task["title"])
            description_var.set(task["description"])
            deadline_var.set(task["deadline"])
            priority_var.set(task["priority"])

        ttk.Label(window, text="📝 Название (только не 'Купить хлеб' 🙄):").grid(row=0, column=0, padx=10, pady=10, sticky="w")
        ttk.Entry(window, textvariable=title_var, width=30).grid(row=0, column=1)

        ttk.Label(window, text="📄 Описание (не будь сухариком 🍞):").grid(row=1, column=0, padx=10, pady=10, sticky="w")
        ttk.Entry(window, textvariable=description_var, width=30).grid(row=1, column=1)

        ttk.Label(window, text="📅 Срок (ДД-ММ-ГГГГ) ⏰:").grid(row=2, column=0, padx=10, pady=10, sticky="w")
        ttk.Entry(window, textvariable=deadline_var, width=30).grid(row=2, column=1)

        ttk.Label(window, text="🔥 Приоритет:").grid(row=3, column=0, padx=10, pady=10, sticky="w")
        ttk.Combobox(window, textvariable=priority_var, values=logic.PRIORITIES,
                     state="readonly", width=27).grid(row=3, column=1)
        btn_frame = ttk.Frame(window)
        btn_frame.grid(row=4, column=0, columnspan=2, pady=15)
        
        ttk.Button(btn_frame, text="💾 Сохранить (ну давай 🗿)", command=lambda: save()).pack(side="left", padx=10)
        ttk.Button(btn_frame, text="❌ Отмена (я передумал 💅)", command=window.destroy).pack(side="right", padx=10)

        hint = tk.Label(window, text=random.choice(JOKES),
                        bg=BG, fg=ACCENT,
                        font=("Comic Sans MS", 8, "italic"),
                        wraplength=460, justify="center")
        hint.grid(row=5, column=0, columnspan=2, padx=10, pady=(5, 10))

        def save():
            title       = title_var.get()
            description = description_var.get()
            deadline    = deadline_var.get()
            priority    = priority_var.get()

            if task is None:
                logic.create_task(self.tasks, title, description, deadline, priority)
                self.joke_var.set(random.choice(ADD_MSGS))
            else:
                logic.edit_task(self.tasks, task["id"], title, description, deadline, priority)
                self.joke_var.set(random.choice(EDIT_MSGS))

            self.refresh_table()
            window.destroy()
            self.root.title(random.choice(TITLES))