import requests
from bs4 import BeautifulSoup
from crewai_tools import BaseTool
from typing import List, Dict, Optional
import re
from urllib.parse import urljoin, urlparse
import time


class JobScrapingTool(BaseTool):
    name: str = "Job Details Scraper"
    description: str = (
        "Scrapes detailed job information from job posting URLs. "
        "Takes a list of job URLs and extracts structured job data including "
        "title, company, location, requirements, salary, and description."
    )

    def _run(self, job_urls: str, max_jobs: int = 5) -> str:
        """
        Scrape job details from multiple URLs.
        
        Args:
            job_urls (str): Comma-separated list of job URLs
            max_jobs (int): Maximum number of jobs to scrape
            
        Returns:
            str: Structured job information
        """
        if not job_urls:
            return "No job URLs provided"
        
        urls = [url.strip() for url in job_urls.split(',') if url.strip()]
        urls = urls[:max_jobs]  # Limit to max_jobs
        
        job_details = []
        
        for i, url in enumerate(urls, 1):
            try:
                print(f"Scraping job {i}/{len(urls)}: {url}")
                job_info = self._scrape_single_job(url)
                if job_info:
                    job_details.append(f"Job {i}:\n{job_info}\n")
                
                # Small delay to be respectful
                time.sleep(1)
                
            except Exception as e:
                job_details.append(f"Job {i} (Error): Failed to scrape {url} - {str(e)}\n")
        
        return '\n'.join(job_details)
    
    def _scrape_single_job(self, url: str) -> Optional[str]:
        """Scrape a single job posting."""
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
            }
            
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'lxml')
            
            # Remove unwanted elements
            for element in soup(["script", "style", "nav", "footer", "header", "aside", "form"]):
                element.decompose()
            
            job_info = []
            
            # Extract job title
            title = self._extract_job_title(soup)
            if title:
                job_info.append(f"Title: {title}")
            
            # Extract company name
            company = self._extract_company_name(soup)
            if company:
                job_info.append(f"Company: {company}")
            
            # Extract location
            location = self._extract_location(soup)
            if location:
                job_info.append(f"Location: {location}")
            
            # Extract salary
            salary = self._extract_salary(soup)
            if salary:
                job_info.append(f"Salary: {salary}")
            
            # Extract requirements
            requirements = self._extract_requirements(soup)
            if requirements:
                job_info.append(f"Requirements: {requirements}")
            
            # Extract job description (first 300 chars)
            description = self._extract_description(soup)
            if description:
                job_info.append(f"Description: {description[:300]}...")
            
            # Extract application link
            apply_link = self._extract_apply_link(soup, url)
            if apply_link:
                job_info.append(f"Apply: {apply_link}")
            
            return '\n'.join(job_info) if job_info else None
            
        except Exception as e:
            return f"Error scraping {url}: {str(e)}"
    
    def _extract_job_title(self, soup: BeautifulSoup) -> Optional[str]:
        """Extract job title from various possible selectors."""
        title_selectors = [
            'h1[class*="title"]', 'h1[class*="job"]', 'h1[class*="position"]',
            '.job-title', '.position-title', '.title', 'h1', 'h2[class*="title"]'
        ]
        
        for selector in title_selectors:
            element = soup.select_one(selector)
            if element:
                title = element.get_text().strip()
                if len(title) > 5 and len(title) < 100:
                    return title
        
        return None
    
    def _extract_company_name(self, soup: BeautifulSoup) -> Optional[str]:
        """Extract company name."""
        company_selectors = [
            '[class*="company"]', '[class*="employer"]', '[class*="organization"]',
            '.company-name', '.employer', '.organization'
        ]
        
        for selector in company_selectors:
            element = soup.select_one(selector)
            if element:
                company = element.get_text().strip()
                if len(company) > 2 and len(company) < 50:
                    return company
        
        return None
    
    def _extract_location(self, soup: BeautifulSoup) -> Optional[str]:
        """Extract job location."""
        location_selectors = [
            '[class*="location"]', '[class*="address"]', '[class*="place"]',
            '.location', '.address', '.place'
        ]
        
        for selector in location_selectors:
            element = soup.select_one(selector)
            if element:
                location = element.get_text().strip()
                if len(location) > 3 and len(location) < 100:
                    return location
        
        return None
    
    def _extract_salary(self, soup: BeautifulSoup) -> Optional[str]:
        """Extract salary information."""
        salary_patterns = [
            r'\$[\d,]+(?:-\$?[\d,]+)?(?:k|K)?',
            r'[\d,]+(?:-\d+)?(?:k|K)?\s*(?:per\s+year|annually|salary)',
            r'USD\s*[\d,]+(?:-\d+)?'
        ]
        
        text = soup.get_text()
        for pattern in salary_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            if matches:
                return matches[0]
        
        return None
    
    def _extract_requirements(self, soup: BeautifulSoup) -> Optional[str]:
        """Extract job requirements."""
        req_keywords = ['requirements', 'qualifications', 'skills', 'experience', 'education']
        
        for keyword in req_keywords:
            # Look for sections containing these keywords
            elements = soup.find_all(['div', 'section', 'ul'], 
                                   class_=re.compile(keyword, re.I))
            
            for element in elements:
                text = element.get_text().strip()
                if len(text) > 20 and len(text) < 500:
                    return text[:200] + "..." if len(text) > 200 else text
        
        return None
    
    def _extract_description(self, soup: BeautifulSoup) -> Optional[str]:
        """Extract job description."""
        desc_selectors = [
            '[class*="description"]', '[class*="summary"]', '[class*="overview"]',
            '.job-description', '.description', '.summary'
        ]
        
        for selector in desc_selectors:
            element = soup.select_one(selector)
            if element:
                desc = element.get_text().strip()
                if len(desc) > 50:
                    return desc
        
        return None
    
    def _extract_apply_link(self, soup: BeautifulSoup, base_url: str) -> Optional[str]:
        """Extract application link."""
        apply_keywords = ['apply', 'application', 'join', 'careers']
        
        for keyword in apply_keywords:
            links = soup.find_all('a', href=True, 
                                string=re.compile(keyword, re.I))
            if links:
                href = links[0]['href']
                if href.startswith('http'):
                    return href
                else:
                    return urljoin(base_url, href)
        
        return None


