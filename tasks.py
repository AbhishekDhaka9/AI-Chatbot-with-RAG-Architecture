from crewai import Task
from tools import yt_tool
from agents import blog_researcher_agent, blog_writer_agent

# Research Task
researcher_task = Task(
    description='Identify the video {topic}. Get detailed information about the video from the channel',
    agent=blog_researcher_agent,
    expected_output='A comprehensive 3 paragraphs long report based on the {topic} of video',
    tools=[yt_tool],
    async_execution=False,
    output_json=None,
    output_pydantic=None,
    output_file='New-researched-data.md',
    callback=None
)

writer_task = Task(
    description='Get the info from the YouTube channel on the topic {topic}. Get detailed information about the video from the channel',
    expected_output='Summarize the info from the YouTube channel video on the topic {topic} and create the content for the blog.',
    tools=[yt_tool],
    async_execution=False,
    output_json=None,
    output_file='New-blog-post.md',
    callback=None,
    agent=blog_writer_agent,
)
