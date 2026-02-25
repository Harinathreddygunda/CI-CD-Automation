import os
from dotenv import load_dotenv
from github import get_repo_details
from azure_devops import get_auth_header, create_pipeline, run_pipeline

load_dotenv()

def main():

    org = os.getenv("AZURE_ORG")
    project = os.getenv("AZURE_PROJECT") 
    pat = os.getenv("AZURE_PAT")
    repo_url = os.getenv("GITHUB_REPO_URL")
    connection_id = os.getenv("AZURE_GITHUB_CONNECTION_ID")

    # repo_name = get_repo_name(repo_url)
    owner, repo_name, full_name = get_repo_details(repo_url)

    headers = get_auth_header(pat)

    # create_pipeline(org, project, repo_name, full_name, headers, connection_id)
    pipeline_id = create_pipeline(org, project, repo_name, full_name, headers, connection_id)

    """
Calls create_pipeline()

Azure creates the pipeline

Azure returns pipeline details

We extract "id" from response

That value is stored in pipeline_id
    """
    
    if pipeline_id:
        run_pipeline(org, project, pipeline_id, headers)
    print("Connection ID from ENV:", connection_id)

if __name__ == "__main__":
    main()