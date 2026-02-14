import requests

def check_link(url):
    try:
        response = requests.head(url, timeout=5)
        return response.status_code == 200
    except:
        return False

if __name__ == "__main__":
    test_url = "http://exemplo.com/stream1.m3u8"
    if check_link(test_url):
        print(f"Link {test_url} está ONLINE")
    else:
        print(f"Link {test_url} está OFFLINE")
