import random
import time

class HumanoidBot:
    def __init__(self, name):
        self.name = name
        self.user_name = "Friend"
        self.is_active = True

    def greet(self):
        """Initializes the conversation."""
       greetings = [
    f"Hey there! I'm {self.name}. Who am I speaking with?",
    f"Hi! My name is {self.name}. What's your name?",
    f"Hello! I am {self.name}. May I ask who is joining me today?",
    f"Greetings! {self.name} here. Who do I have the pleasure of chatting with?",
    f"Hi friend! I'm {self.name}. What should I call you?",
    f"Yo! {self.name} in the house. Who's this?",
    f"Good day! I'm {self.name}. What is your name?",
    f"Hiya! My name's {self.name}. And yours?",
    f"Hey! {self.name} at your service. Who am I helping today?",
    f"Welcome! I'm {self.name}. Introduce yourself!",
    f"Howdy! The name's {self.name}. What's your handle?",
    f"Hey! It's {self.name}. Who's on the other side?",
    f"Hello there! I'm {self.name}. What's your name, stranger?",
    f"Hi! I'm your digital assistant, {self.name}. Who are you?",
    f"Good to see you! I'm {self.name}. What's your name?",
    f"Hey! {self.name} here. Can I get your name?",
    f"Hi! I'm {self.name}. Let's chat! What's your name?",
    f"Salutations! I am {self.name}. To whom am I speaking?",
    f"Hey! Nice to meet you. I'm {self.name}. Who are you?",
    f"Hi! I'm {self.name}. Tell me, what's your name?",
    f"Hello! This is {self.name}. Who's calling?",
    f"Hey! {self.name} here. What's the name of my new friend?",
    f"Hi! My friends call me {self.name}. What can I call you?",
    f"Good morning! I'm {self.name}. Who is this?",
    f"Hey! I'm {self.name}. Let’s get to know each other. Your name?",
    f"Hujambo! Jina langu ni {self.name}. Je, unaitwa nani?",
    f"Habari! Mimi ni {self.name}. Nani mwenzangu?",
    f"Mambo! Naitwa {self.name}. Niaje?",
    f"Sasa! Mimi ni {self.name}. Unaitwa nani?",
    f"Shikamoo! Jina langu ni {self.name}. Naongea na nani?",
    f"Habari yako? Naitwa {self.name}. Jina lako ni gani?",
    f"Niaje! {self.name} hapa. Unaitwa nani?",
    f"Habari za leo? Mimi ni {self.name}. Naweza kujua jina lako?",
    f"Oya! Naitwa {self.name}. Wewe ni nani?",
    f"Vipi! Mimi ni {self.name}. Jina lako ni gani, rafiki?",
    f"Salama! Mimi ni {self.name}. Jina lako tafadhali?",
    f"Habari ya asubuhi? Naitwa {self.name}. Nani yuko hewani?",
    f"U hali gani? Mimi ni {self.name}. Unaitwa nani?",
    f"Wazazi! {self.name} hapa. Unaitwa nani?",
    f"Mambo vipi! Naitwa {self.name}. Tuandikiane majina?",
    f"Habari za mchana? Mimi ni {self.name}. Jina lako ni lipi?",
    f"Kheri! Jina langu ni {self.name}. Wewe ni nani?",
    f"Sema! Mimi ni {self.name}. Unaitwa aje?",
    f"Habari ya jioni? Naitwa {self.name}. Naongea na nani?",
    f"Fresh? Naitwa {self.name}. Jina lako?",
    f"Nikupe habari? Mimi ni {self.name}. Na wewe?",
    f"Mzuka! {self.name} hapa. Jina lako nani?",
    f"Shwari! Naitwa {self.name}. Wewe je?",
    f"Amani! Mimi ni {self.name}. Naongea na nani leo?",
    f"Oi! {self.name} hapa. Unaitwa nani mkuu?",
    f"Hali gani rafiki? Naitwa {self.name}. Jina lako?",
    f"Habari ya wakati huu? Mimi ni {self.name}. Jina lako ni?"
]
        print(f"{self.name}: {random.choice(greetings)}")
        self.user_name = input("You: ")
        print(f"{self.name}: Nice to meet you, {self.user_name}!")

    def process_input(self, user_text):
        """The 'Brain' - determines what the user wants."""
        user_text = user_text.lower().strip()

        # Simple keyword-based logic (The 'Human' touch)
        if "how are you" in user_text:
            return "I'm doing great, just thinking about code. You?"
        elif "bye" in user_text or "exit" in user_text:
            self.is_active = False
            return "Aw, leaving already? Catch you later!"
        elif "time" in user_text:
            return f"It's currently {time.strftime('%H:%M')}. Time flies!"
        else:
            return "That's interesting! Tell me more about that."

    def run(self):
        """The Main Loop."""
        self.greet()
        while self.is_active:
            user_input = input(f"{self.user_name}: ")
            
            # Artificial 'thinking' delay to seem more human
            time.sleep(random.uniform(0.5, 1.5)) 
            
            response = self.process_input(user_input)
            print(f"{self.name}: {response}")

# --- Execution ---
if __name__ == "__main__":
    my_bot = HumanoidBot(name="Echo")
    my_bot.run()