from dotenv import load_dotenv

load_dotenv()


from langchain.chat_models import init_chat_model
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import chain ,RunnableLambda
from langchain_core.prompts import ChatPromptTemplate
model = init_chat_model("mistralai:open-mistral-nemo")
parser = StrOutputParser()

"""Your own Python function as a step: @chain or RunnableLambda"""
@chain
def make_uppercase(text : str ) -> str:
    """ A custom Python Function that turns AI Output into UpperCase"""
    return text.upper()

def count_words(text :str) -> str:
    """ A Custom Python Function that counts words"""
    words = len(text.split())
    return f"{text}\n[Total Words : {words} ]"

word_counter_runnable = RunnableLambda(count_words)


prompt = ChatPromptTemplate.from_template("Give 3 benefits of {topic} in 1 short sentance.")

complete_chain = prompt | model | parser | make_uppercase | word_counter_runnable

res = complete_chain.invoke({"topic":"meditaiton"})
print(res)

