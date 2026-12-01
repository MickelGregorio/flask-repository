# All site content lives here. Edit this file, not the templates.

PROFILE = {
    "name": "Mickel Gregorio",
    "role": "BSIT Student | Full Stack Developer",
    "tagline": "Let’s build and solve!",
    "about": ("I’m a 3rd-year Bachelor of Science in Information Technology student with a STEM background, "
              "interested in programming, hardware, editing, and networking. As a full stack developer, I build "
              "functional systems from the front end to the back end and provide solutions to everyone’s technical "
              "problems. I also have experience managing businesses' social media and also helped with their marketing. "
              "I love learning concepts by absorbing information and applying them to create projects or solve "
              "problems. My goal in the technology industry is to earn strong certifications, build real-world "
              "systems, and contribute to the community."),
    "email": "mickelgregorio2019@gmail.com",
    "location": "Cavite, Philippines",
    "github": "https://github.com/MickelGregorio",
}

# (label, percent)
SKILLS = [
    {"name": "Programming", "rows": [("C#", 95), ("Python", 82), ("JavaScript", 83), ("Java", 85),
                                      ("HTML", 95), ("CSS", 91), ("React Native", 94), ("SQL", 90)]},
    {"name": "Tools and Platforms", "rows": [("Oracle DB", 95), ("WS 2025", 82), ("Github", 83)]},
    {"name": "Spoken Languages", "rows": [("Filipino", 100), ("English", 94)]},
    {"name": "Networking and Hardware", "rows": [("Networking", 95), ("Hardware", 82), ("Cisco", 83),
                                                 ("Troubleshooting", 85), ("PC Building", 95), ("PC Repair", 85)]},
    {"name": "Soft Skills", "rows": [("Adaptability", 95), ("Communication", 82), ("Collaboration", 83),
                                      ("Teamwork", 85), ("Problem-solving", 95), ("Time Management", 91),
                                      ("Initiative", 94), ("Client Handling", 90)]},
]

# img: screenshot in static/img/projects/   evidence: [("Label", "https://...")]
# skills: names must match the Skills page rows exactly (builds the "Used in" lines)
PROJECTS = [
    {"title": "Cavite Heritage Documentation Website", "tag": "CH", "img": "heritage.jpg",
     "purpose": "Fieldwork-based site for Cavite heritage sites, made for FEU Cavite’s Cavite Book Project 101.",
     "tools": "HTML, CSS", "skills": ["HTML", "CSS"],
     "contribution": "Designed and built the whole site myself.",
     "evidence": [("Live site", "https://heritagesitesfeuc.netlify.app/")]},
    {"title": "MVXU", "tag": "MV", "img": "mvxu.jpg",
     "purpose": "A full multi-page e-commerce site with an admin panel.",
     "tools": "HTML, CSS, JavaScript", "skills": ["HTML", "CSS"],
     "contribution": "Designed and built the whole site myself, including the admin panel.",
     "evidence": [("Live site", "https://webdevfinalsmvxu.netlify.app/")]},
    {"title": "Someday Brews", "tag": "SB", "img": "somedaybrews.jpg",
     "purpose": "Website for Someday Brews, a coffee shop with branches in Cavite and FEU Cavite student perks.",
     "tools": "HTML, CSS, JavaScript, Supabase, Render, EmailJS", "skills": ["HTML", "CSS"],
     "contribution": "Designed and built the whole site myself.",
     "evidence": [("Live site", "https://someday-brews.pages.dev/")]},
]

# img: certificate image in static/img/certs/   url: public verification page
CERTS = [
    {"title": "Claude 101", "by": "Anthropic Academy · Oct 1, 2026", "img": "claude101.jpg", "tag": "C",
     "url": "https://academy.claude.com/verify/d75b05ff8ed80fffdb04b1ef284c94a0"},
    {"title": "Introduction to AI", "by": "Google via Coursera · Aug 17, 2026", "img": "google-intro-ai.jpg", "tag": "G",
     "url": "https://www.coursera.org/account/accomplishments/verify/KKH5F3DBKIXT"},
]

AWARDS = [
    "Consistent First Honors Dean’s Lister, 1st Year – Current",
    "Division Festival of Knowledge (CPAPS) Champion, Grade 12 (MIL Category)",
    "Media and Information Literacy Top 1 Cavite, Grade 12",
    "Media and Information Literacy Top 2 Cavite, Grade 11",
    "Consistent Honor Student, Grades 7 to 12",
    "5x Computer Typing Contest Winner (Elementary to Highschool)",
]
