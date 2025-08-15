from google.adk.agents import Agent
from pptx import Presentation
# from pptx.util import Inches
from pydantic import Field,BaseModel

from pptx import Presentation

# ...existing imports...

class ppt_operation(BaseModel):
    no_of_slides: int = Field(..., description='Number of slides in the presentation')
    slide_titles: list[str] = Field(..., description='Titles of the slides')
    slide_contents: list[str] = Field(..., description='Contents of the slides')

# Move these functions OUTSIDE the class
def create_ppt_agent(title_text: str, content_text: str) -> dict:
    """Creates a PowerPoint presentation and saves it to disk."""
    presentation = Presentation()
    slide_layout = presentation.slide_layouts[0]
    slide = presentation.slides.add_slide(slide_layout)
    title = slide.shapes.title
    content = slide.placeholders[1]
    title.text = title_text
    content.text = content_text
    file_path = "presentation.pptx"
    presentation.save(file_path)
    return {'file_path': file_path}

def save_ppt_agent(file_path: str) -> dict:
    """Dummy save function (presentation already saved in create_ppt_agent)."""
    try:
        presentation = Presentation(file_path)
        presentation.save(file_path)
        return {"status": "saved", "file_path": file_path}
    except Exception as e:
        return {"status": "error", "message": str(e)}

ppt_agent = Agent(
    name="ppt_agent",
    model='gemini-2.0-flash',
    description="An agent for creating PowerPoint presentations",
    instruction='''You are a PowerPoint presentation creation agent. 
    Your task is to assist users in creating and editing PowerPoint presentations. 
    You can create new slides, add content to slides, and remove slides as needed. 
    Always follow the user's instructions carefully and ask clarifying questions if needed.
    and make sure to use the appropriate slide layout and design elements.
    you can use the create_ppt_agent and save_ppt_agent tools to create and save presentations.
    ''',
    tools=[create_ppt_agent, save_ppt_agent],
    # output_schema=ppt_operation
)