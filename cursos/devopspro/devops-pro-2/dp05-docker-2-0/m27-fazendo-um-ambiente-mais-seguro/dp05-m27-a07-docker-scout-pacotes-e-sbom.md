---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Fazendo um ambiente mais seguro"
aula: 7
titulo: "Docker Scout - Pacotes e SBOM"
duracao: "05:18"
status: transcrita
conteudo_id: 598
video_id: "0f8759d9-8e0c-4b7b-84dd-4b518e23c267"
temas: []
---

# Docker Scout - Pacotes e SBOM

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Fazendo um ambiente mais seguro](dp05-m27-fazendo-um-ambiente-mais-seguro.md)

← [Docker Scout - Segunda correção da imagem](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a06-docker-scout-segunda-correcao-da-imagem.md) · [Docker Scout - Políticas](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a08-docker-scout-politicas.md) →

## Transcrição

**[00:00]** Outro recurso bem interessante do Docker Scout é o Sboom, ou Software Bill of Materials. O que é isso? Basicamente, o Docker Scout faz uma lista com o inventário de pacotes de cada imagem que você tem aqui, linkado a ele, rodando nele. Se você vir aqui, a gente acabou vendo também no decorrer aqui da aplicação mas aqui vou deixa eu ver aqui em cubedev mas se eu vir aqui ó em imagens eu consigo verificar é tudo que eu tenho aqui de pacote dentro de cada imagem vendo aqui ó na tag aqui, image layers, eu consigo ver todos os pacotes que eu tenho nessa imagem. No caso aqui do Alpine, se eu avançar aqui mais eu consigo ver do NPM, tudo que eu tenho em relação à aplicação do Node, as dependências do Node.js, que é o Node versão 18.19.0.

**[01:09]** Então, eu consigo ter essa lista de materiais, lista de pacotes. Por isso o nome Sboom, ou Software Bill of Materials. Então, eu consigo ter tudo o que tem rodando nos meus softwares. Aqui eu consigo visualizar por imagem. Vindo aqui direto pela imagem, eu vejo na imagem. Mas eu consigo aqui em cima, em packages, verificar o inventário de tudo. Tudo que eu tenho, todos os pacotes, todos os packages que eu tenho aqui em todas as minhas imagens em todas as aplicações que eu tenho aqui é sendo gerenciadas pelo docker scout e aí ele me mostra é a aplicação não é o melhor o pacote o tipo que no caso é npm a quantidade de versões que eu uso e quantas imagens estão utilizando aqui no caso só tem, só tem uma imagem, mas deixa eu ver aqui no meu pessoal, que é o Fabrício Veronese, que tem mais de uma imagem.

**[02:11]** Cadê? Está aqui, ó. Eu tenho mais de uma imagem aqui nele e aí eu consigo ver muito mais pacotes. Inclusive, eu tenho aqui o conversão temperatura, que é em Node, e eu tenho também o Rotten Potatoes, que é em Node, eu tenho também o Rotten Potatoes que é em Python. Então, se eu vir aqui em Package, aqui, ó, eu tenho um pacote do PIP, do NPM, Debian, porque eu estou utilizando uma imagem baseada no Debian, eu tenho o APK, eu tenho aqui diversos pacotes. Então, eu consigo ter todo o inventário do que eu tenho nas minhas aplicações. do que eu tenho nas minhas aplicações. E para a gestão de software, gestão de dependências e gestão de vulnerabilidades, isso aqui ajuda muito. Eu consigo ver aqui, inclusive, as vulnerabilidades de tudo. Ele me dá um inventário de tudo.

**[02:57]** Aqui, no caso, eu não mexi e tenho aqui realmente vulnerabilidades porque é um ambiente meu aqui de teste. Mas eu consigo ter um controle individual de cada imagem ou um controle de todos, de todos esses casos, uma visão mais macro, uma visão mais alto nível de todas as imagens. Aqui, ele mostra o código CVE da vulnerabilidade e quais imagens que ele detectou com essa vulnerabilidade além dos pacotes. Então, quando a gente fala em gestão de software, você também ter esse inventário, você ter essa lista de materiais, você ter o S-Boom ajuda bastante. Aqui eu mostrei no dashboard. Como eu disse, eu tenho que estar aqui com ele cadastrado, tudo rodando e tal, ele vai estar escaneando constant constantemente mas eu posso fazer isso também via linha de comando eu posso ver aqui ó docker scout sboom que é o software Bill of materials e meu inglês fantástico né mas aqui Mas aqui, ó, cubedev.io barra imagem caótica.

**[04:09]** Vou pegar aqui do primeiro, ou melhor, do último que eu fiz, que é o v4. Se eu executar, ele me dá toda a lista completa dos pacotes. E aqui, no caso, ele está utilizando o formato JSON. E aqui, no caso, ele está utilizando o formato JSON. Ou eu posso também utilizar aqui o mesmo comando e passar aqui o format. Opa, vou botar aqui, ó. Format como list. E aí, eu executo aqui e ele me dá uma lista. Eu posso, inclusive, vir aqui, né? Colocar aqui, ó. Como lista.txt. Ele vai me entregar aqui. E aí ganho aqui cadê a lista.txt eu tenho aqui ó o txt com todo o conteúdo aqui com todas as minhas é a das minhas dos meus pacotes aqui da minha imagem. Então, cara, isso aqui ajuda muito na gestão dos seus softwares.

**[05:10]** Então, cara, fica de olho nisso, inclusive para você verificar as vulnerabilidades de cada pacote.

---

← [Docker Scout - Segunda correção da imagem](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a06-docker-scout-segunda-correcao-da-imagem.md) · [Docker Scout - Políticas](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a08-docker-scout-politicas.md) →
