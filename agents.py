# from langchain import hub
from langchain.agents import create_agent
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools import web_search, scrape_url
from dotenv import load_dotenv

load_dotenv()

# 1 model setup
llm = ChatMistralAI(
    model="mistral-large-latest",
    temperature=0.1
)

# 2.1 create_agent - langchain agent
def build_search_agent():
    return create_agent(
        model=llm,
        tools=[web_search]
    )

# 2.2 create_agent - langchain agent
def build_reader_agent():
    return create_agent(
        model=llm,
        tools=[scrape_url]
    )

# 3.1 create writer chain - LCEL pipeline
writer_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert research writer. Write clear, structured and insightful reports."),
    ("human", """Write a detailed research report on the topic below.
    
     Topic: {topic}

     Research Gathered: {research}
     
     Structure the report as:
     - Introduction
     - Key Findings (minimum 3 well-explained points)
     - Conclusion
     - Sources (list all URLs found in the research)

     Be detailed, factual and professional."""),
])

writer_chain = writer_prompt | llm | StrOutputParser()

# 3.2 create critic chain - LCEL pipeline
critic_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a sharp and constructive research critic. Be honest and specific."),
    ("human", """Review the research report below and evaluate it strictly.
    
     Report: {report}

     Respond in this exact format:

     Score: X/10

     Strengths:
     - ...
     - ...

     Areas to Improve:
     - ...
     - ...

     One line verdict:
     ..."""),
])

critic_chain = critic_prompt | llm | StrOutputParser()



# @depricated create_react_agent - langchain agent
# def builf_search_agent():
#     prompt = hub.pull("hwchase17/react")
#     agent = create_react_agent(llm=llm, tools=[web_search], prompt=prompt)
#     return AgentExecutor(
#         agent=agent,
#         tools=[web_search],
#         verbose=True,
#         max_iterations=4,
#         handle_parsing_errors=True,
#     )