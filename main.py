from crewai import Crew
from tasks.task_configs import (
    research_task, product_task, culture_task, summary_task, skills_alignment_task, people_finder_task
)
from agents.agent_configs import (
    company_research_agent, product_tech_agent,
    culture_people_agent, summary_agent, skills_alignment_agent, people_finder_agent
)
from dotenv import load_dotenv
import os
import time

def print_header():
    """Print a beautiful header for the application"""
    print("\n" + "="*70)
    print("🏢 KNOW YOUR COMPANY - AI-Powered Company Intelligence")
    print("="*70)
    print("🤖 Analyzing companies with AI agents for comprehensive insights")
    print("-"*70)

def print_section(title, emoji="📊"):
    """Print a formatted section header"""
    print(f"\n{emoji} {title}")
    print("-" * (len(title) + 4))

def print_success(message):
    """Print success message with styling"""
    print(f"✅ {message}")

def print_processing(message):
    """Print processing message with styling"""
    print(f"⏳ {message}")

def format_result(result):
    """Format the final result beautifully"""
    print("\n" + "="*70)
    print("📋 COMPREHENSIVE COMPANY BRIEFING")
    print("="*70)
    
    # Add some visual separation
    formatted_result = str(result).strip()
    
    # Split into sections if possible (CrewAI often returns structured output)
    lines = formatted_result.split('\n')
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
            
        # Detect major section headers
        if any(keyword in line.lower() for keyword in ['general business overview', 'business overview', 'overview']):
            print(f"\n📊 {line.upper()}")
            print("-" * (len(line) + 4))
            continue
            
        # Detect specialized insights sections
        if any(keyword in line.lower() for keyword in ['job interview insights', 'interview insights', 'interview preparation', 'specialized insights', 'sales insights', 'sales prospecting', 'sales qualification', 'competitive insights', 'competitive analysis', 'investment insights', 'investment research', 'business intelligence']):
            print(f"\n🎯 {line.upper()}")
            print("-" * (len(line) + 4))
            continue
            
        # Detect sales-specific sections
        if any(keyword in line.lower() for keyword in ['decision makers', 'budget authority', 'procurement', 'buying process', 'pain points', 'value proposition', 'sales opportunities']):
            print(f"\n💰 {line.upper()}")
            print("-" * (len(line) + 4))
            continue
            
        # Detect job-related sections
        if any(keyword in line.lower() for keyword in ['job openings', 'relevant positions', 'current roles', 'available positions', 'skills alignment', 'skill gaps', 'interview strategy', 'career opportunities', 'job details', 'detailed job information', 'scraped jobs']):
            print(f"\n🎯 {line.upper()}")
            print("-" * (len(line) + 4))
            continue
            
        # Detect sub-section headers
        if any(keyword in line.lower() for keyword in ['about', 'products', 'technology', 'culture', 'strategic', 'summary', 'background', 'market position', 'financial health']):
            if len(line) < 60 and ':' not in line:  # Likely a header
                print(f"\n🔹 {line}")
                continue
        
        # Format bullet points
        if line.startswith('•') or line.startswith('-') or line.startswith('*'):
            print(f"  {line}")
        elif line.startswith('1.') or line.startswith('2.') or line.startswith('3.') or line.startswith('4.') or line.startswith('5.'):
            print(f"  {line}")
        else:
            print(f"{line}")
    
    print("\n" + "="*70)
    print("✨ Analysis Complete! Thank you for using Know Your Company!")
    print("="*70)

# Load environment variables
load_dotenv()
openai_api_key = os.getenv("OPENAI_API_KEY")

# Print beautiful header
print_header()

# Get company name from user input
print("🏢 Which company would you like to analyze?")
print("💡 Examples: Apple, Google, Tesla, Microsoft, OpenAI, etc.")
company_name = input("➤ Company name: ").strip()

if not company_name:
    company_name = "Anthropic"  # Default fallback
    print(f"🔄 Using default company: {company_name}")

# Get use case from user
print("\n What's your research purpose?")
print("1. Job Interview Preparation")
print("2. Competitive Analysis") 
print("3. Investment Research")
print("4. Sales Prospecting")
print("5. General Business Intelligence")

use_case_map = {
    "1": "job_interview",
    "2": "competitive_analysis", 
    "3": "investment_research",
    "4": "sales_prospecting",
    "5": "general_intelligence"
}

use_case_names = {
    "job_interview": "Job Interview Preparation",
    "competitive_analysis": "Competitive Analysis",
    "investment_research": "Investment Research", 
    "sales_prospecting": "Sales Prospecting",
    "general_intelligence": "General Business Intelligence"
}

