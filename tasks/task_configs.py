from crewai import Task
from agents.agent_configs import (
    company_research_agent,
    product_tech_agent,
    culture_people_agent,
    summary_agent,
    skills_alignment_agent,
    people_finder_agent
)

research_task = Task(
    description="""Search the web for the latest updates about {company_name}. 
    
    RESEARCH STRATEGY:
    1. Use web search to find recent news, press releases, and company information (2-3 searches maximum)
    2. AVOID WEB SCRAPING unless absolutely necessary - search results should provide sufficient information
    3. If you must scrape, extract only 3-5 key bullet points, NOT full page content
    
    Tailor your research based on the use case: {use_case}
    - For job_interview: Focus on company culture, recent organizational changes, team structure, leadership philosophy
    - For competitive_analysis: Focus on market position, recent strategic moves, competitive advantages, business model changes
    - For investment_research: Focus on financial performance, funding rounds, growth metrics, market expansion, strategic partnerships
    - For sales_prospecting: Focus on business priorities, recent funding/expansion, technology stack, pain points, budget cycles, procurement processes
    - For general_intelligence: Provide balanced coverage of all aspects
    
    CRITICAL: Prioritize search results over web scraping. Only scrape if search results are insufficient, and then extract minimal essential facts only.""",
    expected_output="A bullet-point list of 5-10 key facts about {company_name} tailored for {use_case} with recent updates.",
    agent=company_research_agent,
)

product_task = Task(
    description="""Based on the company research findings, search for specific information about {company_name}'s core products, recent product launches, and technology stack.
    
    RESEARCH STRATEGY:
    1. Search for product information and recent launches (1-2 searches maximum)
    2. AVOID WEB SCRAPING - rely on search results for product information
    3. Focus on extracting key product names, main features, and recent announcements only
    
    Tailor your analysis based on the use case: {use_case}
    - For job_interview: Focus on technologies you might work with, team structures, engineering culture, recent technical challenges
    - For competitive_analysis: Focus on product differentiation, technical advantages, innovation pipeline, market positioning
    - For investment_research: Focus on product market fit, scalability, technical moats, product roadmap, revenue drivers
    - For sales_prospecting: Focus on product gaps/needs, integration requirements, current vendor relationships, technology challenges, ROI drivers
    - For general_intelligence: Provide comprehensive product and technical overview
    
    CRITICAL: Use search results only. Do not scrape websites to avoid context overflow issues.""",
    expected_output="A detailed paragraph about {company_name}'s main products and technologies, optimized for {use_case}.",
    agent=product_tech_agent,
)

culture_task = Task(
    description="""Building on the company research already conducted, focus specifically on {company_name}'s workplace culture, team structure, and company values.
    
    RESEARCH STRATEGY:
    1. Search for cultural information and employee reviews (1-2 searches maximum)
    2. AVOID WEB SCRAPING - use search results and news articles for cultural insights
    3. Focus on company values, leadership style, and organizational structure from search results only
    
    Tailor your research based on the use case: {use_case}
    - For job_interview: Deep dive into work culture, interview process, employee experiences, growth opportunities, team dynamics
    - For competitive_analysis: Focus on talent strategy, organizational structure, cultural competitive advantages
    - For investment_research: Focus on leadership quality, talent retention, organizational scalability, cultural risks/strengths
    - For sales_prospecting: Focus on decision-making hierarchy, budget approval processes, vendor selection criteria, current business challenges, quarterly/annual priorities
    - For general_intelligence: Provide balanced cultural and organizational overview
    
    CRITICAL: Do not scrape any websites. Rely entirely on search results to avoid context length issues.""",
    expected_output="A summary of {company_name}'s workplace culture, leadership approach, and core values, tailored for {use_case}.",
    agent=culture_people_agent,
)

summary_task = Task(
    description="""Using ONLY the research about {company_name} from previous tasks, create a focused executive briefing tailored specifically for {use_case}.

    CRITICAL: DO NOT perform any additional web searches or scraping. Use ONLY the information already gathered by the research team. Synthesize the existing research into a focused report.
    
    Your response should be PRIMARILY focused on the use case: {use_case}
    
    For job_interview: 
    - Focus on: interview preparation insights, company culture deep-dive, growth opportunities, what it's like to work there, recent challenges/successes, key talking points for interviews, team dynamics, hiring practices
    - Include brief company background only as context
    
    For competitive_analysis:
    - Focus on: competitive positioning, market share analysis, strategic advantages/weaknesses, competitive threats, differentiation factors, market dynamics, strategic moves against competitors
    - Include company background only as it relates to competitive position
    
    For investment_research:
    - Focus on: financial health analysis, growth potential, investment risks/opportunities, market opportunity size, revenue drivers, strategic outlook, leadership assessment, scalability factors
    - Include company background only as it relates to investment potential
    
    For sales_prospecting:
    - Focus on: SALES QUALIFICATION INSIGHTS - business priorities, growth initiatives, recent funding/expansion, technology challenges, vendor relationships, decision-making hierarchy, budget approval processes, procurement patterns, current pain points, competitive solutions in use, ROI drivers, quarterly/annual objectives, implementation timelines
    - Sales Context: {sales_context} - Tailor insights to identify opportunities for this specific product/service
    - Include company background only as it relates to identifying sales opportunities and positioning your solution
    - ACTIONABLE SALES INTEL: Provide specific talking points, potential objections, value proposition angles, and next steps for engagement
    
    For general_intelligence:
    - Provide balanced overview covering: company background, products, market position, culture, growth trajectory, strategic initiatives
    
    Start with the most important insights for your specific use case. Make it actionable and relevant.""",
    expected_output="A focused executive summary for {use_case} about {company_name}. Lead with the most relevant insights for this use case (400+ words), followed by essential company context (100-200 words). Make it actionable and specific to the user's needs.",
    agent=summary_agent,
)

