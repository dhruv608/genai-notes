
from typing import TypedDict


# 1  typed DICT

class State(TypedDict):
    topic:str
    summary:str
    score:str

#2 pydantic approch 
# it is good at data validaition

from pydantic import BaseModel , field_validator

class State(BaseModel):
    topic:str
    score:int
    summary:str=""
    
    @field_validator("score")
    @classmethod
    def score_postive(cls ,v):
        if v <0:
            raise ValueError("score must be postive")
        return v
        

# 3 python dataclasses
from dataclasses import dataclass , field


@dataclass
class State():
    topic:str =""
    score :int=0
    messages :list = field(default_factory=list)


# 4 
from langgraph.graph import MessagesState

class State(MessagesState):
    user_name:str
    language:str


    