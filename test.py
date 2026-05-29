import requests

url = "http://127.0.0.1:5000/predict"

data = {

    "features":[
        1,
        0,
        0,
        1,
        5,
        2,
        50,
        1000,
        1,
        0,
        1,
        0,
        0,
        1,
        70,
        2000,
        0,
        1,
        0
    ]
}

response = requests.post(url, json=data)

print(response.json())