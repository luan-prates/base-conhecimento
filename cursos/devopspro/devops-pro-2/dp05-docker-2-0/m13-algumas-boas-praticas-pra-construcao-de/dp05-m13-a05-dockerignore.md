---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Algumas boas práticas pra construção de imagem"
aula: 5
titulo: "Dockerignore"
duracao: "03:44"
status: transcrita
conteudo_id: 510
video_id: "4a863836-0f36-4025-8bcf-dd2c40b92985"
temas: []
---

# Dockerignore

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Algumas boas práticas pra construção de imagem](dp05-m13-algumas-boas-praticas-pra-construcao-de.md)

← [Uso inteligente das camadas](../m13-algumas-boas-praticas-pra-construcao-de/dp05-m13-a04-uso-inteligente-das-camadas.md) · [Quiz 06](../m14-quiz-06/dp05-m14-a01-quiz-06.md) →

## Transcrição

**[00:00]** Show de bola! Agora tem um detalhe muito importante aqui. Dessa forma que eu estou trabalhando aqui, utilizando a cópia do package.json, fazendo aqui o processo de cópia, eu estou pegando todos os arquivos que estão aqui e colocando para dentro da minha imagem. Mas pode acontecer de ter alguns arquivos que estão aqui no meu diretório, mas eu não quero levar isso para dentro da minha imagem. Pô, Fabrício, como assim? Mas eu não tenho que ter tudo ali que é necessário para criar a minha aplicação? Sim, mas eu posso ter ali alguns arquivos que estão como lixo ali que eu não vou utilizar para a imagem. Por exemplo, aqui no caso, eu estou com o meu projeto limpo, não o executei aqui localmente, não estou aqui desenvolvendo no ambiente.

**[00:47]** Mas vamos supor o seguinte, eu estou aqui criando o meu projeto, estou trabalhando com o meu projeto, e de repente, estou trabalhando aqui localmente, eu executei aqui o npm install localmente na minha máquina. O que vai acontecer quando eu executo aqui o npm install localmente na minha máquina o que que vai acontecer quando executa aqui o npm install localmente quando eu executo ele ele baixa aqui ó o Node modules né que são as dependências do projeto são todos esses arquivos aqui de dependência do projeto no meu ambiente aqui local, faz sentido ter esses caras, porque eu preciso executar a aplicação localmente. Mas, aqui para a minha imagem de container, para a minha imagem em Docker, não faz sentido. Por quê? Porque eu executo o npm install dentro da imagem. Eu baixo as dependências direto para dentro da minha imagem. Então, esses caras aqui, eles vão ser copiados e depois eu vou sobrescrever. E, esses caras aqui, eles vão ser copiados e depois eu vou sobrescrever. E aí você vai pensar assim, pô Fabrício, mas não tem problema, é só tirar o npm install e deixar isso quieto. Beleza, nesse meu cenário aqui, funciona.

**[01:57]** Mas, imagina que eu estou executando essa automação aqui, esse processo de construção da imagem, numa pipeline CICD. Eu não vou querer baixar as dependências dentro do agente da pipeline para poder criar a imagem. Eu quero fazer dessa forma aqui. Eu só quero otimizar o processo para não copiar um cara que eu não vou utilizar e ainda vou sobrescrever. Isso aqui é um exemplo do Node Modules. Pode ter outros arquivos aqui, como por exemplo, documentação do projeto, que, cara, você não vai copiar para dentro da imagem, mas está aí dentro do repositório. É ali que entra o recurso do Docker Ignore. No Docker Ignore, você consegue criar regras de arquivos e de diretórios onde você não vai copiar os arquivos para dentro da imagem parecido com o gitignore e para fazer isso é mole eu venho aqui tem um arquivo aqui junto com meu diretório bota docignore e aí eu coloco aqui as regras no mesmo formato do git ignore por exemplo eu posso colocar aqui que eu não quero o node modules e aí opa beleza esse diretório não vai mais ser copiado e aí quando eu executar aqui o processo de build esse cara não vai lá para imagem e aí eu ganho otimização não copiando beleza bom show de bola cara eu já mostrei aqui algumas boas práticas a gente ainda vai aprofundar mais na criação de imagens de containers mas cara com esse conhecimento aqui você já evoluiu bastante

**[03:39]** você já é capaz de criar muitas imagens de aplicação vamos agora seguir mais em frente

---

← [Uso inteligente das camadas](../m13-algumas-boas-praticas-pra-construcao-de/dp05-m13-a04-uso-inteligente-das-camadas.md) · [Quiz 06](../m14-quiz-06/dp05-m14-a01-quiz-06.md) →
