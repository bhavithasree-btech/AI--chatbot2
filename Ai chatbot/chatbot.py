import google.generativeai as genai

# Replace with your Gemini API Key
genai.configure(api_key="AQ.Ab8RN6IOcJnQHQVQL1CIqzCONLhnvK-BgMoVp8CCxRqQzX4DAA")

model = genai.GenerativeModel("gemini-2.5-flash")

def get_response(user_message):

    try:

        msg = user_message.lower().strip()

        # Greetings
        if msg in ["hi", "hello", "hey"]:
            return "Hello! 👋 How can I help you today?"

        # Goodbye
        elif msg in ["bye", "goodbye", "see you"]:
            return "Goodbye! 👋 Have a great day."

        # Thanks
        elif msg in ["thanks", "thank you", "thx"]:
            return "You're welcome! 😊"

        # About chatbot
        elif msg in ["who are you", "what are you"]:
            return "I am an AI Chatbot powered by Google Gemini AI. 🤖"

        prompt = f"""
        You are a helpful AI assistant for students.

        Rules:
        - Use simple English.
        - Answer in 1 or 2 paragraphs only.
        - Do not use markdown symbols like #, *, **.
        - Do not use headings.
        - Keep the answer informative and easy to understand.
        - Limit the answer to about 100-150 words.

        Question:
        {user_message}
        """

        response = model.generate_content(prompt)

        text = response.text

        # Remove markdown symbols if any appear
        text = text.replace("#", "")
        text = text.replace("*", "")
        text = text.replace("**", "")
        text = text.replace("__", "")

        return text

    except Exception as e:
        return f"Error: {str(e)}"