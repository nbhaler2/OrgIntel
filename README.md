# 🏢 Know Your Company - AI-Powered Company Intelligence

> Comprehensive company analysis using AI agents for research, product analysis, culture insights, and strategic summaries with real-time web search.

## 🚀 Quick Start

1. **Set up your API keys:**
   ```bash
   # Create .env file with your API keys
   echo "OPENAI_API_KEY=your-openai-key-here" > .env
   echo "SERPER_API_KEY=your-serper-key-here" >> .env
   ```

2. **Get your API keys:**
   - **OpenAI API**: Get from [OpenAI Platform](https://platform.openai.com/api-keys)
   - **Serper API**: Get free key from [Serper.dev](https://serper.dev/) (2,500 free searches/month)

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the analysis:**
   ```bash
   python main.py
   ```

5. **Enter any company name** when prompted and get comprehensive insights!

## 🤖 What Our AI Agents Do

- **🔍 Company Research Agent**: Latest updates, funding, leadership changes
- **🛠️ Product & Technology Analyst**: Core products, tech stack, innovations  
- **👥 Culture & People Analyst**: Team structure, company culture, values
- **🧠 Skills Alignment Specialist**: Personalized skills matching (job interviews)
- **🤝 People Finder Agent**: Key team members and decision makers (job interviews & sales)
- **📋 Executive Summary Agent**: Comprehensive briefings and strategic insights

## 🌐 Real-Time Web Search

The system uses **Serper API** to perform real-time Google searches, ensuring:
- ✅ **Current information** about any company
- ✅ **Accurate data** from live web sources
- ✅ **Recent updates** and news
- ✅ **Comprehensive coverage** across multiple sources

## 📊 Sample Output

The tool provides beautifully formatted reports covering:
- Company background and recent developments
- Product portfolio and technology stack
- Workplace culture and leadership insights
- Strategic summary and key takeaways

## 🔧 Requirements

- Python 3.8+
- OpenAI API key with available credits
- Serper API key (free tier available)
- Internet connection for real-time research

## 💡 Tips

- **Best results**: Use specific company names (e.g., "Tesla", "OpenAI", "Stripe")
- **Cost**: Each analysis costs ~$0.10-0.50 in OpenAI credits + minimal Serper usage
- **Time**: Analysis takes 1-2 minutes per company
- **Accuracy**: Real-time web search ensures current information

---
*Built with CrewAI framework and Serper API for accurate, real-time company intelligence*
