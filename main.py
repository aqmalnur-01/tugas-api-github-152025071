import requests


def ambil_user(username: str):
    url = f"https://api.github.com/users/{username}"
    try:
        respons = requests.get(url, timeout=10)
        if respons.status_code == 200:
            return username, respons.json()
        return None
    except requests.RequestException:
        return None


if __name__ == "__main__":
    hasil = ambil_user("aqmalnur-01")
    if hasil is not None:
        nama_user, data = hasil
        print("Username:", nama_user)
    else:
        print("User tidak ditemukan atau gagal mengambil data.")


def ambil_repo(username):
    url = f"https://api.github.com/users/{username}/repos"
    respons = requests.get(url, timeout=10)
    if respons.status_code == 200:
        return respons.json()
    return None