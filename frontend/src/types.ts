export interface OtherContact {
  type: string;
  value: string;
}

export interface ContactInfo {
  email: string | null;
  phone: string | null;
  location: string | null;
  github: string | null;
  linkedin: string | null;
  portfolio: string | null;
  other_contacts: OtherContact[];
}

export interface ExperienceItem {
  job_title: string | null;
  company: string | null;
  location: string | null;
  work_type: string | null;
  start_date: string | null;
  end_date: string | null;
  is_current: boolean | null;
  duration: string | null;
  responsibilities: string[];
  achievements: string[];
  technologies_used: string[];
}

export interface EducationItem {
  institution: string | null;
  program_or_degree: string | null;
  location: string | null;
  start_date: string | null;
  end_date: string | null;
  is_current: boolean | null;
  gpa: string | null;
  honors: string[];
  relevant_coursework: string[];
}

export interface ProjectItem {
  name: string | null;
  context: string | null;
  date: string | null;
  url: string | null;
  technologies: string[];
  description: string[];
  role: string | null;
}

export interface Skills {
  programming_languages: string[];
  web_development: string[];
  databases_and_tools: string[];
  ai_ml: string[];
  core_cs: string[];
  soft_skills: string[];
  certifications: string[];
}

export interface LanguageItem {
  language: string | null;
  level: string | null;
}

export interface CVStructure {
  name: string | null;
  title: string | null;
  contact: ContactInfo;
  professional_summary: string | null;
  work_experience: ExperienceItem[];
  projects: ProjectItem[];
  education: EducationItem[];
  skills: Skills;
  languages: LanguageItem[];
  certifications: string[];
  publications: string[];
  volunteer_work: string[];
  additional_info: string | null;
  warnings: string[];
}
