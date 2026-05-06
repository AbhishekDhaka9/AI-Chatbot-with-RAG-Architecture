from crewai import Crew,Process
from agents import blog_researcher_agent,blog_writer_agent
from tasks import researcher_task,writer_task

crew=Crew(
    agents=[blog_researcher_agent,blog_writer_agent],
    tasks=[researcher_task,writer_task],
    process=Process.sequential,
    memory=True,
    cache=True,
    max_rpm=100,
    share_crew=True,
    tracing=True
)

# start  the task execution process with feedback
result=crew.kickoff(inputs={'topic':'NVIDIA DGX SPARK- Your Personal AI Super Computer'})
print(result)
