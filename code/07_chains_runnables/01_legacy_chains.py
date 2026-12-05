from dotenv import load_dotenv

load_dotenv()

from langchain_classic.chains import LLMChain, SimpleSequentialChain
from langchain_core.prompts import ChatPromptTemplate
from langchain.chat_models import init_chat_model

model = init_chat_model(model="mistralai:open-mistral-nemo")

"""Old way (2023): LLMChain = prompt + model in one ready-made class"""
prompt1 = ChatPromptTemplate.from_template(
    "What is a catchy company name for a business that makes {product}? Give ONLY the name in 2-3 words."
)
chain1 = LLMChain(llm=model, prompt=prompt1)


prompt2 = ChatPromptTemplate.from_template(
    "Write a punchy 1-line advertising slogan for a company named {company_name}."
)
chain2 = LLMChain(llm=model, prompt=prompt2)

"""SimpleSequentialChain: output of chain1 goes into chain2, called with .run()"""
overall_legacy_chain = SimpleSequentialChain(
    chains=[chain1, chain2]
)

final_slogan = overall_legacy_chain.run("Electric Skateboard")
print(final_slogan)