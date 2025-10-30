import requests
import sys
from datetime import datetime

GITHUB_USERNAME = "Leonardo-PiresF" 

def fetch_user_repositories(username):
    api_url = f"https://api.github.com/users/{username}/repos"
    print(f"Buscando repositórios para o usuário: {username}...")
    print(f"URL da API: {api_url}")

    try:
        params = {'sort': 'created', 'per_page': 100}
        response = requests.get(api_url, params=params)
        response.raise_for_status() 
        return response.json()
    
    except requests.exceptions.RequestException as e:
        print(f"Erro ao acessar a API do GitHub: {e}", file=sys.stderr)
        return None

def display_sorted_list(repos_list, limit=15):
    print(f"\n--- Exibindo o ÚNICO Método de Ordenação: Por Estrelas (Decrescente) ---")
    print(f"Mostrando os {min(len(repos_list), limit)} repositórios mais estrelados:")
    if not repos_list:
        print("Nenhum repositório encontrado para exibir.")
        return
    
    print(f"{'Estrelas':<10} | {'Nome do Repositório':<40}")
    print("-" * 53)
    for i, repo in enumerate(repos_list):
        if i >= limit:
            break

        stars = repo.get('stargazers_count', 0)
        name = repo.get('name', 'N/A')
        print(f"{stars:<10} | {name:<40}")

def main():
    repos = fetch_user_repositories(GITHUB_USERNAME)

    if repos:
        print(f"\nTotal de repositórios encontrados: {len(repos)}")
        print("Aplicando o método de ordenação por 'stargazers_count'...")
        
        repos_sorted_by_stars = sorted(
            repos, 
            key=lambda repo: repo.get('stargazers_count', 0), 
            reverse=True 
        )

        display_sorted_list(repos_sorted_by_stars)

    else:
        print("Não foi possível buscar os repositórios.")

if __name__ == "__main__":
    main()