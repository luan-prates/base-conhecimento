---
tipo: material
curso: "Programa Profissional de Elite"
disciplina: "Docker Elite"
modulo: "Docker DevContainers"
aula: 5
titulo: "Desafio 4: Criando um DevContainer Completo para o Fake Shop"
duracao: ""
status: material
conteudo_id: 1209
video_id: ""
temas: []
---

# Desafio 4: Criando um DevContainer Completo para o Fake Shop

[Programa Profissional de Elite](../../00-programa-profissional-de-elite.md) › [Docker Elite](../pe03-docker-elite.md) › [Docker DevContainers](pe03-m04-docker-devcontainers.md)

← [Desafio 3: Criando um Ambiente Dev e Produção com Docker Compose](../m04-docker-devcontainers/pe03-m04-a04-desafio-3-criando-um-ambiente-dev-e-producao-com.md)

## Conteúdo

Após a implementação bem-sucedida do DevContainer no Kube News, a equipe da Rota42 decidiu expandir essa abordagem para outro projeto importante: o Fake Shop.

O Fake Shop é um projeto baseado em Python (Flask) e, assim como o Kube News, depende de um banco de dados PostgreSQL. Para garantir que os desenvolvedores tenham um ambiente de trabalho consistente e que a transição para produção seja mais eficiente, é necessário estruturar corretamente os ambientes de desenvolvimento e produção.

Agora, o desafio é replicar e adaptar as configurações do DevContainer para o Fake Shop, garantindo que os desenvolvedores possam trabalhar no projeto sem precisar configurar o ambiente manualmente e que a aplicação possa ser executada corretamente tanto em desenvolvimento quanto em produção.

##### Missão

1. Fazer um fork do repositório do Fake Shop e trabalhar na implementação do DevContainer dentro do repositório forkado.
2. Criar a estrutura do DevContainer para o Fake Shop, utilizando Python e Flask.
3. Criar dois Dockerfiles distintos: 

   - `.devcontainer/Dockerfile.dev` → Contendo ferramentas de desenvolvimento, como debug mode.
   - `Dockerfile` → Otimizado para produção, garantindo menor tamanho da imagem e melhor segurança.
4. Criar um `compose.yml` para rodar a aplicação no ambiente de produção.
5. Criar um `.devcontainer/docker-compose.override.yml` para modificar o comportamento do `compose.yml`, permitindo que o ambiente funcione corretamente no modo desenvolvimento com o DevContainer.
6. Adicionar variáveis de ambiente para separar os ambientes de desenvolvimento e produção.
7. Adicionar extensões ao DevContainer, garantindo que as seguintes ferramentas sejam carregadas automaticamente no VS Code ao iniciar o ambiente: 

   - Python ([link](https://marketplace.visualstudio.com/items?itemName=ms-python.python)) - Para suporte ao desenvolvimento em Python e Flask.
   - REST Client ([link](https://marketplace.visualstudio.com/items?itemName=humao.rest-client)) - Para testar APIs diretamente no VS Code.
   - Docker ([link](https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-docker)) - Para integração com Docker dentro do VS Code.
8. Documentar as instruções de uso no `README.md`, explicando claramente: 

   - Como rodar o ambiente em produção usando `compose.yml`.
   - Como rodar o ambiente em desenvolvimento com o DevContainer, utilizando `compose.yml` combinado com `.devcontainer/docker-compose.override.yml`.

##### Entrega

A entrega deve ser feita pelo fork do repositório [Fake Shop](https://github.com/KubeDev/fake-shop), com a implementação dos arquivos para os ambientes de desenvolvimento e produção.

Os arquivos esperados dentro do repositório forkado são:

![Estrutura de pastas](../../_materiais/1209-1.png)

---

← [Desafio 3: Criando um Ambiente Dev e Produção com Docker Compose](../m04-docker-devcontainers/pe03-m04-a04-desafio-3-criando-um-ambiente-dev-e-producao-com.md)
