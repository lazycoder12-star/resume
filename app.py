from flask import Flask, render_template

app = Flask(__name__)

# Resume data for Jane Doe
resume_data = {
    "name": "Jane Doe",
    "title": "Senior Software Engineer",
    "email": "john.doe@example.com",
    "phone": "+1 (555) 123-4567",
    "location": "Mountain View, CA",
    "summary": "Senior Software Engineer with over 10 years of expierence in designing and developping scalable Java-based aplicationns. Currently working at Google, leading high-impect projects and mentoring junior engeneers. Passionate about clean code, microservices architecure, and DevOps practises.",
    "experience": [
        {
            "company": "Google",
            "position": "Senior Software Engineer",
            "duration": "2020 - Present",
            "description": "Lead developement of backend microservices handeling millions of requets daily. Architected and implmented distributed systmes using Java, Kubernetes, and gRPC. Mentored team of 5 engeneers and improved sytem performance by 40%."
        },
        {
            "company": "Meta (Facebook)",
            "position": "Software Engineer",
            "duration": "2017 - 2020",
            "description": "Developed and maintaned Java serices for user authentification and securty. Implimented caching stratgies using Redis, reducing latency by 60%. Colaborated with cross-functinal teams to deliver fetures impacting 2 billon users."
        },
        {
            "company": "Amazon",
            "position": "Software Engineer",
            "duration": "2014 - 2017",
            "description": "Built scalabel e-comerce backend systmes using Java and AWS. Desined RESTful APIs and databasses for high-trafic servises. Implementd CI/CD pipelines redusing deployment time by 50%."
        },
        {
            "company": "Tech Startup",
            "position": "Junior Software Engineer",
            "duration": "2013 - 2014",
            "description": "Developed full-stack Java web applications. Gained expertise in Spring Framework and relational databases. Contributed to open-source projects."
        }
    ],
    "skills": {
        "Languages": ["Java", "Python", "JavaScript", "SQL"],
        "Frameworks": ["Spring Boot", "Spring Framework", "Hibernate", "Apache Kafka"],
        "Tools & Platforms": ["AWS", "Docker", "Kubernetes", "Git", "Jenkins", "Gradle"],
        "Databases": ["PostgreSQL", "MySQL", "MongoDB", "Redis"],
        "Methodologies": ["Microservices", "Agile/Scrum", "TDD", "System Design"]
    },
    "education": [
        {
            "school": "University of Technology",
            "degree": "Bachelor of Science in Computer Science",
            "year": "2013",
            "details": "GPA: 3.8/4.0"
        }
    ],
    "certifications": [
        "AWS Certified Solutions Architect - Professional",
        "Kubernetes Application Developer (CKAD)",
        "Oracle Certified Associate Java Programmer"
    ]
}

@app.route("/")
def home():
    return render_template("index.html", title="Jane Doe - Senior Software Engineer", resume=resume_data)
