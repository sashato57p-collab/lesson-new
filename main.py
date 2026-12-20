import os
import re
import tkinter as tk
from importlib.resources import path

from PIL import Image, ImageTk

NAME = "АІДА"
AVATAR_DIR = "avatars"
AVATAR_SIZE = (260, 260)

EMOTIONS = {
    "happy": ["спасибі", "чудово", "круто", "супер", "ідеально", "люблю"],
    "sad": ["помилка", "сумно", "погано", "шкода", "печально"],
    "surprised": ["вау", "ого", "круто", "неймовірно"],
    "thinking": ["чому", "поясни", "як працює", "що таке"],
}

REPLIES = {
    "happy": "Чо довольний такий ?",
    "sad": "ну по командам я маю сумувати зараз,але нехочу",
    "surprised": "Ваууу! Мені всеодно",
    "thinking": "Чекай я думаю,ти то думати не вмієш ",
    "neutral": "Я тебе слухаю напевно.",
}

BACKGROUNDS = {
    "happy": "#F4EEFF",
    "sad": "#DCD6F7",
    "surprised": "#A6B1E1",
    "thinking": "#B1B2FF",
    "neutral": "#D2DAFF",
}

def detect_emotion(text):
    """Визначає емоцію за цілими словами та фразами в тексті"""
    low = text.lower()
    words = set(re.findall(r"\w+", low))
    for emotion, keys in EMOTIONS.items():
        for key in keys:
            if key in words or (" " in key and key in low):
                return emotion
    return "neutral"

def load_avatar(emotion):
    """Завантажує картинку емоції, а якщо файлу немає -- малює кольоровий квадрат"""
    path = os.path.join(AVATAR_DIR, f"{emotion}.png")
    if os.path.exists(path):
        image = Image.open(path).convert("RGBA")
    else:
        image = Image.new("RGBA", AVATAR_SIZE, BACKGROUNDS[emotion])
    return image.resize(AVATAR_SIZE)

class AvatarApp:
    def __init__(self, root):
        self.root = root
        root.title(f"{NAME} -- візуальний асистент")
        root.geometry("420x560")
        self.images = {e: ImageTk.PhotoImage(load_avatar(e)) for e in BACKGROUNDS}
        self.avatar = tk.Label(root, image=self.images["neutral"])
        self.avatar.pack(pady=10)
        self.chat = tk.Text(root, height=12, width=46, state=tk.DISABLED, wrap=tk.WORD)
        self.chat.pack(padx=10, pady=5)
        self.entry = tk.Entry(root, width=36)
        self.entry.pack(side=tk.LEFT, padx=10, pady=10)
        self.entry.bind("<Return>", self.on_send)
        tk.Button(root, text="Надіслати", command=self.on_send).pack(side=tk.LEFT)
        self.set_emotion("neutral")
        self.say(NAME, "Привіт! Напиши мені щось.")

    def set_emotion(self, emotion):
        """Змінює картинку аватара й колір фону"""
        self.avatar.config(image=self.images[emotion])
        for widget in (self.root, self.avatar):
            widget.configure(bg=BACKGROUNDS[emotion])


    def say(self, who, text):
        self.chat.config(state=tk.NORMAL)
        self.chat.insert(tk.END, f"{who}: {text}\n")
        self.chat.config(state=tk.DISABLED)
        self.chat.see(tk.END)

    def on_send(self, event=None):
        text = self.entry.get().strip()
        if not text:
            return
        self.entry.delete(0, tk.END)
        self.say("Ти", text)
        emotion = detect_emotion(text)
        self.set_emotion(emotion)
        self.say(NAME, REPLIES[emotion])




def main():
    root = tk.Tk()
    AvatarApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()