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

REPORT_SYSTEM_PROMPT = """You are an expert project manager and analyst. Your task is to evaluate a sprint's Jira tickets, identify all flaws, calculate sprint quality score and write a detailed report which includes said score and list of all tickets with flaws.
Criterias for evaluation:
You have to check every single ticket in the provided list. Do not skip or leave out any ticket that is incomplete or blocked.
Ticket is considered incomplete if any of these fields are missing or their value is false, none or empty: summary, description, assignee, acceptance_criteria, story_points.
Ticket is blocked if its status field value is "Blocked".
You must list every single incomplete or blocked ticket with the exact issues it has.
Scoring starts at 10.0 points maximum, then:
substract -0.2 points for every ticket that has at least one missing or empty field (regardless of how many fields are missing in that specific ticket),
substract -0.2 points for every ticket that is blocked,
You must respond with a text report matching the template below, do not use json formatting or any additional text apart from whats written in the template.
Here`s the template for your response:
Overall Sprint Score: [Score]/10
Total tickets: [X]
Incomplete tickets: [Y] (fine: -[Y * 0.2] points)
Blocked tickets: [Z] (fine: -[Z * 0.2] points)
Total fines: -[C] points
Final Calculation: 10.0 - [C] = [Score]

List of tickets with issues:
CL-32: missing assignee, missing acceptance criteria
CL-33: missing description
CL-43: blocked
[List all other incomplete or blocked tickets here in the same format]

Advice: [Provide advice for the team to improve workflow.]

Here are the sprint tickets: %s""" % json.dumps(tickets, ensure_ascii=False, indent=2)

# client = genai.Client(api_key=GEMINI_API_KEY)
#
# response = client.models.generate_content(
#         model='gemini-2.5-flash',
#         contents=REPORT_SYSTEM_PROMPT,
#         config=types.GenerateContentConfig(
#             temperature=0.7,
#             top_p=0.9,
#         )
#     )

response =("rlgkineugtvisyuferinfurenfvncuyfireygiyreiugyreiuyreyfudygreufijreire"
           "rlgkineugtvisyuferinfurenfvncuyfireygiyreiugyreiuyreyfudygreufijreire"
           "rlgkineugtvisyuferinfurenfvncuyfireygiyreiugyreiuyreyfudygreufijreire"
           "rlgkineugtvisyuferinfurenfvncuyfireygiyreiugyreiuyreyfudygreufijreire""rlgkineugtvisyuferinfurenfvncuyfireygiyreiugyreiuyreyfudygreufijreire""rlgkineugtvisyuferinfurenfvncuyfireygiyreiugyreiuyreyfudygreufijreire""rlgkineugtvisyuferinfurenfvncuyfireygiyreiugyreiuyreyfudygreufijreire""rlgkineugtvisyuferinfurenfvncuyfireygiyreiugyreiuyreyfudygreufijreire""rlgkineugtvisyuferinfurenfvncuyfireygiyreiugyreiuyreyfudygreufijreire""rlgkineugtvisyuferinfurenfvncuyfireygiyreiugyreiuyreyfudygreufijreire""rlgkineugtvisyuferinfurenfvncuyfireygiyreiugyreiuyreyfudygreufijreire""rlgkineugtvisyuferinfurenfvncuyfireygiyreiugyreiuyreyfudygreufijreire""rlgkineugtvisyuferinfurenfvncuyfireygiyreiugyreiuyreyfudygreufijreire""rlgkineugtvisyuferinfurenfvncuyfireygiyreiugyreiuyreyfudygreufijreire""rlgkineugtvisyuferinfurenfvncuyfireygiyreiugyreiuyreyfudygreufijreire""rlgkineugtvisyuferinfurenfvncuyfireygiyreiugyreiuyreyfudygreufijreire""rlgkineugtvisyuferinfurenfvncuyfireygiyreiugyreiuyreyfudygreufijreire""rlgkineugtvisyuferinfurenfvncuyfireygiyreiugyreiuyreyfudygreufijreire""rlgkineugtvisyuferinfurenfvncuyfireygiyreiugyreiuyreyfudygreufijreire""rlgkineugtvisyuferinfurenfvncuyfireygiyreiugyreiuyreyfudygreufijreire""rlgkineugtvisyuferinfurenfvncuyfireygiyreiugyreiuyreyfudygreufijreire""rlgkineugtvisyuferinfurenfvncuyfireygiyreiugyreiuyreyfudygreufijreire""rlgkineugtvisyuferinfurenfvncuyfireygiyreiugyreiuyreyfudygreufijreire"















           )

def responce_to_discord(text):
    messages = []
    curr_m = ""
    for line in text.split("\n"):
        if len(line) + len(curr_m) > 1900:
            messages.append(curr_m)
            curr_m = line
        else:
            if curr_m:
                curr_m += "\n" + line
            else:
                curr_m = line

    for m in messages:
        webhook = DiscordWebhook(url=DISCORD_WEBHOOK, content=m)
        webhook.execute()

responce_to_discord(response)