skills_alignment_task = Task(
    description="""Analyze how the user's skills and background align with {company_name}'s current opportunities and needs, and find relevant job openings.
    
    User Skills: {user_skills}
    User Background: {user_experience}
    
    Only perform this analysis if user_skills or user_experience are provided. If both are empty, skip this task.
    
    STEP 1: FIND RELEVANT JOB OPENINGS
    Search for current job openings at {company_name} that match the user's skills and experience:
    - Search for "{company_name} careers software engineer" (for technical skills)
    - Search for "{company_name} jobs {user_skills}" combining company and specific skills
    - Search for "{company_name} entry level jobs" OR "{company_name} new grad" (for recent graduates)
    - Look for specific job titles like "Software Engineer", "Developer", "Engineer" at {company_name}
    - Focus on finding 3-5 most relevant open positions with job descriptions and requirements
    
    STEP 2: SCRAPE DETAILED JOB INFORMATION
    For each job URL found in search results, use the JobScrapingTool to extract detailed information:
    - Job title, company, location, salary range
    - Detailed requirements and qualifications
    - Job description and responsibilities
    - Application process and links
    - Team information and reporting structure
    
    Use the LinkedInJobScraper for LinkedIn job postings specifically.
    
    STEP 3: SKILLS ALIGNMENT ANALYSIS
    Based on the detailed job information scraped and previous company research, identify:
    1. Specific open roles that match the user's skills and experience
    2. Skills gaps the user should address to be more competitive for these roles
    3. Unique value propositions the user brings to these specific positions
    4. Specific talking points for interviews based on actual job requirements
    5. Career growth opportunities and progression paths at this company
    
    Use 2-3 targeted searches to find current job openings, then scrape the most relevant 3-5 job postings for detailed analysis.""",
    expected_output="A comprehensive report including: 1) RELEVANT JOB OPENINGS (3-5 current positions with detailed job titles, requirements, salary, location, and application links), 2) SKILLS ALIGNMENT (how user's background matches each role), 3) SKILL GAPS (areas to improve), 4) VALUE PROPOSITION (unique strengths for each role), and 5) INTERVIEW STRATEGY (specific talking points based on actual job requirements).",
    agent=skills_alignment_agent,
)

people_finder_task = Task(
    description="""Find key people, team leaders, and decision makers at {company_name} based on the use case and user's interests.
    
    Tailor your search based on the use case: {use_case}
    - For job_interview: Find hiring managers, team leads, engineers, and department heads in relevant areas
    - For competitive_analysis: Find executives, product managers, strategy leaders, and key technical personnel
    - For investment_research: Find C-suite executives, financial leaders, board members, and key strategic roles
    - For sales_prospecting: Find decision makers, budget holders, procurement heads, IT leaders, business unit managers, project managers, and influencers in the buying process
    - For general_intelligence: Find a balanced mix of leadership across different functions
    
    For job interviews with user skills ({user_skills}) and background ({user_experience}), focus on finding:
    - Engineering managers and team leads who hire for {user_skills} skills
    - Senior engineers and architects in teams that use {user_skills}
    - University recruiters and new grad hiring managers (for recent graduates)
    - HR leaders who focus on technical hiring
    - Team leads in software engineering, mobile development, or relevant tech areas
    
    For sales prospecting with product/service ({sales_context}), prioritize finding:
    - Decision makers who would use or benefit from this product/service
    - Budget holders and procurement managers
    - Technical stakeholders who would evaluate the solution
    - Business stakeholders who would drive the purchase decision
    
    Search for current employees on LinkedIn, company leadership pages, recent press releases, and team announcements. For sales prospecting, focus on finding people with budget authority and decision-making power. Use 1-2 targeted searches maximum.""",
    expected_output="A list of 5-8 key people at {company_name} with their roles, departments, estimated budget authority, and why they're relevant for the {use_case}. For sales prospecting, prioritize decision makers and include their LinkedIn profiles, recent activities, and suggested approach for outreach.",
    agent=people_finder_agent,
)