import requests

API="f20ac0d013fc2c05ff91cc2cfd4438b5"

def get_data(place,days=None):
    
    url = f"https://api.openweathermap.org/data/2.5/forecast?q={place}&appid={API}"
    response = requests.get(url)
    data = response.json()
    n_days=days*8
    df= data['list'][:n_days]
    return df


if __name__ == "__main__":
    d= get_data(place="london", days=3)
    print(len(d))

