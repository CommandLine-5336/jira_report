import requests
from requests.auth import HTTPBasicAuth
import json
from discord_webhook import DiscordWebhook
import os
from google import genai
from google.genai import types

jira_email = os.environ["JIRA_EMAIL"]
JIRA_API_TOKEN = os.environ["JIRA_API_TOKEN"]
DISCORD_WEBHOOK = os.environ["DISCORD_WEBHOOK"]
GEMINI_API_KEY = os.environ["GEMINI_API_KEY"]

url = "https://api.atlassian.com/ex/jira/345580de-5587-435a-be9a-e0ee24a2733b/rest/agile/1.0/sprint/338/issue"

auth = HTTPBasicAuth(jira_email, JIRA_API_TOKEN)

headers = {"Accept": "application/json"}

response = requests.get(url,headers = headers,auth = auth,)
response.raise_for_status()
issues = response.json().get("issues", [])

tickets = [
    {
        "key": i["key"],
        "summary": i["fields"].get("summary"),
        "description": bool(i["fields"].get("description")),
        "assignee": bool(i["fields"].get("assignee")),
        "status": i["fields"].get("status", {}).get("name"),
        "acceptance_criteria": bool(i["fields"].get("customfield_10312")),
        "story_points": i["fields"].get("customfield_10016"),
    }
    for i in issues
]

print(tickets)

REPORT_SYSTEM_PROMPT = """Given a list of Jira issues of a specific sprint, write a report about sprint and give an overall score to sprint.
Criterias to evaluate jira project: check if every ticket has summary, description, asignee, acceptence criteria and story points and if there are any blocked tickets.
If the ticket is missing any said fields or they are not filled - in the report write the name of that ticket and what exactly it is missing. Please write a list of all tickets that are incomplete (are missing any of the fields or the field value is none).
If there are any blocked tickets - write the name of the ticket in report and mark it as blocked.
Then calculate score based on the review (10 points is maximum, every ticket that doesnt have one of necessary fields filled gives fine of -0.2 points, every blocked ticket -0.2 point, substract the summary of all fines from maximum score).
After that you can add your advice about tickets.
Acceptance criteria = customfield_10312
Story points = customfield_10016
Blocked - is status of task.

Here`s the template for your response:
Overall score: 9.2/10
CL-32: missing asignee, missing acceptence criteria
CL-33: missing description
Cl-43: blocked
CL-_:...
...
Advice: Your advice

Here are the sprint tickets: %s""" % json.dumps(tickets, ensure_ascii=False, indent=2)

client = genai.Client(api_key=GEMINI_API_KEY)


response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=REPORT_SYSTEM_PROMPT,
        config=types.GenerateContentConfig(
            temperature=0.6,
            top_p=0.9,
            max_output_tokens=1024,
        )
    )

webhook = DiscordWebhook(url=DISCORD_WEBHOOK, content=response.text)
webhook.execute()