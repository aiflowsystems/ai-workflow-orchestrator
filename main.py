import csv
from pathlib import Path

Path("outputs").mkdir(exist_ok=True)

master_report_lines = []

with open("tasks.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        task_type = row["task_type"]
        task_input = row["input"]

        if task_type == "proposal":
            result = f"""Freelance Proposal

Hello,

I can help you with: {task_input}

I have experience building Python automation tools, AI workflows, API integrations, and internal productivity systems.

Best regards,
Adam"""

        elif task_type == "email":
            result = f"""Professional Email

Hello,

I wanted to reach out regarding: {task_input}

I build AI automation tools that help streamline internal workflows and reduce manual work.

Best regards,
Adam"""

        else:
            result = f"Unknown task type: {task_type}"

        print(f"Input: {task_input}\n")

        output_file = Path("outputs") / f"{task_type}_{reader.line_num}.txt"

        with open(output_file, "w", encoding="utf-8") as out_file:
            out_file.write(result)

        print(f"Saved: {output_file}")
        
        master_report_lines.append(f"{task_type} - Saved to {output_file.as_posix()}")

master_report = "Processed Tasks Report\n\n" + "\n".join(master_report_lines)

with open("master_report.txt", "w", encoding="utf-8") as file:
    file.write(master_report)

print("Master report generated successfully.")