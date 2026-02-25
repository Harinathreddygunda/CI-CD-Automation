# Azure requires base64 encoded token

# We convert PAT into correct format

# Return header dictionary

# Azure DevOps does not accept raw PAT directly.
# It expects Basic Authentication with Base64 encoding

import requests
import base64
# import os

def get_auth_header(pat):
    token = f":{pat}"
    #Converting strings to bytes---Bcoz Base64 works on bytes, not strings 
    token_bytes = token.encode("utf-8")
    #Encodes bytes into base64 and convert bytes back to string
    base64_token = base64.b64encode(token_bytes).decode("utf-8")

    return {
        "Authorization": f"Basic {base64_token}",
        "Content-Type": "application/json"
    }


def create_pipeline(org, project, repo_name, full_name, headers, connection_id):

    """
    org → Azure DevOps organization name

    project → Project name inside Azure DevOps

    repo_name → Pipeline name you want to create

    full_name → GitHub repo full name (example: username/repo)

    headers → Authentication + content-type headers

    connection_id → Service connection ID (GitHub connection inside Azure DevOps)
    """

    url = f"https://dev.azure.com/{org}/{project}/_apis/pipelines?api-version=7.1-preview.1"

    payload = {
        "name": repo_name,
        "configuration": {
            "type": "yaml",
            "path": "item-manager/azure-pipelines.yml",
            "repository": {
                "type": "github",
                "fullName": full_name,
                # "id": full_name,  # IMPORTANT
                # "name": full_name,
                # "url": f"https://github.com/{full_name}",
                # "refName": "refs/heads/main",
                "connection": {
                    "id": connection_id
                }
            }
        }
    }

    print("REQUEST URL:", url)
    print("REQUEST PAYLOAD:", payload)

    response = requests.post(url, headers=headers, json=payload)

    print("STATUS:", response.status_code)
    print("RESPONSE:", response.text)

    if response.status_code in [200, 201]:
        pipeline_data = response.json()
        pipeline_id = pipeline_data["id"]
        print(f"Pipeline '{repo_name}' created successfully.")
        return pipeline_id
    elif response.status_code == 409:
        # print("Pipeline already exists.")
#######################################################################
#######################################################################
#######################################################################
        print("Pipeline already exists. Fetching existing pipeline ID...")

        # Call GET API to list pipelines
        get_url = f"https://dev.azure.com/{org}/{project}/_apis/pipelines?api-version=7.1-preview.1"
        get_response = requests.get(get_url, headers=headers)

        if get_response.status_code == 200:
            pipelines = get_response.json()["value"]

            # Loop through pipelines to find matching name
            for pipeline in pipelines:
                if pipeline["name"] == repo_name:
                    print("Found existing pipeline.")
                    return pipeline["id"]

        print("Could not find existing pipeline.")
        return None
#######################################################################
#######################################################################
#######################################################################    

    else:
        print("Failed to Create Pipeline")
        print(response.text)


def run_pipeline(org, project, pipeline_id, headers):
    url = f"https://dev.azure.com/{org}/{project}/_apis/pipelines/{pipeline_id}/runs?api-version=7.1-preview.1"

    payload = {}

    response = requests.post(url, headers=headers, json=payload)

    print("RUN STATUS:", response.status_code)
    print("RUN RESPONSE:", response.text)

    if response.status_code in [200, 201]:
        print("Pipeline triggered successfully.")
    else:
        print("Failed to trigger pipeline.")
    
