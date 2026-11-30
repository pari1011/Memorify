

import git


def get_recent_commits(repo_path=".", max_count=5):

    # Open the Git repository
    repo = git.Repo(
        repo_path,
        search_parent_directories=True
    )

    commits = []

    # Read recent commits
    for commit in repo.iter_commits(max_count=max_count):

        commit_data = {
            "commit_id": commit.hexsha,
            "message": commit.message.strip(),
            "author": str(commit.author),
            "date": commit.committed_datetime.isoformat(),
            "files": []
        }

        # Get code differences
        if commit.parents:

            diff = commit.parents[0].diff(
                commit,
                create_patch=True
            )

            for change in diff:

                file_data = {
                    "filename": change.b_path or change.a_path,
                    "diff": change.diff.decode(
                        "utf-8",
                        errors="replace"
                    )
                }

                commit_data["files"].append(file_data)

        commits.append(commit_data)

    return commits


# Test the function
if __name__ == "__main__":

    recent_commits = get_recent_commits()

    for commit in recent_commits:
        print(commit)
