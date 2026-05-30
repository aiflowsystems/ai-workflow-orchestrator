\# AI Workflow Orchestrator



An automation tool that reads tasks from a CSV file, routes each task to the appropriate workflow, generates outputs, and creates a centralized execution report.



\## Features



\- Read tasks from a CSV file

\- Route tasks based on task type

\- Generate different outputs automatically

\- Support multiple workflow types

\- Create a centralized master report

\- Organize generated files in dedicated folders

\- Easily extend with new workflow types



\## Technologies Used



\- Python

\- CSV Processing

\- Pathlib

\- File Handling

\- Workflow Automation

\- Decision Logic



\## Workflow



1\. Read tasks from `tasks.csv`

2\. Identify task type

3\. Route task to the correct workflow

4\. Generate task-specific output

5\. Save output files

6\. Track completed tasks

7\. Generate a master execution report



\## Example Input



```csv

task\_type,input

proposal,Build a Python automation script

email,Contact OpenAI regarding partnership

proposal,Create a website monitoring tool

```



\## Example Output Structure



```text

ai-workflow-orchestrator/

│

├── main.py

├── tasks.csv

├── README.md

├── .gitignore

│

├── outputs/

│   ├── proposal\_2.txt

│   ├── email\_3.txt

│   └── proposal\_4.txt

│

└── master\_report.txt

```



\## Example Master Report



```text

Processed Tasks Report



proposal - Saved to outputs/proposal\_2.txt

email - Saved to outputs/email\_3.txt

proposal - Saved to outputs/proposal\_4.txt

```



\## Supported Task Types



\### Proposal



Generates freelance proposal drafts.



\### Email



Generates professional email drafts.



\## Future Improvements



\- OpenAI integration

\- Additional workflow types

\- Data analysis workflows

\- Website monitoring workflows

\- Automated scheduling

\- Dashboard interface

\- Workflow plugins



\## Project Structure



```text

tasks.csv

&#x20;    ↓

Task Routing

&#x20;    ↓

Decision Logic

&#x20;    ↓

Output Generation

&#x20;    ↓

Master Report

```



\## Author



Built by aiflowsystems

