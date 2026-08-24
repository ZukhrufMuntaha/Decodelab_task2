# Automated Copywriting & Tone Transformer

An AI-powered **command-line application** that automatically generates marketing copy for different platforms and transforms it according to the selected tone.

## ✨ Features

* Generate **headline, body, CTA, and hashtags**
* Support for **Instagram, LinkedIn, and Email**
* Multiple tones: **Witty, Professional, Friendly, Exciting, Persuasive**
* Adjustable **Temperature (0.1–2.0)** and **Top-P (0.0–1.0)**
* Structured AI output using **Pydantic**
* Platform-specific content generation rules
* Secure API key management with `.env`

## 🛠️ Tech Stack

* **Python**
* **Google Gemini API**
* **Pydantic**
* **python-dotenv**
* **argparse**

## ⚙️ How It Works

```text
Product Details
      ↓
Platform + Tone Selection
      ↓
Temperature + Top-P
      ↓
Dynamic Prompt
      ↓
Google Gemini API
      ↓
Structured Marketing Copy
      ↓
Headline | Body | CTA | Hashtags
```

## 🚀 Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure API Key

Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
```

### 3. Run the Application

Example:

```bash
python main.py --product "Smart Watch" --description "A stylish smartwatch with fitness tracking and a long-lasting battery." --platform Instagram --tone Exciting --temperature 0.8 --top-p 0.9
```

## 📌 Output

The application generates:

* **Headline**
* **Marketing Body**
* **Call to Action**
* **Relevant Hashtags**

## 👩‍💻 Author

**Zukhruf Muntaha**
IT Student | Generative AI & AI/ML Enthusiast
