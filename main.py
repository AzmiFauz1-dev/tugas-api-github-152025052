import requests


def ambil_user(username):
    """Mengambil data profil pengguna dari GitHub REST API."""
    url = f"https://api.github.com/users/{username}"
    try:
        respons = requests.get(url, timeout=10)
        if respons.status_code == 200:
            return respons.json()
        return None
    except requests.RequestException:
        return None


def ambil_repo(username):
    """Mengambil daftar repository publik pengguna dari GitHub REST API."""
    url = f"https://api.github.com/users/{username}/repos"
    try:
        respons = requests.get(url, timeout=10)
        if respons.status_code == 200:
            return respons.json()
        return None
    except requests.RequestException:
        return None


def tampilkan_profil(data):
    """Menampilkan informasi profil utama pengguna GitHub ke terminal."""
    print("\n=== Profil GitHub ===")
    print(f"Username     : {data.get('login')}")
    print(f"Nama         : {data.get('name')}")
    print(f"Public Repos : {data.get('public_repos')}")
    print(f"Followers    : {data.get('followers')}")
    print(f"Following    : {data.get('following')}")
    print(f"Dibuat pada  : {data.get('created_at')}")


def main():
    """Menjalankan alur utama pencarian profil dan repository GitHub."""
    username = input("Masukkan username GitHub: ").strip()
    if not username:
        print("Username tidak boleh kosong.")
        return

    profil = ambil_user(username)
    if profil is None:
        print(f"User '{username}' tidak ditemukan atau gagal mengambil data.")
        return

    tampilkan_profil(profil)

    repos = ambil_repo(username)
    print("\n=== 5 Repository Pertama ===")
    if repos:
        for repo in repos[:5]:
            nama_repo = repo.get("name")
            bahasa = repo.get("language") or "Tidak diketahui"
            print(f"- {nama_repo} ({bahasa})")
    else:
        print("Tidak ada repository publik atau gagal memuat daftar repository.")


if __name__ == "__main__":
    main()