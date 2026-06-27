import requests
from requests.auth import HTTPBasicAuth
import json
import boto3
from discord_webhook import DiscordWebhook
import os

jira_email = os.environ["JIRA_EMAIL"]
JIRA_API_TOKEN = os.environ["JIRA_API_TOKEN"]
DISCORD_WEBHOOK = os.environ["DISCORD_WEBHOOK"]

url = "https://api.atlassian.com/ex/jira/345580de-5587-435a-be9a-e0ee24a2733b/rest/agile/1.0/sprint/338/issue"

auth = HTTPBasicAuth(jira_email, JIRA_API_TOKEN)

headers = {"Accept": "application/json"}

response = requests.get(url,headers = headers,auth = auth,)
response.raise_for_status()
issues = response.json().get("issues", [])

tickets = [
    {
        "key": i["key"],
        # "summary": i["fields"].get("summary"),
        # "description": bool(i["fields"].get("description")),
        # "assignee": bool(i["fields"].get("assignee")),
        # "status": i["fields"].get("status", {}).get("name"),
        # "acceptance_criteria": bool(i["fields"].get("customfield_10312")),
        # "story_points": i["fields"].get("customfield_10016"),
    }
    for i in issues
]

print(tickets)

# REPORT_SYSTEM_PROMPT = f"""Given a list of Jira issues, write a report about sprint and give an overall score to situation with tickets.
# Criterias to evaluate jira project: check if every ticket has summary, description, asignee, acceptence criteria and story points and if there are any blocked tickets.
# If the ticket is missing any said fields or they are not filles - in the report write the name of that ticket and what exactly it is missing.
# If there are any blocked tickets - write the name of the ticket in report and mark it as blocked.
# Then calculate score based on the review (10 points is maximum, every ticket that doesnt have one of necessary fields filled gives fine of -0.2 points, every blocked ticket -1 point, substract the summary of all fines from maximum score).
# Acceptance criteria = customfield_10312
# Story points = customfield_10016
# Blocked - is status of task.
#
# Write your response as a Discord message, start with the overall score, then list ticket issues (include the name of the ticket and description of what`s wrong with it), then give a brief summary.
#
# Here are the sprint tickets:
# {json.dumps(tickets, ensure_ascii=False, indent=2)}"""
#
# client = boto3.client("bedrock-runtime", region_name="us-east-1")
# response = client.invoke_model(
#     modelId="amazon.nova-lite-v1:0",
#     contentType="application/json",
#     accept="application/json",
#     body=json.dumps({
#         "messages": [{"role": "user", "content": REPORT_SYSTEM_PROMPT}],
#         "max_tokens": 1000,
#         "anthropic_version": "bedrock-2023-05-31",
#     }),
# )
# report = json.loads(response["body"].read())["content"][0]["text"]
#
# webhook = DiscordWebhook(url=DISCORD_WEBHOOK, content=report)
# webhook.execute()