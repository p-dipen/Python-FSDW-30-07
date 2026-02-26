import requests

def get_user():
    url = "https://jsonplaceholder.typicode.com/users/1"
    # urlInvalid = "https://jsonplaceholder.typicode.com/invalid"

    try:
        response = requests.get(url)
        # Timeout Request
        # response = requests.get(url,timeout=0.0001)
        
        # Force 404/Bad server error 
        # response = requests.get(urlInvalid)

        response.raise_for_status()

        if response.status_code == 200:
            raise Exception("Raise Condition")
            data = response.json()
            print(data)
            print("User name:", data["name"])
            print("Email:", data["email"])
        else:
            print("Failed to fetch data")
    
    except requests.exceptions.HTTPError as e:
        print("HTTP error occurred:", e)
    except requests.exceptions.Timeout:
        print("Timeout error")
    except:
        print("Unhandle exception")
    finally:
        print("Finally the code")
    


if __name__ == "__main__":
    # Main func you want to call
    get_user()