import os
from pydantic import BaseModel, Field
from langchain_ollama import ChatOllama
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import PromptTemplate
import fitz


class ContactInfo(BaseModel):
    email: str | None = Field(
        default=None,
        description="The candidate's email address exactly as written in the CV. examples: 'jondoh@gmail.com', 'jane.smith@company.com'. Use null if not explicitly stated."
    )
    phone: str | None = Field(
        default=None,
        description="The candidate's phone number exactly as written in the CV. examples: '+1-555-123-4567', '0123456789'. Use null if not explicitly stated."
    )
    location: str | None = Field(
        default=None,
        description="The candidate's location, city, country, or address if explicitly present.examples: 'New York, USA', 'Rabat, Morocco', 'Remote'. Use null if not explicitly stated."
    )
    github: str | None = Field(
        default=None,
        description="The candidate's GitHub profile URL or username if explicitly present. examples: 'github.com/johndoe', 'johndoe'. Use null if not explicitly stated."
    )
    linkedin: str | None = Field(
        default=None,
        description="The candidate's LinkedIn profile URL if explicitly present. examples: 'linkedin.com/in/johndoe'. Use null if not explicitly stated."
    )


class ExperienceItem(BaseModel):
    job_title: str | None = Field(
        default=None,
        description="The job title, role, or position name exactly as written. examples: 'Software Engineer', 'Data Scientist', 'Full Stack Developer'. Use null if not explicitly stated."
    )
    company: str | None = Field(
        default=None,
        description="The company, organization, or employer name exactly as written. examples: 'Google', 'Microsoft', 'Startup Inc'. Use null if not explicitly stated."
    )
    location: str | None = Field(
        default=None,
        description="The work location if explicitly stated, such as Remote, Rabat, or Morocco. examples: 'New York, USA', 'Rabat, Morocco', 'Remote'. Use null if not explicitly stated."
    )
    work_type: str | None = Field(
        default=None,
        description="The type of work if explicitly stated, such as Internship, Freelance, Full-time, Part-time, or Contract. examples: 'Internship', 'Freelance', 'Full-time', 'Part-time', 'Contract'. Use null if not explicitly stated."
    )
    start_date: str | None = Field(
        default=None,
        description="The normalized start date. Use YYYY-MM-DD, YYYY-MM, or YYYY. Use null if unclear. examples: '2020-01-15', '2019-06', '2018'."
    )
    end_date: str | None = Field(
        default=None,
        description="The normalized end date. Use null if the role is current or if the end date is missing. examples: '2021-12-31', '2020-06', '2019'."
    )
    is_current: bool | None = Field(
        default=None,
        description="True only if the CV explicitly says Present, Current, Ongoing, or equivalent. False only if the CV clearly gives an ended date. Otherwise null. examples: True if the CV says '2020 - Present', 'June 2019 - Current', or '2018 - Ongoing'. False if the CV says '2019 - 2021', 'January 2020 - June 2020', or '2018 - 2019'. Null if the CV just says '2020 -' without an end date or indication of being current."
    )
    responsibilities: list[str] = Field(
        default_factory=list,
        description="Bullet points or responsibilities explicitly listed under this work experience. examples: ['Developed a web application using React and Node.js.', 'Analyzed data to improve user engagement by 20%.']"
    )


class EducationItem(BaseModel):
    institution: str | None = Field(
        default=None,
        description="The school, university, bootcamp, or educational institution name exactly as written. examples: 'University of XYZ', 'ABC Bootcamp'. Use null if not explicitly stated."
    )
    program_or_degree: str | None = Field(
        default=None,
        description="The degree, diploma, program, field of study, or academic track exactly as written. examples: 'Bachelor of Science in Computer Science', 'Master of Business Administration'. Use null if not explicitly stated."
    )
    location: str | None = Field(
        default=None,
        description="The education location if explicitly stated. examples: 'New York, USA', 'Rabat, Morocco', 'Remote'. Use null if not explicitly stated."
    )
    start_date: str | None = Field(
        default=None,
        description="The normalized education start date. Use YYYY-MM-DD, YYYY-MM, or YYYY. Use null if unclear. examples: '2020-01-15', '2019-06', '2018'."
    )
    end_date: str | None = Field(
        default=None,
        description="The normalized education end date. Use null if the education is current or if the end date is missing. examples: '2021-12-31', '2020-06', '2019'."
    )
    is_current: bool | None = Field(
        default=None,
        description="True only if the education is explicitly current, ongoing, or marked Present. False only if clearly ended. Otherwise null. examples: True if the CV says '2020 - Present', 'June 2019 - Current', or '2018 - Ongoing'. False if the CV says '2019 - 2021', 'January 2020 - June 2020', or '2018 - 2019'. Null if the CV just says '2020 -' without an end date or indication of being current."
    )


class ProjectItem(BaseModel):
    name: str | None = Field(
        default=None,
        description="The project name exactly as written in the CV. examples: 'E-commerce Website', 'Data Analysis Dashboard'. Use null if not explicitly stated."
    )
    context: str | None = Field(
        default=None,
        description="The project context if explicitly stated, such as Hackathon, School Project, Personal Project, or Client Project. examples: 'Hackathon', 'School Project', 'Personal Project', 'Client Project'. Use null if not explicitly stated."
    )
    technologies: list[str] = Field(
        default_factory=list,
        description="Technologies explicitly associated with this project. examples: 'Python', 'React', 'SQL'. Use null if not explicitly stated."
    )
    description: list[str] = Field(
        default_factory=list,
        description="Bullet points or description lines explicitly listed under this project. examples: 'Developed a web application using React and Node.js.', 'Analyzed data to improve user engagement by 20%.' Use null if not explicitly stated."
    )


