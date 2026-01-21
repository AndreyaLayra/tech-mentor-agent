import os
from github import Github
from openai import OpenAI
from mentor.prompt import build_prompt

def main():
    github_token = os.getenv("GITHUB_TOKEN")
    openai_key = os.getenv("OPENAI_API_KEY")

    g = Github(github_token)
    client = OpenAI(api_key=openai_key)

    repo_name = os.getenv("GITHUB_REPOSITORY")
    event_path = os.getenv("GITHUB_EVENT_PATH")

    with open(event_path, 'r') as f:
        event = f.read()

    repo = g.get_repo(repo_name)

    pr_number = int(os.getenv("GIHUB_REF").split('/')[-1])
    pr = repo.get_pull(pr_number)

    diff = ""
    for file in pr.get_files():
        if file.patch:
            diff += f"\n--- {file.filename} ---\n{file.patch}\n"

    prompt = build_prompt(
        pr.title,
        pr.body or "Sem descrição",
        diff[:12000]  # evita prompt gigante
    )

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": "Você é um mentor técnico experiente."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3
    )

    review = response.choices[0].message.content

    pr.create_issue_comment(
        f"🧠 **Tech Mentor Agent**\n\n{review}"
    )

if __name__ == "__main__":
    main()