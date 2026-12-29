---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Fazendo um ambiente mais seguro"
aula: 10
titulo: "Trivy - Analise do Dockerfile"
duracao: "03:14"
status: transcrita
conteudo_id: 601
video_id: "b09b0467-977b-41fb-a9fb-59a908e78801"
temas: []
---

# Trivy - Analise do Dockerfile

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Fazendo um ambiente mais seguro](dp05-m27-fazendo-um-ambiente-mais-seguro.md)

← [Trivy - Introdução](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a09-trivy-introducao.md) · [Trivy - Scan de Imagem](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a11-trivy-scan-de-imagem.md) →

## Conteúdo

Documentação:
 https://aquasecurity.github.io/trivy/v0.48/docs/target/container_image/

## Transcrição

**[00:00]** Bom, então vamos lá. O primeiro recurso que eu quero mostrar para você é a análise do Dockerfile, da minha estrutura ali do Dockerfile. Então, eu vou utilizar aqui como exemplo o projeto caótico que a gente já estava utilizando aqui. Esse nome é bem sugestivo mesmo. Mas aqui, eu vou utilizar aqui o Dockerfile já com a imagem, utilizando o 18 Alpine, com os pacotes aqui. Eu vou fazer até o seguinte, eu vou fazer um rollback aqui no Express para a gente trabalhar com um projeto realmente com problemas de vulnerabilidade. Eu vou voltar tudo aqui, acho que vai ser melhor. Então, um projeto aqui original. aqui acho que vai ser melhor então o projeto aqui original e aí eu vou rodar aqui o escampa e verificar se tem algum problema em relação ao docker file então eu vou ver aqui, estou com o meu diretório aqui no projeto caótico na raiz do projeto o meu projeto está no src então aqui eu tenho que ter o TRIV instalado.

**[01:05]** No caso aqui, eu já tenho. E eu vou executar aqui o comando TRIV config, passando aqui o diretório, que no caso é o SRC. E ele vai fazer toda a verificação para mim. Então, olha lá. Eu executo. Ele não fala nada em relação à imagem, nada disso, porque o objetivo aqui não é esse. Ele verifica se o Dockerfile está seguindo todas as boas práticas para se criar uma imagem de container. No caso aqui, a gente vai ver que não está, porque faltam dois elementos. Falta eu adicionar o user, definir um usuário para o Dockerfile para eu poder executar o container como não root, no caso como eu estou agora, eu estou executando como root e ele também fala sobre adicionar aqui um health check e aqui embaixo ele tem o link do que você não fez e fala aqui mais sobre boas práticas aqui ó ele limpa sobre boas práticas do doc né fala aqui sobre a severidade na do da configuração que eu não fiz nada falta de definição do usuário e aqui ele sugere para fazer isso eu posso colocar ou não eu vou fazer o seguinte eu vou botar aqui o user só para a gente ver aqui como é que ele vai ficar certo vou botar aqui deixa eu ver aqui né colocar aqui o user botar aqui Fabrício mesmo só para a gente testar e aí você vai ver que ele já vai já vai diminuir, vai falar, só tem aí o health check. Poderia colocar aqui o health check também, certo?

**[02:47]** Colocar aqui um health check, se eu executar aqui, ele também vai verificar e falar, tá tudo de boa, não tem nenhum problema. Então, cara, esse aqui é o primeiro recurso do Trivi que, cara, é uma mão na roda, e esse cara não tem lá no Dockerscout, então já é um recurso que vale a pena você combinar aí os dois, o Dockerscout e o Triv.

---

← [Trivy - Introdução](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a09-trivy-introducao.md) · [Trivy - Scan de Imagem](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a11-trivy-scan-de-imagem.md) →
