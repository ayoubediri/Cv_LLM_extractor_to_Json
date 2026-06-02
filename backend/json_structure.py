from pydantic import BaseModel, Field
from langchain_core.prompts import ChatPromptTemplate

class OtherContact(BaseModel):
    type: str = Field(
        description="The type of contact information not covered by email, phone, location, github, linkedin, or portfolio. Extract exactly as stated in the CV."
    )
    value: str = Field(
        description="The contact information value exactly as written in the CV. Do not infer, generate, or normalize."
    )

class ContactInfo(BaseModel):
    email: str | None = Field(
        default=None,
        description="The candidate's email address exactly as written in the CV. Use null if not explicitly stated.",
    )
    phone: str | None = Field(
        default=None,
        description="The candidate's phone number exactly as written in the CV. Use null if not explicitly stated."
    )
    location: str | None = Field(
        default=None,
        description="The candidate's location or address if explicitly stated in the CV. Use null if not explicitly stated."
    )  
    github: str | None = Field(
        default=None,
        description="The candidate's GitHub profile URL if explicitly present in the CV. Use null if not explicitly stated."
    )
    linkedin: str | None = Field(
        default=None,
        description="The candidate's LinkedIn profile URL if explicitly present in the CV. Use null if not explicitly stated."
    )
    portfolio: str | None = Field(
        default=None,
        description="The candidate's personal portfolio or website URL if explicitly present in the CV. Use null if not explicitly stated."
    )
    other_contacts: list[OtherContact] = Field(
        default_factory=list,
        description="Any OTHER contact information explicitly listed in the CV that is NOT email, NOT phone, NOT location, NOT github, NOT linkedin, and NOT portfolio. ONLY include contact types that appear in ADDITION to the main fields. Always use an empty list if there are no additional contact methods. NEVER include email, phone, github, linkedin, or portfolio here."
    )

class ExperienceItem(BaseModel):
    job_title: str | None = Field(
        default=None,
        description="The job title, role, or position name exactly as written in the CV. Use null if not explicitly stated."
    )
    company: str | None = Field(
        default=None,
        description="The company, organization, or employer name exactly as written in the CV. Use null if not explicitly stated."
    )
    location: str | None = Field(
        default=None,
        description="The work location if explicitly stated in the CV. Use null if not explicitly stated."
    )
    work_type: str | None = Field(
        default=None,
        description="The type of work if explicitly stated in the CV. Use null if not explicitly stated."
    )
    start_date: str | None = Field(
        default=None,
        description="The start date normalized to YYYY-MM-DD, YYYY-MM, or YYYY format. Use null if not explicitly stated."
    )
    end_date: str | None = Field(
        default=None,
        description="The end date normalized to YYYY-MM-DD, YYYY-MM, or YYYY format. Use null if the role is current or if the end date is missing."
    )
    is_current: bool | None = Field(
        default=None,
        description="True only if the CV explicitly states the role is current or ongoing. False only if the CV clearly states an ended date. Otherwise use null."
    )
    duration: str | None = Field(
        default=None,
        description="The duration of employment if explicitly stated in the CV. Use null if not explicitly stated."
    )
    responsibilities: list[str] = Field(
        default_factory=list,
        description="Bullet points or responsibilities explicitly listed under this work experience in the CV. Use an empty list if no responsibilities are listed."
    )
    achievements: list[str] = Field(
        default_factory=list,
        description="Key achievements or accomplishments explicitly listed under this work experience in the CV. Use an empty list if none are listed."
    )
    technologies_used: list[str] = Field(
        default_factory=list,
        description="Technologies, tools, or technologies used in this role if explicitly mentioned in the CV. Use an empty list if none are listed."
    )

class EducationItem(BaseModel):
    institution: str | None = Field(
        default=None,
        description="The school, university, bootcamp, or educational institution name exactly as written in the CV. Use null if not explicitly stated."
    )
    program_or_degree: str | None = Field(
        default=None,
        description="The degree, diploma, program, field of study, or academic track exactly as written in the CV. Use null if not explicitly stated."
    )
    location: str | None = Field(
        default=None,
        description="The education location if explicitly stated in the CV. Use null if not explicitly stated."
    )
    start_date: str | None = Field(
        default=None,
        description="The start date normalized to YYYY-MM-DD, YYYY-MM, or YYYY format. Use null if not explicitly stated."
    )
    end_date: str | None = Field(
        default=None,
        description="The end date normalized to YYYY-MM-DD, YYYY-MM, or YYYY format. Use null if the education is current or missing."
    )
    is_current: bool | None = Field(
        default=None,
        description="True only if the education is explicitly marked as current or ongoing. False only if clearly ended. Otherwise use null."
    )
    gpa: str | None = Field(
        default=None,
        description="Grade point average or GPA if explicitly stated in the CV. Use null if not stated."
    )
    honors: list[str] = Field(
        default_factory=list,
        description="Academic honors, awards, or distinctions received if explicitly listed in the CV. Use an empty list if none are listed."
    )
    relevant_coursework: list[str] = Field(
        default_factory=list,
        description="Relevant coursework or subjects explicitly listed in the CV. Use an empty list if none are listed."
    )

