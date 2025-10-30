# Projeto de Consumo da API do GitHub - Método de Ordenação

Este projeto cumpre a tarefa de consumir a API REST do GitHub, tratar os dados de resposta e aplicar um método de ordenação com base em uma das "features" (campos) disponíveis na API.

## Objetivo

O script `sort_repos_by_stars.py` se conecta à API do GitHub, busca todos os repositórios públicos de um usuário específico e os exibe no console, ordenados do maior para o menor com base no **número de estrelas** (`stargazers_count`).

Este é o **único método de ordenação** implementado, conforme solicitado.

## Como Usar

### Requisitos

* Python 3.x
* Biblioteca `requests` (instale com `pip install requests`)

### Execução

1.  **Edite o script `sort_repos_by_stars.py`**:
    Altere a variável `GITHUB_USERNAME` na linha 7 para o nome de usuário que deseja pesquisar.

    ```python
    GITHUB_USERNAME = "seu_usuario_aqui" 
    ```

2.  **Execute o script** no terminal:
    ```bash
    python sort_repos_by_stars.py
    ```

