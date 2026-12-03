'''Runnable Passthrough

RunnablePassthrough is a special Runnable primitive that simply returns the input as output without modifying it.

'''

from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnablePassthrough


load_dotenv()

model_name = "openai/gpt-oss-20b" #Active model on Groq

model = ChatGroq(model = model_name)



prompt1 = PromptTemplate(
    template = 'Write a joke about {topic}',
    input_variables = ['topic']
)

parser = StrOutputParser()

prompt2 = PromptTemplate(
    template = 'Explain the following joke - {text}',
    input_variables = ['text']
)

joke_gen_chain = RunnableSequence(prompt1, model, parser)

parallel_chain = RunnableParallel({
    'joke':RunnablePassthrough(),
    'explanation' : RunnableSequence(prompt2, model, parser)
    
})

final_chain = RunnableSequence(joke_gen_chain, parallel_chain)

final_chain.invoke({'topic':'cricket'})

