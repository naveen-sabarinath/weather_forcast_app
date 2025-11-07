import requests

API="f20ac0d013fc2c05ff91cc2cfd4438b5"

def get_data(place,days=None,option=None):
    
    url = f"https://api.openweathermap.org/data/2.5/forecast?q={place}&appid={API}"
    response = requests.get(url)
    data = response.json()
    n_days=days*8
    r=[]
    
    for i in range(n_days):
        df= data['list'][:n_days]

    if option == "Temperature":
        for item in df:
            temp = item["main"]["temp"]
            r.append(temp)

    elif option == "sky":
        for item in df:
            sky = item["weather"][0]["main"]
            r.append(sky)
    
    return r


if __name__ == "__main__":
    d= get_data(place="london", days=3, option="sky")
    print(d)