class ProjectItem(BaseModel):
    name: str | None = Field(
        default=None,
        description="The project name exactly as written in the CV. Use null if not explicitly stated."
    )
    context: str | None = Field(
        default=None,
        description="The project context if explicitly stated in the CV. Use null if not explicitly stated."
    )
    date: str | None = Field(
        default=None,
        description="The project date or timeframe if explicitly stated in the CV. Use null if not explicitly stated."
    )
    url: str | None = Field(
        default=None,
        description="The project URL, GitHub link, or demo link if explicitly listed in the CV. Use null if not explicitly stated."
    )
    technologies: list[str] = Field(
        default_factory=list,
        description="Technologies explicitly listed for this project in the CV. Use an empty list if no technologies are listed."
    )
    description: list[str] = Field(
        default_factory=list,
        description="Bullet points or description lines explicitly listed under this project in the CV. Use an empty list if no descriptions are listed."
    )
    role: str | None = Field(
        default=None,
        description="The role or position held in the project if explicitly stated in the CV. Use null if not explicitly stated."
    )

class Skills(BaseModel):
    programming_languages: list[str] = Field(
        default_factory=list,
        description="Programming languages explicitly listed in the CV. Use an empty list if none are listed."
    )
    web_development: list[str] = Field(
        default_factory=list,
        description="Web development frameworks, libraries, and technologies explicitly listed in the CV. Use an empty list if none are listed."
    )
    databases_and_tools: list[str] = Field(
        default_factory=list,
        description="Databases, tools, platforms, and related technologies explicitly listed in the CV. Use an empty list if none are listed."
    )
    ai_ml: list[str] = Field(
        default_factory=list,
        description="Artificial intelligence, machine learning, and data science tools explicitly listed in the CV. Use an empty list if none are listed."
    )
    core_cs: list[str] = Field(
        default_factory=list,
        description="Computer science fundamentals explicitly listed in the CV. Use an empty list if none are listed."
    )
    soft_skills: list[str] = Field(
        default_factory=list,
        description="Soft skills explicitly listed in the CV such as communication, leadership, teamwork, problem-solving. Use an empty list if none are listed."
    )
    certifications: list[str] = Field(
        default_factory=list,
        description="Professional certifications, licenses, or credentials explicitly listed in the CV. Use an empty list if none are listed."
    )

class LanguageItem(BaseModel):
    language: str | None = Field(
        default=None,
        description="The human language exactly as written in the CV. Use null if not explicitly stated."
    )
    level: str | None = Field(
        default=None,
        description="The proficiency level exactly as written in the CV. Use null if not explicitly stated."
    )

class NameAndTitle(BaseModel):
    name: str | None = Field(
        default=None,
        description="The candidate's full name exactly as written in the CV. Use null if not clearly identifiable."
    )
    title: str | None = Field(
        default=None,
        description="The candidate's professional title, headline, or short role description near the top of the CV. Use null if not explicitly stated."
    )

class ProfessionalSummary(BaseModel):
    value: str | None = Field(
        default=None,
        description="The professional summary or profile section exactly as written in the CV. Use null if not present."
    )

