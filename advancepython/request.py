import requests
r = requests.get("https://api.github.com/users/Muntahaurooj")
# print (r.text)
with open("Muntahaurooj.txt","w")as f:
    f.write(r.text)