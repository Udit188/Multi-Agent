# Steps while creating project
---1-------------------------
# if want to install uv - uv is a modern Python package and environment manager built by Astral. It is designed to be much faster than traditional pip + venv
1. curl -LsSf https://astral.sh/uv/install.sh | sh
2. Then restart terminal || or || "run:source $HOME/.local/bin/env"
3. uv --version

# Else Install venv support first
sudo apt update
sudo apt install python3-venv python3-full -y

# Go to your project folder
cd your-project-folder

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Now install dependencies:
pip install --upgrade pip

pip install -r requirements.txt

---2-------------------------
Created tools.py : Where i build 2 custom tools using the @tool decorator. 
# First for the "web_search" tool which talks to the Tavily API and fetches live search results from the internet. 
# Second the scrape_url tool which takes a URL, visits that page and extracts clean readable text from it using BeautifulSoap.

---3-------------------------
Create agents.py : This is the heart of the project. 
# Will build 4 things here :-
    First the Search agent using "create_react_agent + AgentExecutor" which will use the web_search tool. - This got depricated with "create_agent"
    Second the Reader agent using the same pattern but with the scrape_url tool.
    Third the Writer chain using the modern LCEL (Land Chain Expression Language) pipe syntax -- prompt | 11m | StrOutputParser() which takes all the research and write a full report.
    Fourth the Critic chain again using LCEL pipe which reads the report and give a score and feedback.

---4-------------------------
Create pipeline.py : This is the supervisor. Which will write one function called run_search_pipeline that calls all 4 agents and chains in the correct order and passes results between then using a shared state dictionary. The agent use message-based i/o - i send {"messages:[("user), "...]} and read the response from result["messages][-1].content (for selecting the message content i use [-1] as last index). At the end of each step it will print the output in the terminal so students can see exactly what each agent is doing/perfroming.

---5-------------------------
Run and Test : Runnig pipeline.py file in terminal, enter a research topic and watch all 4 agents work one by  one search, read, write, review and print the final report with critic feedback right in the terminal.