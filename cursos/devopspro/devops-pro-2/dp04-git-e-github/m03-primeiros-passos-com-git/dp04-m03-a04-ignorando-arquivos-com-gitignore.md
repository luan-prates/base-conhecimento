---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Git e GitHub"
modulo: "Primeiros passos com Git"
aula: 4
titulo: "Ignorando arquivos com .gitignore"
duracao: "05:08"
status: transcrita
conteudo_id: 25
video_id: "795a814c-ae40-48ca-9ce3-42d2a2e229ae"
temas: []
---

# Ignorando arquivos com .gitignore

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Git e GitHub](../dp04-git-e-github.md) › [Primeiros passos com Git](dp04-m03-primeiros-passos-com-git.md)

← [Gerenciamento de Commits](../m03-primeiros-passos-com-git/dp04-m03-a03-gerenciamento-de-commits.md) · [Introdução](../m04-branches/dp04-m04-a01-introducao.md) →

## Conteúdo

Exemplos de uso do GitIgnore:

[https://drive.google.com/file/d/1I0uTKeMAEOX2FA8OgUDx5gMJZrbaa4FB/view?usp=drive_link](https://drive.google.com/file/d/1I0uTKeMAEOX2FA8OgUDx5gMJZrbaa4FB/view?usp=drive_link)

## Transcrição

**[00:00]** Bom, show de bola que nós conseguimos adicionar arquivo, alterar o arquivo, adicionar o commit, detonar commit, voltar atrás com o commit. Enfim, conseguimos começar a gerenciar as versões de um código. Mas pode acontecer o seguinte. Vamos imaginar o seguinte aqui. Deixa eu abrir aqui o VS Code. Vamos imaginar que isso aqui é um diretório com código né eu tô programando aqui é muito comum quando eu tô desenvolvendo aplicações né eu fazer todo aquele processo de compilação do código para poder executar aqui fazer debug no meu ambiente enfim eu trabalhar esse código e muitas vezes dependendo da tecnologia que você está trabalhando, existem os arquivos compilados, os arquivos de log da execução, enfim, são adicionados alguns arquivos no diretório de trabalho.

**[00:56]** Então, eu posso ter aqui, por exemplo, uma pasta com um arquivo BIM, onde eu posso ter lá minhas DLLs, meus arquivos de compilação. E esses arquivos, eles não podem subir para o meu repositório. Primeiro que é arquivo desnecessário. Eu vou subir para o meu repositório de bobeira. Imagina se toda vez que eu estou desenvolvendo, ou alguém da minha equipe está desenvolvendo, subir os binários, subir o compilado do projeto que está sendo desenvolvido. Cara, não é interessante. Eu preciso criar esse binário, esse entregável, utilizando uma pipeline, fazendo um processo de CI.

**[01:43]** Não vou fazer isso aqui. Então, esse diretório, bin e outros, arquivo.log, vamos botar aqui, sei lá, arquivo.log, não, mas aqui, dados.log, vamos botar assim. Esse cara e a pasta bin, eles não podem subir. Então, o meu repositório Git aí precisa ignorar esses arquivos. Porque se não, imagina o seguinte. Se eu vir aqui, ó, git status, né? O meu arquivo dado.log vai estar aqui. Deixa eu adicionar um arquivo aqui na pasta. Ele não vai botar para subir nada deixa eu botar aqui sei lá é executo main.exe vou botar aqui pronto beleza eu viro aqui agora com o git status, ele vai falar, olha, tem aqui o conteúdo da pasta bin, dados.log, né? Então, cara, eu não quero subir esses caras, eu não quero nem que eles entrem aqui no git status, né? Porque eu posso acabar vindo aqui, né? git add.ipa, adicionar por acidente, mas eu não quero nem que eles sejam rastreados ali pelo meu repositório. Para isso, eu preciso criar o arquivo gitignore.

**[03:10]** O arquivo gitignore é um arquivo onde eu especifico regras de arquivos e diretórios para que o repositório git não leve eles em consideração. Então, eu venho aqui e boto git e gnor você vê que até mudou aqui o padrão né então se eu colocar aqui asterisco.log ele não vai mais reconhecer o dados.log e se eu colocar aqui ó bem barra mesma coisa ele não vai reconhecer ali o bingo eu viro aqui agora o botão git status a lá ele não reconhece mais ele só reconhece aí o git ignore que realmente aí eu quero ter um git ignore vou até adicionar aqui vou botarar aqui um git add e um git commit com a mensagem aqui adicionando o git ignore então é uma boa prática você ter o arquivo git ignore para você especificar os arquivos que não vão ser adicionados nunca no seu repositório. Fabrício, existe um padrão para eu colocar aqui, para eu especificar aqui os formatos, um padrão para especificar o gitignore você pode inserir esses padrões aqui no arquivo.

**[04:53]** É importante que seja um em cada linha, mas eu vou colocar o PDF aí para você ver com calma e saber como especificar o padrão para que ele ignore aqui e não suba nenhum arquivo que você não queira.

---

← [Gerenciamento de Commits](../m03-primeiros-passos-com-git/dp04-m03-a03-gerenciamento-de-commits.md) · [Introdução](../m04-branches/dp04-m04-a01-introducao.md) →
