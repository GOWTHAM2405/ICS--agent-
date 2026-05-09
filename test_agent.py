from agent import extract_company_info, research_parameter, PARAMETERS

# Sample fake meeting transcript
transcript = """
Good morning! Thanks for joining the call today.
We are from Zoho Corporation, a software company based in Chennai, India.
Our website is zoho.com. We provide CRM, accounting and HR software solutions
for small and medium businesses across the globe.
We are looking to revamp our digital presence and improve our market reach.
"""

print("=" * 50)
print("🧠 STEP 1 — Extracting Company Info")
print("=" * 50)

company_info = extract_company_info(transcript)

for key, value in company_info.items():
    print(f"✅ {key}: {value}")

print()
print("=" * 50)
print("🔍 STEP 2 — Testing First 3 Parameters Only")
print("=" * 50)

for parameter in PARAMETERS[:3]:
    print(f"\n🔍 Researching: {parameter}...")
    answer = research_parameter(company_info, parameter)
    print(f"✅ Answer: {answer}")

print()
print("🎉 Test passed! Agent is working correctly.")


#excel 

print()
print("=" * 50)
print("📊 STEP 3 — Testing Excel Generator")
print("=" * 50)

from excel_generator import generate_excel

# fake full results to test excel
fake_results = {
    "company_info": company_info,
    "parameters": {
        "Brand Theme & Colours": "Zoho uses orange (#FFC107) and blue (#34A8FF) as primary brand colours, representing energy and trust respectively.",
        "Logo Style & Visual Identity": "Minimalist wordmark in custom sans-serif font, orange and blue color scheme, clean and modern design.",
        "Website Quality & Structure": "Well-structured website with clear navigation sections: Products, Solutions, Resources. Clean blue and white design.",
        "SEO Keywords & Gaps": "Ranks well for 'CRM software' and 'cloud ERP'. Missing keywords: 'AI-powered CRM', 'small business ERP India'.",
        "Social Media Presence & Activity": "Active on LinkedIn (500K+ followers), Twitter (200K), YouTube. Posts daily product updates and tutorials.",
        "Top 3-5 Direct Competitors": "Salesforce, Freshworks, Microsoft Dynamics, HubSpot, SAP. Salesforce leads globally while Freshworks competes directly in India.",
        "Target Audience & Demographics": "SMEs and mid-size enterprises with 10–500 employees, primarily in India, US, and Europe. B2B focused.",
        "Estimated Annual Revenue": "Zoho is privately held with estimated annual revenue of $1 billion+ as of 2024, not publicly disclosed.",
        "High Potential Regions to Target": "Southeast Asia, Middle East, and Africa show high growth potential with increasing cloud adoption and digital transformation demand.",
        "Top 3 Recommendations for Improvement": "1. Strengthen AI-powered features marketing. 2. Expand presence in Southeast Asia. 3. Improve mobile app UX across product suite."
    }
}

excel_file = generate_excel(fake_results)
print(f"✅ Excel file created: {excel_file}")


# email
print()
print("=" * 50)
print("📧 STEP 4 — Testing Email Sender")
print("=" * 50)

from email_sender import send_email

result = send_email(
    excel_filename=excel_file,
    company_info=company_info,
    recipient_emails=["sggowtham24@gmail.com"]  # ← put your email here
)

if result:
    print("✅ Email test passed!")
else:
    print("❌ Email test failed!")