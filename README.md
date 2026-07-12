# Project Title
Daily Jira report in Discord with AI agent.

## Description
This project sends an automated daily report to Discord about Jira workflow with assistance of gemini-2.5-flash. 

## Features
The `.github/workflows/sprint_report.yml` file configures workflow for GitHub actions.
The `jira_aws.py` file does a few things:
- first it gets all issues from current sprint on Jira
- then formates them to leave only fields that are needed
- afterward formatted tickets are sent to Gemini with specific prompt
- the answer from AI agent is then sent to Discord channel

## Report structure
- Number of total tickets.
- Number of incomplete tickets.
- Number of blocked tickets.
- Total fine.
Overall score of current sprint.
- List of all the `incomplete` tickets and their issues.
(Ticket is considered incomplete if at least one of specified fields are missing: summary, description, acceptance criteria, assignee, story points.)
- Advice from AI agent.

## GitHub secrets configuration
In order for the workflow to be executed, a list of specified fields has to be configured in GitHub secrets:
- `JIRA_EMAIL`
- `JIRA_API_TOKEN`
- `DISCORD WEBHOOK`
- `GEMINI_API_KEY`

## Usage
The workflow is triggered automatically by GitHub actions.

## Tech Stack
- Language: Python
- CI/CD: GitHub actions
- AI agent: gemini-2.5-flash
- Libraries: requests(for jira API integration), discord_webhook(for sending messages to Discord), google-genai(for Gemini usage)