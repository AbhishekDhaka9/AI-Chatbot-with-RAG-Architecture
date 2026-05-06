from dotenv import load_dotenv
load_dotenv()

import os
api_key = os.getenv("OPENROUTER_API_KEY")
if api_key is None:
    raise ValueError("OPENROUTER_API_KEY not set in environment variables")
os.environ["OPENAI_API_KEY"] = api_key
os.environ["OPENAI_API_BASE"] = "https://openrouter.ai/api/v1"
os.environ["OPENAI_BASE_URL"] = "https://openrouter.ai/api/v1"
os.environ["OPENAI_MODEL_NAME"] = "openrouter/baidu/cobuddy:free"

from crewai import Agent
from tools import yt_tool

# creatinng senior Blog post content researcher
blog_researcher_agent = Agent(
    role='Blog Post researcher from youtube',
    goal='get the relevent video content for the topic{topic} from Yt channel',
    backstory='This agent is expert in researching contebnbts related to Data Science ,Data Engineering and AI-ML and GEN AI and providing suggestions for blog post',
    tools=[yt_tool],
    verbose=True,
    allow_delegation=True,
    max_iter=5,
    max_rpm=10,
    memory=True
)

# creating senior Blog Post writing agent with YT tools
blog_writer_agent=Agent(
    role='Blog Post writer',
    goal='Narrate compelling tech stories and news about the video{topic} from YT channel',
    backstory=('This agent is expert in writing blog posts '
               'with flair for simplifying complex topics, you craft engaging narratives that captivate and educate,bringing  new discoveries to light in an accessible manner'),
    tools=[yt_tool],
    verbose=True,
    allow_delegation=False,
    max_iter=5,
    max_rpm=10,
    memory=True
)