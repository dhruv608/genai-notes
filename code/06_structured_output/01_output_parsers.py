from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser, CommaSeparatedListOutputParser, JsonOutputParser

load_dotenv()

model = init_chat_model("mistralai:open-mistral-nemo", temperature=0)

"""Parser = extra format text in the prompt + convert the reply text"""

"""1. StrOutputParser: AIMessage -> text"""
res1 = model.invoke("What is the capital of India? Answer in one word.")
print(res1)

str_parser = StrOutputParser()
print(str_parser.invoke(res1))


"""2. CommaSeparatedListOutputParser: text -> list (split by comma)"""
list_parser = CommaSeparatedListOutputParser()
print(list_parser.get_format_instructions())

template2 = ChatPromptTemplate.from_template(
    "Give 4 popular programming languages.\n{format_instructions}"
)
prompt2 = template2.invoke({
    "format_instructions": list_parser.get_format_instructions(),
})
res2 = model.invoke(prompt2)

languages = list_parser.invoke(res2)
print(languages)
print(type(languages))


"""3. JsonOutputParser: text -> dict (removes ```json, then json.loads)"""
json_parser = JsonOutputParser()
print(json_parser.get_format_instructions())

template3 = ChatPromptTemplate.from_template(
    "Give the capital and currency of {country}.\n{format_instructions}"
)
prompt3 = template3.invoke({
    "country": "Japan",
    "format_instructions": json_parser.get_format_instructions(),
})
res3 = model.invoke(prompt3)
print(res3.content)

data = json_parser.invoke(res3)
print(data)
print(type(data))
print(data["capital"])
