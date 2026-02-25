#using requests module
# import requests

#using get_repo_name as a function and using repo_url as parameter
def get_repo_details(repo_url):
    """
    Extract owner, repo name and full_name from GitHub URL.
    Example:
    https://github.com/owner/repo
    """
    parts = repo_url.strip("/").split("/")

    #Last part is the repo_name-1 
    owner = parts[-2]   
    repo_name = parts[-1]
    full_name = f"{owner}/{repo_name}"
    
    # return(repo_name)
    return owner, repo_name, full_name