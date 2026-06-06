import customtkinter as ctk
from tkinter import DISABLED, END, NORMAL
from chatbot import ChatBot
from voice import listen, speak
from datetime import datetime


class ChatbotGUI:

    def __init__(self):

        # Initialize bot
        self.bot = ChatBot()

        # Window setup
        self.window = ctk.CTk()

        self.window.title("AI Travel Assistant")

        self.window.geometry("900x700")

        self.window.resizable(True, True)

        # Title
        self.title_label = ctk.CTkLabel(
            self.window,
            text="AI Travel Assistant",
            font=("Arial", 30, "bold")
        )

        self.title_label.pack(pady=20)

        # Chat area
        self.chat_area = ctk.CTkTextbox(
            self.window,
            width=820,
            height=500,
            font=("Arial", 16),
            border_spacing=12,
            wrap="word"
        )

        self.chat_area.pack(
            pady=10,
            padx=20,
            fill="both",
            expand=True
        )

        self.chat_area.configure(state=DISABLED)

        # Input frame
        self.input_frame = ctk.CTkFrame(
            self.window
        )

        self.input_frame.pack(pady=10)

        # User input
        self.user_input = ctk.CTkEntry(
            self.input_frame,
            width=550,
            height=40,
            font=("Arial", 16)
        )

        self.user_input.grid(
            row=0,
            column=0,
            padx=10
        )

        self.user_input.bind(
            "<Return>",
            self.send_message
        )

        # Send button
        self.send_button = ctk.CTkButton(
            self.input_frame,
            text="Send",
            command=self.send_message
        )

        self.send_button.grid(
            row=0,
            column=1,
            padx=10
        )

        # Voice button
        self.voice_button = ctk.CTkButton(
            self.input_frame,
            text="Speak",
            command=self.voice_input
        )

        self.voice_button.grid(
            row=0,
            column=2,
            padx=10
        )

        # Status label
        self.status_label = ctk.CTkLabel(
            self.window,
            text="Ready"
        )

        self.status_label.pack()

        # Welcome message
        self.display_message(
            "Bot",
            "Hello! I am your AI Travel Assistant."
        )

        # Start GUI
        self.window.mainloop()

    # =========================
    # DISPLAY MESSAGE
    # =========================

    def display_message(self, sender, message):

        current_time = datetime.now().strftime(
            "%H:%M"
        )

        formatted = (
            f"[{current_time}] "
            f"{sender}: {message}\n\n"
        )

        self.chat_area.configure(state=NORMAL)

        self.chat_area.insert(
            END,
            formatted
        )

        self.chat_area.see(END)

        self.chat_area.configure(state=DISABLED)

    # =========================
    # SEND MESSAGE
    # =========================

    def send_message(self, event=None):

        text = self.user_input.get().strip()

        if not text:

            return

        # Show user message
        self.display_message(
            "You",
            text
        )

        # Clear input
        self.user_input.delete(0, END)

        # Get bot response
        response = self.bot.get_response(text)

        # Show bot response
        self.display_message(
            "Bot",
            response
        )

        # Voice output
        speak(response)

    # =========================
    # VOICE INPUT
    # =========================

    def voice_input(self):

        self.status_label.configure(
            text="Listening..."
        )

        user_input = listen()

        if not user_input:

            self.status_label.configure(
                text="No speech detected"
            )

            return

        self.display_message(
            "You",
            user_input
        )

        response = self.bot.get_response(
            user_input
        )

        self.display_message(
            "Bot",
            response
        )

        speak(response)

        self.status_label.configure(
            text="Ready"
        )
