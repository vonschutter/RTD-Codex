import subprocess
from openai import OpenAI

client = OpenAI()

def run_cmd(cmd):
    allowed = ["apt", "dnf", "ls", "cat", "systemctl", "mkdir"]
    if cmd.split()[0] not in allowed:
        return "Command not allowed."
    return subprocess.getoutput(cmd)

while True:
    user_text = input("Instruction: ")

    response = client.responses.create(
        model="gpt-4.1",
        input=user_text,
        tools=[
            {
                "type": "function",
                "function": {
                    "name": "run_cmd",
                    "description": "Run a safe Linux command.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "cmd": {"type": "string"}
                        },
                        "required": ["cmd"]
                    }
                }
            }
        ]
    )

    # execute tool requests
    if response.output[0].type == "tool_call":
        result = run_cmd(response.output[0].arguments["cmd"])
        print("Result:", result)

