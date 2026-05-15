from flask import Flask, render_template

app = Flask(__name__)

# Resume data for John Doe
resume_data = {
    "name": "John Doe",
    "title": "Senior Software Engineer",
    "email": "john.doe@example.com",
    "phone": "+1 (555) 123-4567",
    "location": "Mountain View, CA",
    "summary": "Senior Software Engineer with over 10 years of experience in designing and developing scalable Java-based applications. Currently working at Google, leading high-impact projects and mentoring junior engineers. Passionate about clean code, microservices architecture, and DevOps practices.",
    "experience": [
        {
            "company": "Google",
            "position": "Senior Software Engineer",
            "duration": "2020 - Present",
            "description": "Lead development of backend microservices handling millions of requests daily. Architected and implemented distributed systems using Java, Kubernetes, and gRPC. Mentored team of 5 engineers and improved system performance by 40%."
        },
        {
            "company": "Meta (Facebook)",
            "position": "Software Engineer",
            "duration": "2017 - 2020",
            "description": "Developed and maintained Java services for user authentication and security. Implemented caching strategies using Redis, reducing latency by 60%. Collaborated with cross-functional teams to deliver features impacting 2 billion users."
        },
        {
            "company": "Amazon",
            "position": "Software Engineer",
            "duration": "2014 - 2017",
            "description": "Built scalable e-commerce backend systems using Java and AWS. Designed RESTful APIs and databases for high-traffic services. Implemented CI/CD pipelines reducing deployment time by 50%."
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
    return render_template("index.html", title="John Doe - Senior Software Engineer", resume=resume_data)
