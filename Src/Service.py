import re
import pandas as pd
import concurrent.futures
from Src.Client import fetch_repositories, fetch_commit_info

def process_single_repo(repo):
    try:
        headers, body = fetch_commit_info(repo['owner']['login'], repo['name'])
        
        link = headers.get("Link", "")
        if 'rel="last"' in link:
            total_commits = int(re.search(r'page=(\d+)>; rel="last"', link).group(1))
        else:
            total_commits = len(body)

        return {
            "repository": repo['name'],
            "language": repo['language'] if repo['language'] else "Others",
            "total_commits": total_commits
        }
    except Exception as e:
        print(f"Error processing {repo['name']}: {e}")
        return None

def prepare_dataframe():
    repositories = fetch_repositories()
    rows = []

    print(f"Processing {len(repositories)} repositories concurrently...")

    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
        results = executor.map(process_single_repo, repositories)
        
        for result in results:
            if result is not None:
                rows.append(result)

    return pd.DataFrame(rows)