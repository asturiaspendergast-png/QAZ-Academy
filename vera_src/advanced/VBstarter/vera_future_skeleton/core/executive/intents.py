from enum import Enum

class ResponseIntent(Enum):
    ANSWER = "answer"
    CLARIFY = "clarify"
    TEACH = "teach"
    ENCOURAGE = "encourage"
    ACKNOWLEDGE = "acknowledge"
    SUMMARIZE = "summarize"
    WARN = "warn"
    JOKE = "joke"
    ASK_QUESTION = "ask_question"
