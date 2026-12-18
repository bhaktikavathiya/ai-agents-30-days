import requests

api_address = "https://api.github.com/users/bhaktikavathiya"
response = requests.get(api_address)
if response.status_code != 200:
    print("Request failed with status", response.status_code)
    exit()

account_data = response.json()

print("Name:", account_data["name"])
print("Public repos:", account_data["public_repos"])
print("Followers:", account_data["followers"])

api_address_repos = "https://api.github.com/users/bhaktikavathiya/repos"
response_repos = requests.get(api_address_repos)
if response_repos.status_code != 200:
    print("Request failed with status", response_repos.status_code)
    exit()
#print(response_repos.json())
repos_data = response_repos.json()

for each_repo in repos_data:
    print(each_repo["name"])


