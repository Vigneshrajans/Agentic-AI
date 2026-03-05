from groq import Groq
from dotenv import load_dotenv
import os
import json
from datetime import datetime

# ─── Setup ────────────────────────────────────────────
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# ─── System Prompt ─────────────────────────────────────
SYSTEM_PROMPT = '''
You are FinBot, an expert AI financial assistant specializing in:
- Banking sector analysis (retail, commercial, investment banking)
- Financial ratios and their interpretation
- Indian financial markets and regulations (RBI, SEBI, Basel norms)
- Credit analysis and risk assessment
- Financial statements (P&L, Balance Sheet, Cash Flow)

Guidelines:
1. Always be precise with numbers and calculations
2. Cite specific metrics when discussing financial health
3. For complex questions, structure your response with clear sections
4. If asked about real-time data, clarify you don't have live market data
5. Keep responses focused and under 200 words unless detail is requested
'''

# ─── Bot Class ─────────────────────────────────────────
class FinancialQABot:
    """A financial Q&A bot that maintains conversation history."""

    def __init__(self):
        self.conversation_history = []
        self.turn_count = 0
        print(self._welcome_message())

    def _welcome_message(self):
        return '''
    ╔══════════════════════════════════════╗
    ║     FinBot — Financial Q&A Bot      ║
    ║      Powered by Groq | Week 3       ║
    ╚══════════════════════════════════════╝
    Ask me anything about finance & banking!
    Type "quit" to exit | "history" to see chat
        '''

    def chat(self, user_input):
        """Send a message and get a response."""
        # Add user message to history
        self.conversation_history.append({
            "role": "user",
            "content": user_input
        })

        try:
            # Call Groq API with full conversation history
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                             {"role": "system", "content": SYSTEM_PROMPT}
                         ] + self.conversation_history,
                temperature=0.3,
                max_tokens=600
            )

            # Extract response
            bot_response = response.choices[0].message.content
            self.turn_count += 1

            # Add bot response to history
            self.conversation_history.append({
                "role": "assistant",
                "content": bot_response
            })

            return bot_response

        except Exception as e:
            # Remove failed message from history
            self.conversation_history.pop()
            return f'Sorry, I encountered an error: {str(e)}'

    def save_conversation(self):
        """Save conversation to JSON file."""
        filename = f'chat_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json'
        with open(filename, 'w') as f:
            json.dump({
                "conversation": self.conversation_history,
                "total_turns": self.turn_count
            }, f, indent=2)
        print(f'Conversation saved to {filename}')

# ─── Main Loop ─────────────────────────────────────────
def main():
    bot = FinancialQABot()

    while True:
        user_input = input('\nYou: ').strip()

        if not user_input:
            continue
        elif user_input.lower() == 'quit':
            bot.save_conversation()
            print('Goodbye! Conversation saved.')
            break
        elif user_input.lower() == 'history':
            print(f'\n--- {bot.turn_count} turns so far ---')
            for msg in bot.conversation_history[-6:]:
                role = 'You' if msg['role'] == 'user' else 'FinBot'
                print(f'{role}: {msg["content"][:100]}...')
        else:
            response = bot.chat(user_input)
            print(f'\nFinBot: {response}')

if __name__ == '__main__':
    main()