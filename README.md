# 🌍 TravelGenie AI - Smart Vacation Planner

**TravelGenie AI** is a professional-grade travel planning application built with **Python** and **Streamlit**. It leverages **OpenAI's GPT-4o** model to transform user interests and budget constraints into personalized, day-by-day travel itineraries in seconds.

---

## ✨ Features

* **AI-Driven Personalization**: Uses the advanced `gpt-4o-mini` model to tailor activities to specific user interests.
* **Structured Output**: Implements `json_object` response formatting to ensure 100% reliable data parsing for the user interface.
* **Performance Optimization**: Utilizes Streamlit's `@st.cache_data` for intelligent caching, significantly reducing API costs and latency.
* **Professional Exports**: Enables users to download their custom travel plans in both **PDF** and **JSON** formats.
* **Modern UX/UI**: Featuring a clean Dark Mode interface with interactive expanders for organized daily schedules.
* **Production-Ready Security**: Managed via `.env` files and `.gitignore` to protect sensitive API credentials.

---

## 🛠️ Tech Stack

* **Framework**: [Streamlit](https://streamlit.io/)
* **Language**: [Python 3.9+](https://www.python.org/)
* **LLM**: [OpenAI GPT-4o-mini](https://openai.com/)
* **PDF Engine**: [FPDF2](https://pyfpdf2.readthedocs.io/)
* **Environment Management**: `python-dotenv`

---

## 📁 Project Structure

As seen in the repository:
- `app.py`: The core application script containing UI logic and AI integration.
- `.env.example`: A template file for setting up required API keys safely.
- `.gitignore`: Configured to prevent sensitive environment variables and virtual environments from being committed.
- `requirements.txt`: Lists all necessary dependencies for a seamless setup.
- `README.md`: Project documentation.

---

## 🚀 Getting Started

### 1. Installation
Clone the repository and install the dependencies:
```bash
git clone [https://github.com/Mahfoud-Faraj-Abdulmolla/TravelGenie-Project.git](https://github.com/Mahfoud-Faraj-Abdulmolla/TravelGenie-Project.git)
cd TravelGenie-Project
pip install -r requirements.txt 
```
---

### 2. Configuration
Create a .env file in the root directory and add your OpenAI API Key:
```bash
OPENAI_API_KEY=your_api_key_here
```
---

### 3. Usage
Launch the Streamlit server:
```bash
streamlit run app.py
```
## 👨‍💻 Developer
Eng. Mahfoud Abdulmolla AI Engineer Associate Portfolio

Developed as part of an AI Associate Portfolio to demonstrate practical implementation of Generative AI and Web Development.

