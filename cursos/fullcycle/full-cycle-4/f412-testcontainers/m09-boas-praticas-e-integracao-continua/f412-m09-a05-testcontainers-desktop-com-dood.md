---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Testcontainers"
modulo: "Boas práticas e integração continua"
aula: 5
titulo: "Testcontainers Desktop com Dood"
duracao: "04:48"
status: transcrita
conteudo_id: 17146
video_id: "2f4847c2-ce32-484d-855f-af565d930387"
temas: []
---

# Testcontainers Desktop com Dood

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Testcontainers](../f412-testcontainers.md) › [Boas práticas e integração continua](f412-m09-boas-praticas-e-integracao-continua.md)

← [Testcontainers Desktop](../m09-boas-praticas-e-integracao-continua/f412-m09-a04-testcontainers-desktop.md) · [Testcontainers Cloud](../m09-boas-praticas-e-integracao-continua/f412-m09-a06-testcontainers-cloud.md) →

## Transcrição

**[00:01]** Nesta aula, nós vamos ver em funcionamento o teste containers desktop com os testes rodando dentro de um container, utilizando aquela mesma estratégia que nós tínhamos visto antes com o docker doodle, docker outside of docker. Nós vamos utilizar esse mesmo projeto como referência, mas o que nós devemos ter em mente é que tudo vai rodar de dentro do container. E nós teremos o container runtime strategy isso faz com que o sdk do testcontainers tente achar a maneira qual container runtime que você tem nós já falamos sobre o testcontainers.roast que é justamente encontrar o testcontainers.properties Ele vai extrair o servidor e fazer a comunicação. Então, obviamente, nós vamos ter que ter esse arquivo compartilhado dentro do container. Então, nós podemos acrescentar essa linha no nosso diretório de usuário pode colocar o testcontainers aqui na raiz do próprio projeto e compartilha com o diretório de usuário que vai rodar dentro do container se o meu usuário é node então é //home//node mais o arquivo e coloca-se ali readonly para que não se tenha nenhuma modificação dentro do container Quando ele achar essa estratégia, o que ele vai tentar fazer seria localhost na porta x que ele vai usar e obviamente localhost diz respeito ao próprio container, por isso

**[01:52]** que devemos usar aquela estratégia do host docker interno em que nós já habilitamos ela no extra hosts e mudamos o nosso etc barra hosts conforme nós já vimos aqui no curso então não tem mais nenhum segredo nós vamos entrar nessa pasta que é o exemplo 16 fazemos um docker compose up E agora, vamos entrar no container testes. bash e nós podemos até fazer um debug testcontainers como nós estamos no node para ver os logs aqui ele vai mostrar os logs específicos do testcontainers nós vamos ver essa parte de container runtime então vou executar npm run test source temos a pasta buildout docker compose já é suficiente só quero testar para ver se eu tenho algum container rodando exatamente somente este Aqui eu subi, então, vamos deixar os testes executarem. Então, aqui em cima, vamos pegar... Aqui nós já temos algumas informações relevantes. Então, desde o começo.

**[03:29]** Olha só, ele identificou o ponto testContainersProperties. Se não, ele não iria... Primeiro, ele pega essa estratégia. Elas ficam em uma pasta. Tem estratégia para o docker host. Esse testContainersHost também é outro. Você pode acessar o docker através de uma conexão TCP. Então, existem vários tipos. Você pode até prover uma estratégia personalizada para o docker. Então, ele encontrou essa estratégia, leu o arquivo, carregou as configurações, e aí viu que nós temos as duas configurações que apontam para o mesmo endereço. Então, ele vai tentar pegar as informações do Docker. Então, veja só, aqui está o host do Docker interno, enfim. Então, funcionou tudo corretamente. Nós podemos ver aqui o container reusado do Postgres que foi executado. Então, Uma vez que nós já fizemos a configuração, também fica muito simples. Então, nada impede de você usar o TestContainers Desktop, rodando os testes dentro de um container, ou até mesmo utilizando o DevContainer conectado com o VS Code, IDE da JetBrains, ou qualquer IDE que você queira que seja compatível.

---

← [Testcontainers Desktop](../m09-boas-praticas-e-integracao-continua/f412-m09-a04-testcontainers-desktop.md) · [Testcontainers Cloud](../m09-boas-praticas-e-integracao-continua/f412-m09-a06-testcontainers-cloud.md) →
