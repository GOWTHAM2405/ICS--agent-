from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

PARAMETERS = [

    # 🎨 Branding & Design
    "Brand Theme & Colours",
    "Logo Style & Visual Identity",
    "Tagline & Brand Messaging",

    # 🌐 Website & Digital
    "Website Quality & Structure",
    "Website Load Speed & Performance",
    "Mobile Responsiveness",
    "SEO Keywords & Gaps",
    "Content Quality & Tone",

    # 📱 Social Media
    "Social Media Presence & Activity",
    "Social Media Follower Count & Engagement",

    # 🏢 Business Overview
    "Products & Services Offered",
    "Pricing Model & Strategy",
    "Years in Business & Company History",
    "Team Size & Structure",
    "Office Locations & Regions Covered",

    # 💰 Sales & Revenue
    "Estimated Annual Revenue",
    "Revenue Model (B2B / B2C / SaaS etc.)",
    "Sales Channels Used",
    "Customer Acquisition Strategy",
    "Existing Client Base & Testimonials",

    # 🏆 Competitors
    "Top 3-5 Direct Competitors",
    "Competitor Strengths vs Client Weaknesses",
    "Competitor Pricing Comparison",
    "What Competitors Do Better",
    "What Client Does Better Than Competitors",

    # 🎯 Target Audience
    "Target Audience & Demographics",
    "Customer Pain Points",
    "Buying Behavior & Decision Factors",

    # 📈 Market & Opportunities
    "Market Size & Growth Rate",
    "High Potential Regions to Target",
    "Untapped Market Areas",
    "Emerging Trends in Their Industry",
    "Partnership & Collaboration Opportunities",

    # ⚠️ Weaknesses & Risks
    "Business Weaknesses & Gaps",
    "Negative Reviews or Reputation Issues",
    "Technology Gaps vs Competitors",
    "Market Threats & Risks",

    # 📰 Latest Updates
    "Recent News & Company Updates",
    "New Product Launches or Expansions",
    "Funding & Investment History",

    # 📊 Final Score
    "Overall Digital Presence Score (out of 10)",
    "Top 3 Recommendations for Improvement",
]

def extract_company_info(transcript: str) -> dict:
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are a business analyst. Extract company info from meeting transcripts."
            },
            {
                "role": "user",
                "content": f"""
                Read this meeting transcript and extract:
                1. Company name
                2. Company website (if mentioned)
                3. Industry/domain
                4. Location

                Return ONLY in this exact format with no extra text:
                Company: <name>
                Website: <url or 'not mentioned'>
                Industry: <industry>
                Location: <location or 'not mentioned'>

                Transcript:
                {transcript}
                """
            }
        ]
    )

    info = {}
    for line in response.choices[0].message.content.strip().split("\n"):
        if ":" in line:
            key, value = line.split(":", 1)
            info[key.strip()] = value.strip()
    return info

def research_parameter(company_info: dict, parameter: str) -> str:
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are a business intelligence researcher. Give specific, factual, concrete answers."
            },
            {
                "role": "user",
                "content": f"""
                Company: {company_info.get('Company', '')}
                Website: {company_info.get('Website', '')}
                Industry: {company_info.get('Industry', '')}
                Location: {company_info.get('Location', '')}

                Research and fill this parameter with real, specific answer:
                Parameter: {parameter}

                Rules:
                - Give specific concrete answer (not vague)
                - If colours, say actual colours
                - If competitors, name actual companies
                - 2-3 sentences max
                - Be factual and direct

                Answer:
                """
            }
        ]
    )
    return response.choices[0].message.content.strip()

def run_agent(transcript: str, progress_callback=None) -> dict:
    print("🧠 Reading transcript...")
    company_info = extract_company_info(transcript)
    print(f"✅ Company identified: {company_info.get('Company')}")

    results = {
        "company_info": company_info,
        "parameters": {}
    }

    for i, parameter in enumerate(PARAMETERS):
        print(f"🔍 Researching: {parameter}...")

        if progress_callback:
            progress_callback(parameter, i + 1, len(PARAMETERS))

        answer = research_parameter(company_info, parameter)
        results["parameters"][parameter] = answer
        print(f"✅ {parameter}: {answer[:60]}...")

    print("✅ All parameters filled!")
    return results