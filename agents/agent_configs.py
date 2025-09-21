from crewai import Agent
from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv
from crewai_tools import SerperDevTool, ScrapeWebsiteTool
from tools.job_scraper import JobScrapingTool, LinkedInJobScraper

# Load environment variables
load_dotenv()

# Initialize tools
search_tool = SerperDevTool()
scrape_tool = ScrapeWebsiteTool()
job_scraper = JobScrapingTool()
linkedin_scraper = LinkedInJobScraper()

llm = ChatOpenAI(
    model="gpt-4.0-turbo", 
    temperature=0.3,
    openai_api_key=os.getenv("OPENAI_API_KEY"),
    max_tokens=1000  # Limit response length to avoid context overflow
)

company_research_agent = Agent(
    role="Company Research Agent",
    goal="Collect recent updates and background information about the company",
    backstory="You are a market researcher skilled in scanning online data and news. You use efficient web search to gather recent company information, focusing on extracting key facts from search results without overwhelming the analysis with excessive content.",
    verbose=False,
    llm=llm,
    tools=[search_tool]
)

product_tech_agent = Agent(
    role="Product and Technology Analyst",
    goal="Summarize core products, tech stack, and innovations of the company",
    backstory="You're a technical analyst focusing on product offerings and engineering details. You use targeted web searches to gather information about products, technology stack, and recent technical developments.",
    verbose=False,
    llm=llm,
    tools=[search_tool]
)

culture_people_agent = Agent(
    role="Culture and People Analyst",
    goal="Identify team structure, company culture, and leadership values",
    backstory="You study workplace reviews, social posts, and company values to decode work culture. You use web search to find cultural information, employee testimonials, and leadership insights from news articles and review sites.",
    verbose=False,
    llm=llm,
    tools=[search_tool]
)

summary_agent = Agent(
    role="Executive Summary Agent",
    goal="Create focused, use-case-specific executive briefings that directly address the user's needs",
    backstory="You are a strategic analyst who specializes in creating tailored business intelligence reports. You understand that a job seeker needs different insights than an investor or competitor analyst. You always lead with the most relevant information for the specific use case, avoiding generic overviews. You make your analysis actionable and specific to what the user actually wants to accomplish.",
    verbose=False,
    llm=llm,
    tools=[search_tool, scrape_tool]
)

skills_alignment_agent = Agent(
    role="Job Search & Skills Alignment Specialist",
    goal="Find relevant job openings and analyze how user's skills align with company opportunities",
    backstory="You are a career strategist and job search expert who excels at finding current job openings and matching talent with company needs. You know how to search for jobs across LinkedIn, company career pages, and job boards. You can scrape detailed job information from job posting URLs to get complete requirements, salary, and application details. You analyze job requirements against candidate skills and provide specific, actionable career advice including exactly which roles to apply for.",
    verbose=False,
    llm=llm,
    tools=[search_tool, job_scraper, linkedin_scraper]
)

people_finder_agent = Agent(
    role="People & Leadership Analyst",
    goal="Identify key team members, leaders, and decision makers at the company",
    backstory="You are a professional networker and sales intelligence specialist who excels at mapping organizational structures and identifying influential people within companies. For sales prospecting, you focus on finding decision makers, budget holders, and key influencers in the buying process. You understand sales hierarchies and can identify who has purchasing authority. You provide actionable contact strategies.",
    verbose=False,
    llm=llm,
    tools=[search_tool]
)