🚀 Azure DevOps Pipeline Auto-Creation & Trigger Tool

This project automatically:

Connects to Azure DevOps

Creates a YAML pipeline for a GitHub repository (if it doesn’t exist)

If pipeline already exists → finds it

Triggers (runs) the pipeline automatically

It uses the REST APIs of:

Azure DevOps

GitHub

📌 What Problem This Solves

Normally, creating pipelines manually in Azure DevOps requires:

Going to UI

Selecting repository

Creating YAML pipeline

Clicking Run

This automation:

✅ Does everything using code
✅ Avoids duplicate pipelines
✅ Works safely even if pipeline already exists
✅ Automatically runs the pipeline

🏗 Project Structure
.
├── main.py
├── github.py
├── azure_devops.py
├── .env
└── README.md
📂 File Explanation (Simple Language)
1️⃣ github.py

Extracts details from a GitHub repository URL.

Example input:

https://github.com/username/project-name

It extracts:

Owner → username

Repo Name → project-name

Full Name → username/project-name

This is required because Azure DevOps needs repository details.

2️⃣ azure_devops.py

This file:

Creates authentication headers using Azure PAT

Creates pipeline

If pipeline already exists → finds it

Triggers the pipeline run

Functions Inside
🔐 get_auth_header(pat)

Azure DevOps does not accept raw PAT directly.

So this function:

Encodes PAT into Base64

Prepares proper HTTP headers

Returns:

{
  Authorization: Basic <encoded-token>,
  Content-Type: application/json
}
🏗 create_pipeline(...)

This function:

Calls Azure DevOps REST API

Creates YAML pipeline connected to GitHub

If pipeline exists → fetches existing pipeline ID

Returns:

pipeline_id (very important)

▶ run_pipeline(...)

This function:

Uses pipeline_id

Calls Azure DevOps Run API

Triggers pipeline execution

3️⃣ main.py

This is the starting file.

It:

Loads environment variables from .env

Extracts repo details

Authenticates Azure

Creates pipeline (or finds existing)

Runs pipeline

⚙️ Prerequisites

Before running this project, you must have:

✅ 1. Python Installed

Install Python 3.8 or above.

Check version:

python --version
✅ 2. Install Required Python Packages
pip install requests python-dotenv
✅ 3. Azure DevOps Requirements

From Azure DevOps you must have:

🔹 Organization Name

Example:

harinathreddy0077
🔹 Project Name

Example:

test
🔹 Personal Access Token (PAT)

Steps:

Go to Azure DevOps

Click User Settings → Personal Access Tokens

Create new token

Give permissions:

Pipelines (Read & Execute)

Build (Read & Execute)

Copy token

⚠ Never commit PAT to GitHub.

🔹 GitHub Service Connection in Azure DevOps

You must create a Service Connection:

Go to Project Settings

Service Connections

New Service Connection

Select GitHub

Authorize

After creation → Copy the Connection ID

This ID is required in .env.

✅ 4. GitHub Requirements

From GitHub you must have:

A repository

A YAML file inside repo

Example path used in code:

item-manager/azure-pipelines.yml

This file must exist in your GitHub repository.

🌍 Environment Variables (.env File)

Create a .env file like this:

AZURE_ORG=your_org_name
AZURE_PROJECT=your_project_name
AZURE_PAT=your_personal_access_token
AZURE_GITHUB_CONNECTION_ID=your_service_connection_id
GITHUB_REPO_URL=https://github.com/owner/repo
🔐 What Each ENV Variable Means
Variable	Description
AZURE_ORG	Your Azure DevOps organization
AZURE_PROJECT	Project name inside Azure
AZURE_PAT	Personal Access Token
AZURE_GITHUB_CONNECTION_ID	Service connection ID
GITHUB_REPO_URL	GitHub repository URL
▶ How To Run
python main.py
🔄 What Happens Internally (Step-by-Step Flow)
1️⃣ Read .env values
2️⃣ Extract repo details
3️⃣ Authenticate Azure DevOps
4️⃣ Try creating pipeline
        ↓
     If exists → fetch ID
5️⃣ Get pipeline ID
6️⃣ Trigger pipeline run
🧠 Important Notes
✔ Safe Design

If pipeline already exists → it will not fail

It fetches existing pipeline ID automatically

✔ Idempotent Behavior

Running multiple times:

Will NOT create duplicate pipelines

Will always run the pipeline

⚠ Security Warning

Never:

Push .env file to GitHub

Share your PAT publicly

Add this to .gitignore:

.env
📌 Example Output

When successful:

Pipeline 'item-manager' created successfully.
Pipeline triggered successfully.

Or if already exists:

Pipeline already exists. Fetching existing pipeline ID...
Found existing pipeline.
Pipeline triggered successfully.
🎯 Who Can Use This?

DevOps Engineers

Automation Engineers

CI/CD Learners

Anyone managing Azure Pipelines programmatically

Even if you don’t know deep Python, this tool works with simple configuration.