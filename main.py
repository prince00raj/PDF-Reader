from fpdf import FPDF
from datetime import datetime

# Create PDF class with better Unicode support
class HackingGuidePDF(FPDF):
    def header(self):
        if self.page_no() == 1:
            return  # No header on title page
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, 'Complete Ethical Hacking Study Guide', 0, 1, 'C')
        self.line(10, 20, 200, 20)  # Add a line under header

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

    def chapter_title(self, title):
        self.set_font('Arial', 'B', 14)
        self.set_fill_color(200, 220, 255)
        self.cell(0, 10, title, 0, 1, 'L', 1)
        self.ln(5)

    def section_title(self, title):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 8, title, 0, 1, 'L')
        self.ln(2)

    def bullet_list(self, items):
        self.set_font('Arial', '', 11)
        for item in items:
            self.cell(10)  # Indent
            self.cell(5, 6, '-', 0, 0)
            self.multi_cell(0, 6, f' {item}')
            self.ln(2)

# Create PDF
pdf = HackingGuidePDF()
pdf.add_page()
pdf.set_auto_page_break(auto=True, margin=15)

# Title Page
pdf.set_font('Arial', 'B', 24)
pdf.cell(0, 40, '', 0, 1)  # Space
pdf.cell(0, 15, 'COMPLETE ETHICAL HACKING', 0, 1, 'C')
pdf.set_font('Arial', 'B', 18)
pdf.cell(0, 15, 'Study Guide with Resources', 0, 1, 'C')
pdf.set_font('Arial', '', 14)
pdf.cell(0, 10, 'From Zero to Professional', 0, 1, 'C')
pdf.ln(20)
pdf.set_font('Arial', 'I', 12)
pdf.multi_cell(0, 8, "Important Notice: This guide is for educational purposes only. Always practice ethical hacking legally on systems you own or have explicit permission to test. Unauthorized access to computer systems is illegal.")
pdf.ln(15)
pdf.set_font('Arial', '', 10)
pdf.multi_cell(0, 8, "Generated on: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

# Table of Contents
pdf.add_page()
pdf.chapter_title('TABLE OF CONTENTS')
contents = [
    ("1. Foundation Phase (Beginner) - Resources & Path", 3),
    ("2. Intermediate Skills - Platforms & Tools", 4),
    ("3. Advanced Specialization - Deep Dive", 5),
    ("4. Professional Development - Career Path", 6),
    ("5. Legal & Ethical Framework", 7),
    ("6. Learning Roadmap Timeline", 8),
    ("7. Essential Tools Reference", 9),
    ("8. Recommended Books & Courses", 10)
]

for title, page in contents:
    pdf.cell(0, 10, f'{title} ................................... {page}', 0, 1)
    pdf.ln(2)

# Content with detailed resources
content_pages = [
    {
        'title': '1. Foundation Phase (Beginner) - Resources & Path',
        'content': """
FREE ONLINE COURSES:
- TryHackMe Beginner Path (https://tryhackme.com/path/outline/beginner)
- Cisco Networking Academy (https://www.netacad.com/)
- CS50's Introduction to Computer Science (https://cs50.harvard.edu/)
- Google IT Support Professional Certificate (Coursera)

LINUX LEARNING:
- Linux Journey (https://linuxjourney.com/) - Interactive tutorial
- OverTheWire Bandit (https://overthewire.org/wargames/bandit/) - Practical wargame
- Ubuntu Tutorials (https://ubuntu.com/tutorials)

PROGRAMMING RESOURCES:
- Codecademy Python Course (free tier)
- freeCodeCamp Python Tutorial
- Automate the Boring Stuff with Python (free book)
- W3Schools Python Reference

NETWORKING FUNDAMENTALS:
- Professor Messer Network+ Videos (YouTube)
- Packet Life Cheat Sheets
- Cisco Networking Basics

PRACTICE PLATFORMS:
- TryHackMe (free rooms)
- VulnHub basic machines
- CTFlearn beginner challenges

YOUTUBE CHANNELS:
- NetworkChuck
- John Hammond
- The Cyber Mentor
- LiveOverflow

BOOKS:
- "The Web Application Hacker's Handbook"
- "Linux Basics for Hackers"
- "Python Crash Course"
"""
    },
    {
        'title': '2. Intermediate Skills - Platforms & Tools',
        'content': """
PRACTICE PLATFORMS ($ = paid, F = free):

- Hack The Box (F/$) - https://www.hackthebox.com/
- TryHackMe (F/$) - https://tryhackme.com/
- VulnHub (F) - https://www.vulnhub.com/
- PentesterLab (F/$) - https://pentesterlab.com/
- CTFtime (F) - https://ctftime.org/ (for competitions)

WEB APPLICATION SECURITY:
- PortSwigger Web Security Academy (FREE) - https://portswigger.net/web-security
- OWASP WebGoat Project
- Burp Suite Community Edition (free)
- OWASP ZAP (free)

NETWORK PENETRATION TESTING:
- Nmap Tutorials & Documentation
- Metasploit Unleashed (free course)
- Wireshark Network Analysis
- Nessus Essentials (free version)

CERTIFICATION PATHS:
- eJPT (eLearnSecurity Junior Penetration Tester) - $200
- CompTIA Security+ - $370
- CompTIA PenTest+ - $370

CODING PRACTICE:
- LeetCode (security problems)
- HackTheBox challenges
- Coding interview preparation

COMMUNITIES:
- Reddit: r/netsec, r/cybersecurity, r/ethicalhacking
- Discord: TryHackMe, HackTheBox communities
- Stack Overflow security tags
"""
    },
    {
        'title': '3. Advanced Specialization - Deep Dive',
        'content': """
ADVANCED PLATFORMS:
- Hack The Box Pro Labs ($)
- Offensive Security Proving Grounds ($)
- Pentester Academy ($)
- SANS NetWars

BINARY EXPLOITATION:
- Exploit Education (https://exploit.education/)
- MicroCorruption CTF (embedded security)
- ROP Emporium (return-oriented programming)
- Crackmes.one (reverse engineering challenges)

MOBILE SECURITY:
- OWASP Mobile Security Testing Guide
- Android Vulnerable Apps: InsecureBankv2, DIVA
- iOS Testing Guide by OWASP
- MobSF (Mobile Security Framework)

CLOUD SECURITY:
- AWS Skill Builder (free courses)
- Azure Security Learning Path
- Google Cloud Security Courses
- CloudGoat (vulnerable AWS environment)

ADVANCED CERTIFICATIONS:
- OSCP (Offensive Security Certified Professional) - $1,499
- OSWE (Web Expert) - $1,499
- OSCE (Exploitation Expert) - $1,499
- SANS GIAC certifications ($6,000+)

RESEARCH RESOURCES:
- Google Scholar (security papers)
- arXiv security publications
- Security conference papers (Black Hat, DEF CON)
- Academic security journals
"""
    },
    {
        'title': '4. Professional Development - Career Path',
        'content': """
PORTFOLIO BUILDING:
- GitHub profile with security tools
- Write-ups on Medium or personal blog
- CTF team participation
- Open source contributions
- Conference presentations

JOB PLATFORMS:
- LinkedIn (network with recruiters)
- Indeed, Glassdoor security jobs
- AngelList for startup roles
- HackerOne for bug bounty hunters
- Cybersecurity-specific job boards

INTERVIEW PREPARATION:
- LeetCode security problems
- TryHackMe interview preparation rooms
- Mock penetration tests
- Behavioral interview practice
- Technical challenge practice

NETWORKING:
- Local BSides conferences
- DEF CON and Black Hat (virtual or in-person)
- OWASP chapter meetings
- Security meetups (Meetup.com)
- Twitter security community

CONTINUING EDUCATION:
- SANS training courses
- Offensive Security advanced courses
- Pluralsight/Cybrary advanced paths
- University cybersecurity programs
- Vendor-specific training (Cisco, Microsoft, AWS)

CAREER PATHS & SALARIES (US):
- Penetration Tester: $80,000 - $130,000
- Security Consultant: $90,000 - $150,000
- Security Engineer: $100,000 - $160,000
- Red Team Lead: $120,000 - $200,000
- Security Architect: $130,000 - $220,000
"""
    },
    {
        'title': '5. Legal & Ethical Framework',
        'content': """
LEGAL RESOURCES:
- Computer Fraud and Abuse Act (CFAA) text
- GDPR official documentation
- Local computer crime laws
- EFF (Electronic Frontier Foundation) guides
- ISC2 Code of Ethics

ETHICAL GUIDELINES:
- Obtain written permission always
- Respect scope boundaries
- Protect confidential data
- Responsible disclosure procedures
- No data destruction or theft

BUG BOUNTY PLATFORMS:
- HackerOne (https://hackerone.com/)
- Bugcrowd (https://www.bugcrowd.com/)
- Intigriti (https://www.intigriti.com/)
- OpenBugBounty (https://www.openbugbounty.org/)

RESPONSIBLE DISCLOSURE:
- Vendor security email addresses
- Disclosure timeline templates
- Proof of concept creation guidelines
- CVE assignment process
- Public disclosure best practices

LEGAL DOCUMENT TEMPLATES:
- Penetration testing agreement
- Scope of work documentation
- Non-disclosure agreement (NDA)
- Liability limitation clauses
- Report templates
"""
    },
    {
        'title': '6. Learning Roadmap Timeline',
        'content': """
MONTHS 0-3: FOUNDATIONS
- Basic Linux command line
- Networking fundamentals
- Python programming basics
- TryHackMe beginner path
- OverTheWire Bandit

MONTHS 3-6: CORE SKILLS
- Web application vulnerabilities
- Network penetration testing
- Metasploit basics
- VulnHub easy machines
- eJPT certification preparation

MONTHS 6-12: INTERMEDIATE
- Advanced web attacks
- Privilege escalation
- Active Directory attacks
- Hack The Box machines
- OSCP preparation

YEAR 1-2: ADVANCED
- Binary exploitation
- Mobile security
- Cloud security
- Red team operations
- OSCP certification

YEAR 2+: PROFESSIONAL
- Specialization choice
- Advanced certifications
- Research publications
- Conference speaking
- Mentoring others

BUDGET PLANNING:
- TryHackMe: $10/month
- Hack The Box: $20/month
- OSCP: $1,499 (exam)
- Books: $200-500/year
- Conferences: $500-2000/year
"""
    },
    {
        'title': '7. Essential Tools Reference',
        'content': """
RECONNAISSANCE:
- Nmap - Network scanning
- Recon-ng - OSINT gathering
- theHarvester - Email/domain discovery
- Shodan - Internet device search
- Maltego - Link analysis

VULNERABILITY ASSESSMENT:
- Nessus - Vulnerability scanner
- OpenVAS - Open source alternative
- Nikto - Web server scanner
- OWASP ZAP - Web app testing
- SQLmap - SQL injection

EXPLOITATION:
- Metasploit - Framework
- Burp Suite - Web testing
- Empire - Post-exploitation
- Cobalt Strike - Red team
- SQLmap - Database attacks

POST-EXPLOITATION:
- Mimikatz - Credential dumping
- BloodHound - AD analysis
- LinPEAS/LinEnum - Linux priv esc
- WinPEAS/Windows-Exploit-Suggester
- PowerShell tools

FORENSICS & ANALYSIS:
- Wireshark - Network analysis
- Volatility - Memory forensics
- Autopsy - Digital forensics
- Ghidra - Reverse engineering
- IDA Pro - Disassembler

MOBILE SECURITY:
- MobSF - Mobile app testing
- Frida - Dynamic instrumentation
- Objection - Runtime exploration
- ADB - Android debugging
- iOS App Signer
"""
    },
    {
        'title': '8. Recommended Books & Courses',
        'content': """
BEGINNER BOOKS:
- "The Web Application Hacker's Handbook" by Dafydd Stuttard
- "Linux Basics for Hackers" by OccupyTheWeb
- "Python Crash Course" by Eric Matthes
- "Network Security Assessment" by Chris McNab

INTERMEDIATE BOOKS:
- "Penetration Testing: A Hands-On Introduction" by Georgia Weidman
- "The Hacker Playbook" series by Peter Kim
- "Black Hat Python" by Justin Seitz
- "Red Team Field Manual" by Ben Clark

ADVANCED BOOKS:
- "The Art of Memory Forensics" by Michael Hale Ligh
- "Advanced Penetration Testing" by Wil Allsopp
- "Rootkits: Subverting the Windows Kernel" by Greg Hoglund
- "The Shellcoder's Handbook" by Chris Anley

ONLINE COURSES:
- TryHackMe Learning Paths ($10/month)
- Hack The Box Academy ($20/month)
- Offensive Security PEN-200 (OSCP) ($1,499)
- SANS SEC560 ($7,000+)
- Cybrary Pro ($59/month)

FREE UNIVERSITY COURSES:
- MIT Computer Security (OpenCourseWare)
- Stanford Cryptography (Coursera)
- Carnegie Mellon Security Courses
- University of Maryland Cybersecurity

CERTIFICATION PREP:
- OSCP Practice Labs (Proving Grounds)
- eJPT Preparation Course
- CISSP Study Guides
- SANS Practice Tests

RESEARCH PAPERS:
- Google Scholar (search specific topics)
- IEEE Security & Privacy
- USENIX Security Symposium
- Black Hat/DEF CON whitepapers
"""
    }
]

# Add content pages
for page in content_pages:
    pdf.add_page()
    pdf.chapter_title(page['title'])
    # Split content into sections
    sections = page['content'].strip().split('\n\n')
    for section in sections:
        if ':' in section and len(section.split(':')[0]) < 30:
            title = section.split(':')[0] + ':'
            content = section.split(':', 1)[1].strip()
            pdf.section_title(title)
            items = [item.strip() for item in content.split('\n- ')]
            if len(items) > 1:
                items = items[1:]  # Remove first empty item if exists
            pdf.bullet_list(items)
        else:
            pdf.multi_cell(0, 8, section)
        pdf.ln(3)

# Final page with disclaimer
pdf.add_page()
pdf.chapter_title('Important Legal Disclaimer')
pdf.multi_cell(0, 8, """
This guide is for educational purposes only. The skills, techniques, and resources described should only be used:

1. On systems you own and control
2. With explicit written permission from the system owner
3. In compliance with all applicable laws and regulations
4. Following ethical guidelines and professional standards
5. Within the boundaries of bug bounty programs when applicable

Unauthorized access to computer systems is illegal and punishable by law. Always practice ethical hacking within legal boundaries.

The resources mentioned may have costs associated with them. Prices are approximate and subject to change. Many platforms offer free tiers or student discounts.

This guide does not guarantee employment or certification success. Results depend on individual effort, dedication, and continuous learning.
""")

pdf.ln(10)
pdf.multi_cell(0, 8, "Generated on: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

# Save the PDF
try:
    filename = "Ethical_Hacking_Complete_Guide_With_Resources.pdf"
    pdf.output(filename)
    print(f"PDF successfully created: {filename}")
    print("This guide includes:")
    print("- 100+ learning resources")
    print("- Free and paid platform recommendations")
    print("- Certification paths and costs")
    print("- Career guidance and salary information")
    print("- Legal and ethical guidelines")
except Exception as e:
    print(f"Error creating PDF: {e}")