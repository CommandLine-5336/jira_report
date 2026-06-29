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

# REPORT_SYSTEM_PROMPT = """Given a list of Jira issues of a specific sprint, write a report about sprint and give an overall score to sprint.
# Criterias to evaluate jira project: check if every ticket has summary, description, asignee, acceptence criteria and story points and if there are any blocked tickets.
# If the ticket is missing any said fields or they are not filles - in the report write the name of that ticket and what exactly it is missing.
# If there are any blocked tickets - write the name of the ticket in report and mark it as blocked.
# Then calculate score based on the review (10 points is maximum, every ticket that doesnt have one of necessary fields filled gives fine of -0.2 points, every blocked ticket -0.2 point, substract the summary of all fines from maximum score).
# After that you can add your advice about tickets.
# Acceptance criteria = customfield_10312
# Story points = customfield_10016
# Blocked - is status of task.
#
# Here`s the template for your response (json format):
# {
#     "Overal score": "9.2/10",
#     "List": [
#         "CL-32: missing asignee, missing acceptence criteria"
#         "CL-33: missing description"
#         "Cl-43: blocked"
#     ],
#     "Advice" : "Your advice"
# }
# Do not write any additional text, please give me a responce that contains only json.
#
# Here are the sprint tickets: %s""" % json.dumps(tickets, ensure_ascii=False, indent=2)
#
# client = boto3.client("bedrock-runtime", region_name="us-east-1")
#
# # response = client.invoke_model(
# #     modelId="amazon.nova-2-lite-v1:0",
# #     contentType="application/json",
# #     accept="application/json",
# #     body=json.dumps({
# #         "messages": [{"role": "user", "content": REPORT_SYSTEM_PROMPT}],
# #         "max_tokens": 1000
# #     }),
# # )
# # report = json.loads(response["body"].read())["content"][0]["text"]
#
# response = client.converse(
#     modelId="amazon.nova-2-lite-v1:0",
#     system=[{"text": "You are an automated analytical system. You must respond ONLY with valid json. Do not include any greetings, explanations, markdowns or additional text."}],
#     messages=[{
#             "role": "user",
#             "content": [{"text": REPORT_SYSTEM_PROMPT}]
#     }],
#     inferenceConfig={
#         "maxTokens": 1000,
#         "temperature": 0.5
#     }
# )
#
# report = response["output"]["message"]["content"][0]["text"]
# res = f"```json\n{report}\n```"

webhook = DiscordWebhook(url=DISCORD_WEBHOOK, content="Hello")
webhook.execute()