import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class DocGenerator:
    """Interacts with OpenAI to generate professional documentation."""
    
    def __init__(self):
        api_key = os.getenv("OPENAI_API_KEY")
        self.client = OpenAI(api_key=api_key) if api_key else None

    def generate_readme(self, parsed_data: dict) -> str:
        prompt = f"""
        You are an expert technical writer. Generate a professional README.md outline 
        based on the following code structure extracted from {parsed_data['file']}:
        
        Functions found: {parsed_data['functions']}
        Classes found: {parsed_data['classes']}
        
        Provide a clean Markdown output including: Project Title, Overview, Installation, and API Reference.
        """
        
        if not self.client:
            return self._mock_readme(parsed_data)
            
        response = self.client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2
        )
        return response.choices[0].message.content

    def _mock_readme(self, parsed_data: dict) -> str:
        """Fallback mock documentation if no API key is present."""
        return f"""# Auto-Generated Documentation
        
## Overview
Documentation generated automatically for `{parsed_data['file']}`.

## API Reference
### Functions
{chr(10).join([f"- **{f['name']}**({', '.5f}) : {f['docstring']}" for f in parsed_data['functions']])}
"""