while True:
    choice = input("➤ Choose (1-5): ").strip()
    if choice in use_case_map:
        use_case = use_case_map[choice]
        break
    print("❌ Please enter a number between 1-5")

# Get user context for personalized analysis
user_skills = ""
user_experience = ""
sales_context = ""

if use_case == "job_interview":
    print("\n🧠 Let's personalize your analysis and find relevant jobs!")
    print("💼 What are your key skills and technologies?")
    print("💡 Examples: Python, React, Machine Learning, Sales, Marketing, Design, etc.")
    user_skills = input("➤ Your skills (comma-separated): ").strip()
    
    print("\n📈 What's your experience level/background?")
    print("💡 Examples: 3 years in software engineering, recent graduate in CS, 5 years in marketing, etc.")
    user_experience = input("➤ Your background: ").strip()
    
    if user_skills:
        print(f"✅ Skills noted: {user_skills}")
        print(f"🎯 Will search for jobs matching: {user_skills}")
    if user_experience:
        print(f"✅ Background noted: {user_experience}")
        print(f"📈 Will find roles suitable for: {user_experience}")

elif use_case == "sales_prospecting":
    print("\n💼 Let's optimize for your sales approach!")
    print("🎯 What product/service are you selling?")
    print("💡 Examples: CRM software, Cloud infrastructure, Marketing automation, Cybersecurity, etc.")
    sales_context = input("➤ Your product/service: ").strip()
    
    if sales_context:
        print(f"✅ Sales context noted: {sales_context}")
        print("🎯 Analysis will focus on relevant decision makers and opportunities")

print(f"\n🎯 Target Company: {company_name}")
print(f"🎯 Research Purpose: {use_case_names[use_case]}")
print(f"📋 Analysis will be optimized for: {use_case_names[use_case]}")
print_processing("Initializing AI research team...")

# Add search budget information
print("\n💡 Analysis Scope:")
print("📊 Comprehensive general business overview + specialized insights")
if use_case == "job_interview" and (user_skills or user_experience):
    print("🔍 Expected API calls: 8-12 Serper searches (~$0.12-0.18) - includes job search")
else:
    print("🔍 Expected API calls: 6-8 Serper searches (~$0.08-0.12)")
print("⚡ Optimized for efficiency while maintaining accuracy")

# Configure agents and tasks based on whether skills are provided
agents = [
    company_research_agent,
    product_tech_agent,
    culture_people_agent,
    summary_agent
]

tasks = [
    research_task,
    product_task,
    culture_task,
    summary_task
]

# Add skills alignment for job interviews when skills are provided
if use_case == "job_interview" and (user_skills or user_experience):
    agents.append(skills_alignment_agent)
    tasks.append(skills_alignment_task)
    print("🧠 Skills alignment analysis enabled!")
    print("🎯 Job search: Finding relevant open positions at the company!")

# Add people finder for job interviews and sales prospecting
if use_case in ["job_interview", "sales_prospecting"]:
    agents.append(people_finder_agent)
    tasks.append(people_finder_task)
    print("🔍 People finder analysis enabled!")

# Initialize crew with minimal verbosity for cleaner output
crew = Crew(
    agents=agents,
    tasks=tasks,
    verbose=False  # Enable verbosity to see what's happening during execution
)

print_success("AI agents ready!")
print(f"🔧 Active agents: {len(agents)} agents, {len(tasks)} tasks")
for i, task in enumerate(tasks):
    print(f"  Task {i+1}: {task.agent.role}")
print_processing(f"Starting comprehensive analysis of {company_name}...")
print("📈 This may take 1-2 minutes as our agents gather intelligence...\n")

# Execute the crew
try:
    result = crew.kickoff(inputs={
        "company_name": company_name,
        "use_case": use_case,
        "user_skills": user_skills,
        "user_experience": user_experience,
        "sales_context": sales_context
    })
    format_result(result)
    
except Exception as e:
    error_msg = str(e).lower()
    print(f"\n❌ Error occurred during analysis: {str(e)}")
    
    if "context" in error_msg or "length" in error_msg or "token" in error_msg:
        print("💡 This appears to be a context length issue. The web scraping pulled too much content.")
        print("🔄 Try running the analysis again - the agents have been updated to use less content.")
    elif "api" in error_msg or "key" in error_msg or "auth" in error_msg:
        print("💡 Please check your API credentials in the .env file.")
    elif "network" in error_msg or "connection" in error_msg:
        print("💡 Please check your internet connection and try again.")
    else:
        print("💡 Please try running the analysis again.")