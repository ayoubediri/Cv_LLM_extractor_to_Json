import os
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel
import json_structure
import json
import pymupdf4llm


class CVParserBot:
    def __init__(self, **kwargs):
        ollama_host = os.environ.get("OLLAMA_HOST", "http://localhost:11434")
        model_name = os.environ.get("OLLAMA_MODEL", "llama3.2:latest")
        temperature = kwargs.pop("temperature", 0.0)
        num_ctx = kwargs.pop("num_ctx", 8192)
        
        self.model = ChatOllama(
            base_url=ollama_host,
            model=model_name,
            temperature=temperature,
            num_ctx=num_ctx,
            **kwargs
        )
    
    def make_runnable_extractor(self, schema: BaseModel):
        """Create a runnable chain for extracting data matching the schema."""
        model_with_output = self.model.with_structured_output(schema)
        return json_structure.PROMPT_TEMPLATE | model_with_output
    
    def parse_part_cv(self, cv_text: str, schema: BaseModel, system_message: str) -> BaseModel:
        """Parse a specific part of the CV text using the provided schema."""
        chain = self.make_runnable_extractor(schema)
        return chain.invoke({
            "system_message": system_message,
            "schema": json.dumps(schema.model_json_schema(), indent=2),
            "cv_text": cv_text,
        })
    
    def parse_cv(self, cv_text: str) -> json_structure.CVStructure:
        """Parse the CV part by part for better accuracy."""
        try:
            name_title = self._extract_field(cv_text, json_structure.NameAndTitle, json_structure.SYSTEM_MESSAGES.get("name_and_title", ""))
            prof_summary = self._extract_field(cv_text, json_structure.ProfessionalSummary, json_structure.SYSTEM_MESSAGES.get("professional_summary", ""))
            
            return json_structure.CVStructure(
                name=name_title.name,
                title=name_title.title,
                contact=self._extract_field(cv_text, json_structure.ContactInfo, json_structure.SYSTEM_MESSAGES.get("contact_info", "")),
                professional_summary=prof_summary.value,
                work_experience=self._extract_list_field(cv_text, json_structure.ExperienceItem, json_structure.SYSTEM_MESSAGES.get("experience", "")),
                education=self._extract_list_field(cv_text, json_structure.EducationItem, json_structure.SYSTEM_MESSAGES.get("education", "")),
                projects=self._extract_list_field(cv_text, json_structure.ProjectItem, json_structure.SYSTEM_MESSAGES.get("projects", "")),
                skills=self._extract_field(cv_text, json_structure.Skills, json_structure.SYSTEM_MESSAGES.get("skills", "")),
                languages=self._extract_list_field(cv_text, json_structure.LanguageItem, json_structure.SYSTEM_MESSAGES.get("languages", "")),
                certifications=self._extract_string_list(cv_text, json_structure.SYSTEM_MESSAGES.get("certifications", "")),
                publications=self._extract_string_list(cv_text, json_structure.SYSTEM_MESSAGES.get("publications", "")),
                volunteer_work=self._extract_string_list(cv_text, json_structure.SYSTEM_MESSAGES.get("volunteer_work", "")),
                warnings=[]
            )
        except Exception as e:
            raise RuntimeError(f"Failed to parse CV: {e}") from e
    
    def _extract_field(self, cv_text: str, schema: BaseModel, system_message: str) -> BaseModel:
        """Generic extraction for single schema object."""
        try:
            return self.parse_part_cv(cv_text, schema, system_message)
        except:
            return schema()
    
    def _extract_list_field(self, cv_text: str, item_schema: type, system_message: str) -> list:
        """Generic extraction for list of items."""
        try:
            from pydantic import Field, create_model
            ListWrapper = create_model('ListWrapper', items=(list[item_schema], Field(default_factory=list)))
            result = self.parse_part_cv(cv_text, ListWrapper, system_message)
            return result.items
        except:
            return []
    
    def _extract_string_list(self, cv_text: str, system_message: str) -> list[str]:
        """Generic extraction for list of strings."""
        try:
            from pydantic import BaseModel, Field
            class StringList(BaseModel):
                items: list[str] = Field(default_factory=list)
            result = self.parse_part_cv(cv_text, StringList, system_message)
            return result.items
        except:
            return []


def extract_text_from_pdf(pdf_path: str) -> str:
    """Extract text from a PDF file using pymupdf4llm for better handling of complex PDFs."""
    try:
        text = pymupdf4llm.to_markdown(pdf_path)
        return text
    except Exception as e:
        print(f"Error extracting text from PDF: {e}")
        return ""


def extract_text_from_bytes(pdf_bytes: bytes) -> str:
    """Extract text from PDF bytes by writing to a temporary file."""
    try:
        import tempfile
        import os as os_module

        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tmp:
            tmp.write(pdf_bytes)
            tmp.flush()
            tmp_path = tmp.name
        
        try:
            return extract_text_from_pdf(tmp_path)
        finally:
            if os_module.path.exists(tmp_path):
                os_module.remove(tmp_path)
    except Exception as e:
        print(f"Error extracting text from PDF bytes: {e}")
        return ""
    
