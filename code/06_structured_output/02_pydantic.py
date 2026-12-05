from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field

load_dotenv()

model = init_chat_model("mistralai:open-mistral-nemo", temperature=0)

"""BaseModel: we decide the fields and types"""
class UserProfile(BaseModel):
    name: str = Field(description="Full name of the user")
    age: int = Field(description="Age in years as an integer")
    is_student: bool = Field(description="True if the person is studying, else False")
    skills: list[str] = Field(description="List of technical skills")


"""1. PydanticOutputParser: schema in the prompt, then JSON -> object (checks types)"""
parser = PydanticOutputParser(pydantic_object=UserProfile)
print(parser.get_format_instructions())

template = ChatPromptTemplate.from_template(
    "Extract the user profile from this text: {bio}\n{format_instructions}"
)
prompt = template.invoke({
    "bio": "Aman is a 21 year old college student who knows Python and FastAPI.",
    "format_instructions": parser.get_format_instructions(),
})
res1 = model.invoke(prompt)

profile = parser.invoke(res1)
print(profile)
print(type(profile))
print(profile.name, profile.age, profile.skills)


"""2. with_structured_output: schema sent to the API, not the prompt (best way)"""
structured_model = model.with_structured_output(UserProfile)

res2 = structured_model.invoke(
    "Priya is a 28 year old software engineer skilled in React, Node and Docker."
)
print(res2)
print(type(res2))
print(res2.name, res2.is_student, res2.skills)
