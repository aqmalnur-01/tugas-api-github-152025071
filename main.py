import requests


def ambil_user(username: str):
    url = f"https://api.github.com/users/{username}"
    try:
        respons = requests.get(url, timeout=10)
        if respons.status_code == 200:
            return respons.json()
        return None
    except requests.RequestException:
        return None


def ambil_repo(username: str):
    url = f"https://api.github.com/users/{username}/repos"
    try:
        respons = requests.get(url, timeout=10)
        if respons.status_code == 200:
            return respons.json()
        return None
    except requests.RequestException:
        return None


def tampilkan_profil(data: dict):
    print("\n=== PROFIL GITHUB ===")
    print(f"Username (login)  : {data.get('login')}")
    print(f"Nama              : {data.get('name')}")
    print(f"Public Repos      : {data.get('public_repos')}")
    print(f"Followers         : {data.get('followers')}")
    print(f"Following         : {data.get('following')}")
    print(f"Tanggal Dibuat    : {data.get('created_at')}")


if __name__ == "__main__":
    username = input("Masukkan username GitHub: ").strip()
    data_user = ambil_user(username)

    if data_user is None:
        print("User tidak ditemukan.")
    else:
        tampilkan_profil(data_user)

        daftar_repo = ambil_repo(username)
        print("\n=== 5 REPOSITORY PERTAMA ===")
        if daftar_repo:
            for repo in daftar_repo[:5]:
                nama_repo = repo.get("name")
                bahasa = repo.get("language") or "Tidak diketahui"
                print(f"- {nama_repo} | Bahasa: {bahasa}")
        else:
            print("Tidak ada repository publik atau gagal mengambil data repository.")