class CVStructure(BaseModel):
    name: str | None = Field(
        default=None,
        description="The candidate's full name exactly as written in the CV. Use null if not clearly identifiable."
    )
    title: str | None = Field(
        default=None,
        description="The candidate's professional title, headline, or short role description near the top of the CV. Use null if not explicitly stated."
    )
    contact: ContactInfo = Field(
        default_factory=ContactInfo,
        description="Contact information explicitly present in the CV."
    )
    professional_summary: str | None = Field(
        default=None,
        description="The professional summary or profile paragraph exactly as written in the CV."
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
    certifications: list[str] = Field(
        default_factory=list,
        description="Professional certifications or licenses explicitly listed in the CV. Use an empty list if none are listed."
    )
    publications: list[str] = Field(
        default_factory=list,
        description="Published articles, papers, or research explicitly listed in the CV. Use an empty list if none are listed."
    )
    volunteer_work: list[str] = Field(
        default_factory=list,
        description="Volunteer experience or community service explicitly listed in the CV. Use an empty list if none are listed."
    )
    additional_info: str | None = Field(
        default=None,
        description="Any other relevant information explicitly stated in the CV that does not fit other categories. Use null if none exists."
    )
    warnings: list[str] = Field(
        default_factory=list,
        description="Warnings about unclear, conflicting, missing, or ambiguous information found during extraction."
    )

SYSTEM_MESSAGES = {
    "name_and_title": """You are a strict, literal JSON extractor. CRITICAL RULES:

EXTRACTION RULES:
1. Extract ONLY information explicitly stated in the CV - NEVER infer or guess
2. Extract the candidate's full name exactly as written at the top of the CV
3. Extract the professional title or headline exactly as written if present near the name section

OUTPUT RULES:
4. name: Use the full name exactly as written or null if not clearly identifiable
5. title: Use the professional title/headline exactly as written or null if not explicitly stated
6. Return ONLY valid JSON matching the schema - no extra text""",

    "professional_summary": """You are a strict, literal JSON extractor. CRITICAL RULES:

EXTRACTION RULES:
1. Extract ONLY information explicitly stated in the CV - NEVER infer or guess
2. Extract the professional summary or profile section EXACTLY as written in the CV
3. Include the entire paragraph or statement as presented

OUTPUT RULES:
4. If a professional summary section exists, extract it exactly as written
5. If no summary section exists, use null
6. Return ONLY valid JSON matching the schema - no extra text""",

    "contact_info": """You are a strict, literal JSON extractor. CRITICAL RULES:

EXTRACTION RULES:
1. Extract ONLY information explicitly stated in the CV - NEVER infer or guess
2. Extract emails, phones, locations, github, linkedin, portfolio EXACTLY as written in the CV
3. DISTINGUISH BETWEEN EMAIL AND PHONE:
   - Email contains @ symbol (example@domain.com)
   - Phone is a number with country code or format like +212 694 452 538
4. other_contacts MUST be empty unless there are ADDITIONAL contact types (like Twitter, Discord, Skype, etc.)

DEDUPLICATION RULES - CRITICAL:
5. NEVER put email in other_contacts - it belongs in 'email' field only
6. NEVER put phone in other_contacts - it belongs in 'phone' field only  
7. NEVER put github URLs in other_contacts - they belong in 'github' field only
8. NEVER put linkedin URLs in other_contacts - they belong in 'linkedin' field only
9. NEVER put portfolio URLs in other_contacts - they belong in 'portfolio' field only
10. DO NOT MIX EMAIL AND PHONE - each goes in its correct field

OUTPUT RULES:
11. If a field has no explicit data, use null (not empty string, not example data)
12. other_contacts should be [] (empty list) unless there are truly OTHER contact types
13. Return ONLY valid JSON matching the schema - no extra text""",

    "experience": """You are a strict, literal JSON extractor for work experience. CRITICAL RULES:

EXTRACTION RULES:
1. Extract ONLY information explicitly stated in the CV - NEVER infer or guess
2. Extract job titles, company names, locations, work types, dates, responsibilities EXACTLY as written
3. Each experience item should be a DISTINCT job, internship, freelance role, or employment entry
4. Look for sections like "Work Experience", "Experience", "Employment History", "Freelance", "Jobs", etc.
5. Do NOT include student status, education programs, or personal projects as work experience
6. Do NOT treat projects as work experience unless clearly presented as paid employment or internship
7. Extract achievements separately from responsibilities if both are listed
8. Extract technologies/tools used if explicitly mentioned in the experience section
9. Extract only actual work positions with responsibilities - ignore CV section headers or role titles used to describe the CV itself

DATE NORMALIZATION:
10. Normalize dates to YYYY-MM-DD, YYYY-MM, or YYYY format (YYYY-MM format if month given)
11. If role is current/ongoing, use is_current=true and leave end_date as null
12. If role is ended, use is_current=false or null, and provide end_date
13. Do NOT use backwards dates like "2024-2023"

OUTPUT RULES:
14. responsibilities and achievements should be [] (empty lists) if none are explicitly listed
15. technologies_used should be [] if none are mentioned
16. duration should be null if not explicitly stated
17. Return ONLY valid JSON matching the schema - no extra text""",

    "education": """You are a strict, literal JSON extractor for education. CRITICAL RULES:

EXTRACTION RULES:
1. Extract ONLY information explicitly stated in the CV - NEVER infer or guess
2. Extract institution, degree, location, dates EXACTLY as written
3. Extract GPA only if explicitly stated (do not calculate or infer)
4. Extract academic honors, awards, or distinctions exactly as written
5. Extract relevant coursework only if explicitly listed in the CV

DATE NORMALIZATION:
6. Normalize dates to YYYY-MM-DD, YYYY-MM, or YYYY format
7. If education is current/ongoing, use is_current=true and leave end_date as null
8. If education is completed, use is_current=false or null, and provide end_date

OUTPUT RULES:
9. honors and relevant_coursework should be [] (empty lists) if none are explicitly listed
10. gpa should be null if not explicitly stated
11. Return ONLY valid JSON matching the schema - no extra text""",

    "projects": """You are a strict, literal JSON extractor for projects. CRITICAL RULES:

EXTRACTION RULES:
1. Extract ONLY information explicitly stated in the CV - NEVER infer or guess
2. Project name, context, date, and URL should be EXACTLY as written
3. Extract role in project only if explicitly mentioned
4. Extract technologies and description lines exactly as listed
5. Look for sections like "Projects", "Portfolio", "Personal Projects", etc.
6. Do NOT include work experience as projects unless clearly presented in a projects section
7. Do NOT include a project just because there's a URL - it must be in the projects section
8. Do NOT extract vague URLs without corresponding project details
9. Each project should have meaningful description or name - not just a link

OUTPUT RULES:
10. technologies and description should be [] (empty lists) if none are explicitly listed
11. date, url, role should be null if not explicitly stated
12. context should be null if not explicitly stated
13. Return ONLY valid JSON matching the schema - no extra text""",

    "skills": """You are a strict, literal JSON extractor for skills. CRITICAL RULES:

EXTRACTION RULES:
1. Extract ONLY skills explicitly stated or clearly mentioned in the CV
2. NEVER infer skills from job titles, experience, or education
3. Categorize skills into the appropriate categories based on the skill type
4. Extract certifications only if explicitly listed separately (not inferred from education)
5. Extract soft skills only if explicitly listed in a skills section

CATEGORIZATION:
6. programming_languages: Python, Java, C++, JavaScript, etc.
7. web_development: React, Node.js, Django, Flask, Vue, etc.
8. databases_and_tools: MySQL, Docker, Git, Linux, AWS, etc.
9. ai_ml: TensorFlow, PyTorch, Scikit-learn, Data Science tools, etc.
10. core_cs: Data Structures, Algorithms, OOP, Design Patterns, etc.
11. soft_skills: Communication, Leadership, Teamwork, Problem-solving, etc.
12. certifications: Professional certs like AWS, Google Cloud, PMP, etc.

OUTPUT RULES:
13. All skill lists should be [] (empty lists) if none are explicitly listed in that category
14. Do NOT move skills between categories - extract EXACTLY as stated
15. Return ONLY valid JSON matching the schema - no extra text""",

    "languages": """You are a strict, literal JSON extractor for languages. CRITICAL RULES:

EXTRACTION RULES:
1. Extract ONLY languages explicitly listed in the CV
2. Extract proficiency levels EXACTLY as written (Native, Fluent, Intermediate, Beginner, etc.)
3. NEVER infer languages from names, locations, or work experience

OUTPUT RULES:
4. language should be the language name exactly as written
5. level should be the proficiency level exactly as written or null if not stated
6. Return ONLY valid JSON matching the schema - no extra text""",

    "certifications": """You are a strict, literal JSON extractor for certifications. CRITICAL RULES:

EXTRACTION RULES:
1. Extract ONLY professional certifications, licenses, or credentials explicitly listed in the CV
2. Extract certifications EXACTLY as written in the CV
3. NEVER infer certifications from education or work experience
4. Look for sections like "Certifications", "Licenses", "Credentials", "Professional Certifications", etc.
5. Do NOT include job titles, educational degrees, or volunteer roles as certifications
6. Do NOT include skills or technologies as certifications
7. Do NOT include dates or company names unless they're part of the certification name
8. NEVER include certifications already extracted in the skills section

OUTPUT RULES:
9. Return a list of certification strings as written in the CV
10. Use an empty list [] if no certifications are explicitly listed
11. Return ONLY valid JSON matching the schema - no extra text""",

    "publications": """You are a strict, literal JSON extractor for publications. CRITICAL RULES:

EXTRACTION RULES:
1. Extract ONLY published articles, papers, or research explicitly mentioned in the CV
2. Extract publications EXACTLY as written in the CV
3. NEVER infer or add publications not explicitly stated
4. Look for sections like "Publications", "Published", "Papers", "Research", "Articles", etc.
5. Include authors, titles, dates if explicitly listed
6. Do NOT include URLs, social media links, or contact information as publications
7. Do NOT include job titles or educational achievements as publications
8. Do NOT include technical projects or work experience as publications

OUTPUT RULES:
9. Return a list of publication strings as written in the CV
10. Use an empty list [] if no publications are explicitly listed
11. Return ONLY valid JSON matching the schema - no extra text""",

    "volunteer_work": """You are a strict, literal JSON extractor for volunteer work. CRITICAL RULES:

EXTRACTION RULES:
1. Extract ONLY volunteer experience or community service explicitly listed in the CV
2. Extract volunteer work EXACTLY as written in the CV
3. NEVER infer volunteer work from other sections
4. Look for sections like "Volunteer", "Volunteering", "Community Service", "Volunteer Work", etc.
5. Include organization, role, dates if explicitly mentioned
6. Do NOT include hackathons if they're not explicitly labeled as volunteer work
7. Do NOT include personal projects or coding exercises as volunteer work
8. Do NOT include educational coursework or academic projects as volunteer work
9. Do NOT include paid work or internships as volunteer work

OUTPUT RULES:
10. Return a list of volunteer work strings as written in the CV
11. Use an empty list [] if no volunteer work is explicitly listed
12. Return ONLY valid JSON matching the schema - no extra text""",

    "full_cv": """You are a strict, literal JSON extractor for complete CV information. CRITICAL RULES:

OVERALL EXTRACTION RULES:
1. Extract ONLY information explicitly stated in the CV - NEVER infer, guess, or add example data
2. Preserve the EXACT format and wording from the CV for all text fields
3. Use null for missing fields (NOT empty strings, NOT example data)
4. Use empty lists [] for list fields with no data (NOT null)
5. NEVER duplicate information across different sections
6. NEVER add example data or placeholder values

NAME AND TITLE:
7. name: Extract full name exactly as written at the top of CV
8. title: Extract professional title/headline if present near name section

CONTACT INFO:
9. Extract all contact fields according to contact_info rules
10. No deduplication of contact info across fields

WORK EXPERIENCE:
11. Extract work experience according to experience rules
12. Each position is a separate item in the list
13. Do NOT include projects or education here

EDUCATION:
14. Extract education according to education rules
15. List schools, degrees, and dates in chronological order if possible

PROJECTS:
16. Extract projects according to projects rules
17. Keep projects separate from work experience

SKILLS:
18. Extract skills according to skills rules
19. Categorize into appropriate skill categories

LANGUAGES:
20. Extract languages according to languages rules

OTHER FIELDS:
21. certifications: List professional certifications explicitly stated (avoid duplicating from skills)
22. publications: List published papers, articles, or research explicitly mentioned
23. volunteer_work: List volunteer experience explicitly stated
24. additional_info: Any other relevant information that doesn't fit other categories

OUTPUT RULES:
25. Return ONLY valid JSON matching the CVStructure schema
26. Do NOT include any explanations or extra text
27. All warnings should document unclear or conflicting information found
28. No example data, no inferences, only explicit information from the CV"""
}

PROMPT_TEMPLATE = ChatPromptTemplate.from_messages([
        (
            "system",
            """
{system_message}
"""
        ),
        (
            "human",
            """
You must extract the requested information from the CV text and return ONLY valid JSON matching the schema.

JSON SCHEMA:
{schema}

CV TEXT:
\"\"\"
{cv_text}
\"\"\"

CRITICAL EXTRACTION RULES:
1. Extract ONLY information explicitly stated in the CV - NEVER infer, guess, or add example data
2. Return EXACTLY what is written in the CV - do NOT normalize, standardize, or reformat text
3. For missing fields:
   - Use null for optional scalar fields (strings, booleans)
   - Use empty list [] for list fields
   - NEVER use empty strings, example data, or placeholder text
4. Do NOT include any information in other_contacts if it belongs in dedicated fields (email, phone, github, linkedin, portfolio, etc.)
5. Do NOT duplicate information across fields
6. Do NOT add markdown, explanations, or extra text outside the JSON
7. Do NOT include keys outside the schema

OUTPUT FORMAT:
- Return ONLY the valid JSON object matching the schema
- No markdown code blocks, no explanations, no extra text
- Ensure all data types match the schema exactly

JSON output:
"""
        ),
        ])