class Skills(BaseModel):
    programming_languages: list[str] = Field(
        default_factory=list,
        description="Programming languages explicitly listed in the skills section. examples: 'Python', 'JavaScript', 'Java'. Use null if not explicitly stated."
    )
    web_development: list[str] = Field(
        default_factory=list,
        description="Frontend, backend, web frameworks, web technologies, and API-related skills explicitly listed. examples: 'React', 'Node.js', 'Django'. Use null if not explicitly stated."
    )
    databases_and_tools: list[str] = Field(
        default_factory=list,
        description="Databases, developer tools, platforms, version control tools, containers, operating systems, and API tools explicitly listed. examples: 'MySQL', 'Docker', 'Git' ,'Linux' and other tools. Use null if not explicitly stated."
    )
    ai_ml: list[str] = Field(
        default_factory=list,
        description="Artificial intelligence, machine learning, data science, RAG, LLM, and related tools or concepts explicitly listed. examples: 'TensorFlow', 'PyTorch', 'scikit-learn'. Use null if not explicitly stated."
    )
    core_cs: list[str] = Field(
        default_factory=list,
        description="Computer science fundamentals explicitly listed, such as data structures, algorithms, OOP, debugging, memory management, or clean code. examples: 'Data Structures', 'Algorithms', 'OOP'. Use null if not explicitly stated."
    )


class LanguageItem(BaseModel):
    language: str | None = Field(
        default=None,
        description="The spoken or written human language explicitly listed. examples: 'English', 'French', 'Arabic'. Use null if not explicitly stated."
    )
    level: str | None = Field(
        default=None,
        description="The proficiency level exactly as written, such as Native, Intermediate, Fluent, or Beginner. examples: 'Native', 'Intermediate', 'Fluent', 'Beginner'. Use null if not explicitly stated."
    )


class CVStructure(BaseModel):
    name: str | None = Field(
        default=None,
        description="The candidate's full name exactly as written in the CV. exmples: 'John Doe', 'Jane Smith', 'Mohamed Ali'. Use null if the name is not clearly identifiable or if the CV only contains initials. example: 'J.D.'"
    )
    title: str | None = Field(
        default=None,
        description="The candidate's professional title, headline, or short role description near the top of the CV. examples: 'Software Engineer', 'Data Scientist', 'Full Stack Developer'. Use null if not explicitly stated or if it's just a generic term like 'CV' or 'Resume'."
    )
    contact: ContactInfo = Field(
        default_factory=ContactInfo,
        description="Contact information explicitly present in the CV. examples: email addresses, phone numbers, locations, GitHub profiles, LinkedIn profiles. Do not infer or add contact details that are not explicitly listed."
    )
    professional_summary: str | None = Field(
        default=None,
        description="The professional summary or profile paragraph exactly preserving the original meaning."
    )
    work_experience: list[ExperienceItem] = Field(
        default_factory=list,
        description="Professional work experience, internships, freelance work, or employment entries explicitly listed in the CV."
    )
    projects: list[ProjectItem] = Field(
        default_factory=list,
        description="Projects explicitly listed in the CV. Do not treat projects as work experience unless clearly presented as employment."
    )
    education: list[EducationItem] = Field(
        default_factory=list,
        description="Education, degrees, programs, schools, universities, bootcamps, or academic training explicitly listed."
    )
    skills: Skills = Field(
        default_factory=Skills,
        description="Skills explicitly listed or clearly mentioned in the CV."
    )
    languages: list[LanguageItem] = Field(
        default_factory=list,
        description="Human languages and proficiency levels explicitly listed in the CV."
    )
    warnings: list[str] = Field(
        default_factory=list,
        description="Warnings about unclear, conflicting, missing, or ambiguous information found during extraction."
    )


import json

class CVParserBot:
    def __init__(self,
                system_message: str = "You are a helpful assistant that extracts structured information from CVs.",
                **kwargs):
        ollama_host = os.environ.get("OLLAMA_HOST", "http://localhost:11434")
        # Enable native JSON mode in Ollama
        self.model = ChatOllama(base_url=ollama_host, format="json", **kwargs)
        self.system_message = system_message
        self.prompt = PromptTemplate.from_template(
"""{system_message}

You must extract the information from the CV text and return it as a valid JSON object matching this JSON Schema:
{schema}

CV text:
{cv_text}

JSON Output:
""")
        self.chain = self.prompt | self.model

    def change_system_message(self, new_message: str):
        self.system_message = new_message

    def parse_cv(self, cv_text: str) -> CVStructure:
        schema_str = json.dumps(CVStructure.model_json_schema(), indent=2)
        response = self.chain.invoke({
            "system_message": self.system_message,
            "cv_text": cv_text,
            "schema": schema_str,
        })
        try:
            content = response.content.strip()
            return CVStructure.model_validate_json(content)
        except Exception as e:
            print(f"Pydantic validation failed: {e}")
            try:
                data = json.loads(response.content)
                return CVStructure.model_validate(data)
            except Exception:
                return CVStructure()



def extract_text_from_pdf(pdf_path: str) -> str:
    all_pages_text = []
    with fitz.open(pdf_path) as doc:
        for page in doc:
            blocks = page.get_text("words", sort=True)
            page_text = " ".join(b[4] for b in blocks)
            all_pages_text.append(page_text)
    return "\n\n".join(all_pages_text).strip()


def extract_text_from_bytes(pdf_bytes: bytes) -> str:
    """Extract text from PDF bytes (for in-memory file uploads)."""
    all_pages_text = []
    with fitz.open(stream=pdf_bytes, filetype="pdf") as doc:
        for page in doc:
            blocks = page.get_text("words", sort=True)
            page_text = " ".join(b[4] for b in blocks)
            all_pages_text.append(page_text)
    return "\n\n".join(all_pages_text).strip()