class LinkedInJobScraper(BaseTool):
    name: str = "LinkedIn Job Scraper"
    description: str = (
        "Specialized scraper for LinkedIn job postings. "
        "Extracts detailed information from LinkedIn job URLs."
    )

    def _run(self, linkedin_urls: str) -> str:
        """Scrape LinkedIn job postings."""
        if not linkedin_urls:
            return "No LinkedIn URLs provided"
        
        urls = [url.strip() for url in linkedin_urls.split(',') if url.strip()]
        job_details = []
        
        for i, url in enumerate(urls, 1):
            try:
                print(f"Scraping LinkedIn job {i}: {url}")
                job_info = self._scrape_linkedin_job(url)
                if job_info:
                    job_details.append(f"LinkedIn Job {i}:\n{job_info}\n")
                
                time.sleep(2)  # Be extra respectful to LinkedIn
                
            except Exception as e:
                job_details.append(f"LinkedIn Job {i} (Error): {str(e)}\n")
        
        return '\n'.join(job_details)
    
    def _scrape_linkedin_job(self, url: str) -> Optional[str]:
        """Scrape a LinkedIn job posting."""
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
            }
            
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'lxml')
            
            job_info = []
            
            # LinkedIn specific selectors
            title = soup.select_one('h1')
            if title:
                job_info.append(f"Title: {title.get_text().strip()}")
            
            company = soup.select_one('[data-test-id="job-details-company-name"]')
            if not company:
                company = soup.select_one('.job-details-jobs-unified-top-card__company-name')
            if company:
                job_info.append(f"Company: {company.get_text().strip()}")
            
            location = soup.select_one('[data-test-id="job-details-location"]')
            if not location:
                location = soup.select_one('.job-details-jobs-unified-top-card__bullet')
            if location:
                job_info.append(f"Location: {location.get_text().strip()}")
            
            # Extract job description
            desc = soup.select_one('.jobs-description-content__text')
            if desc:
                description = desc.get_text().strip()
                job_info.append(f"Description: {description[:300]}...")
            
            return '\n'.join(job_info) if job_info else None
            
        except Exception as e:
            return f"Error scraping LinkedIn job: {str(e)}"

