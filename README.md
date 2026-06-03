# 🎭 MoodBot - Personality Driven AI Chatbot

MoodBot is an AI-powered chatbot built using **LangChain**, **Streamlit**, and **Groq's GPT-OSS-120B model**. The chatbot can dynamically change its personality and response style based on the mode selected by the user.

Instead of giving generic responses, MoodBot adapts its tone and behavior according to the selected mood:

* 😄 Funny Mode
* 😠 Angry Mode
* 😢 Sad Mode

This project demonstrates how prompt engineering and Large Language Models can be used to create interactive personality-driven conversational experiences.

---

## 🚀 Features

### 😄 Funny Mode

* Gives humorous and entertaining responses.
* Adds jokes, witty remarks, and playful conversations.
* Creates a fun and engaging user experience.

### 😠 Angry Mode

* Responds with a frustrated or irritated tone.
* Simulates an angry personality while remaining safe and respectful.
* Demonstrates personality-controlled AI behavior.

### 😢 Sad Mode

* Responds with an emotional and melancholic tone.
* Generates thoughtful and empathetic responses.
* Creates a unique conversational experience.

### Additional Features

* Real-time chat interface using Streamlit
* Powered by Groq's GPT-OSS-120B model
* Personality-based prompt engineering
* Clean and user-friendly interface
* Fast response generation
* Easily extensible for additional personalities

---

## 🛠️ Tech Stack

### Frontend

* Streamlit

### Backend

* Python
* LangChain

### LLM

* Groq
* GPT-OSS-120B

### Environment Management

* python-dotenv

---

## 📂 Project Structure

```bash
project/
│
├── app.py
├── requirements.txt
├── .env
├── README.md
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/Suraj150196/GenAi_LangChain_Chatbot
cd GenAi_LangChain_Chatbot 
```

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Virtual Environment

Windows

```bash
.venv\Scripts\activate
```

Linux / Mac

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_api_key_here
```

---

## ▶️ Run Application

```bash
streamlit run ChatModels/UIchatbot.py
```

---

## 🎯 How It Works

1. User enters a message.
2. User selects a personality mode.
3. LangChain injects the selected personality into the prompt.
4. GPT-OSS-120B generates a response based on the selected behavior.
5. Streamlit displays the response in real time.

---

## 🧠 Prompt Engineering

The chatbot behavior is controlled using system prompts.

Example:

### Funny Mode

```text
You are a funny assistant. Respond humorously and make users laugh.
```

### Angry Mode

```text
You are an angry assistant. Respond with frustration while remaining safe and respectful.
```

### Sad Mode

```text
You are a sad assistant. Respond with a melancholic and emotional tone.
```

---

## 📸 Demo

Example Conversation:

User:

```text
How was your day?
```

Funny Mode:

```text
My day was so busy even my coffee asked for a break!
```

Angry Mode:

```text
Why does everyone keep asking me that? It was fine!
```

Sad Mode:

```text
It was okay... just another quiet day passing by.
```

---

## 🎓 Learning Outcomes

This project demonstrates:

* LangChain fundamentals
* Prompt engineering
* LLM integration
* Streamlit application development
* Personality-based AI systems
* Generative AI application development

---

## 🔮 Future Enhancements

* Additional personality modes
* Chat history memory
* Voice interaction
* Multi-agent conversations
* User-defined personalities
* Persistent chat storage
* Authentication and user accounts

---

## 🤝 Contributions

Contributions, suggestions, and feature requests are welcome.

Feel free to fork the repository and submit a pull request.

---

## ⭐ Support

If you found this project useful, please consider giving it a star.

It helps others discover the project and motivates further development.

---

## 📜 License

This project is licensed under the MIT License.

---

Built with ❤️ using LangChain, Streamlit, and Groq.
