from dotenv import load_dotenv
load_dotenv()

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel , RunnablePassthrough
from langchain.chat_models import init_chat_model


model = init_chat_model("mistralai:open-mistral-nemo")

parser = StrOutputParser()


prompt_simple = ChatPromptTemplate.from_template("Explain {topic} to a  5-year old in 1 sentence ")

simple_chain = prompt_simple | model | parser

prompt_expert = ChatPromptTemplate.from_template("Explain {topic} to a Senior Engineer in 1 sentence.")
expert_chain = prompt_expert | model | parser


"""RunnableParallel: same input to all branches at once; RunnablePassthrough: input unchanged"""
parallel_chain = RunnableParallel(
    {
        "simple_explanation" : simple_chain,
        "expert_explanation" : expert_chain,
        "orignal_topic" : RunnablePassthrough()
    }
)


result = parallel_chain.invoke({"topic":"cloud computing"})

print(result["simple_explanation"])
print("--------------------------")
print(result["expert_explanation"])
print("--------------------------")
print(result["orignal_topic"])