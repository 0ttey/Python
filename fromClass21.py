import requests
url="https://jsonplaceholder.typicode.com/posts"

def fetch_data():
    response=requests.get(url)
    # print(response)
    return response.json()

data=fetch_data()
print(type(data))
# pyData=json.dumps(data)
# print(pyData)
for post in pyData:
    print(post["title"])