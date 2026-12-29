---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Git e GitHub"
modulo: "Branches"
aula: 6
titulo: "Git tag"
duracao: "04:33"
status: transcrita
conteudo_id: 32
video_id: "ddcb16fe-5f93-49ab-bc9b-8c70651c5251"
temas: []
---

# Git tag

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Git e GitHub](../dp04-git-e-github.md) › [Branches](dp04-m04-branches.md)

← [Cherry pick](../m04-branches/dp04-m04-a05-cherry-pick.md) · [Introdução](../m05-repositorio-local-e-remoto/dp04-m05-a01-introducao.md) →

## Transcrição

**[00:00]** Nós já vimos aqui que o commit representa o snapshot ou um ponto único na minha linha do tempo quando eu estou gerenciando aqui o meu repositório de arquivos no Git, certo? Mas pode acontecer de que um desses commits representa um marco, algo realmente muito importante na evolução desse projeto como por exemplo uma versão final, uma 1.0 uma versão 2.0 e simbolizar isso só com um commit é fraco né eu preciso realmente criar um marco naquele commit um marco naquele momento e para isso eu tenho um git tag quando você adiciona uma tag você deixa claro ali um marco que representa aquele comit pode ser uma versão estável pode ser uma evolução algo desse tipo então agora vamos entender como trabalhar gerenciando tags no seu repositório git utilizando o git tag então aqui ó deixa eu voltar aqui na minha tela eu tenho o comando git tag o git tag vai estar as tags do meu repositório aqui eu não tenho nenhuma tag não tenho nada aqui no meu no meu repositório então vamos adicionar uma deixa eu ver aqui primeiro ver se eu tô na branch main não estou eu vou ver aqui né checkout e vou na minha branch main primeiro ok agora sim git branch tô aqui na minha main e para criar uma tag deixa eu primeiro só pegar aqui né o log adicionando o arquivo

**[01:40]** main vou criar aqui uma tag para esse commit certo e para criar essa tag é muito simples eu vou vir aqui agora e vou executar o git tag vou especificar aqui a minha tag vou botar aqui versão 2.0 calma que você vai ver e vou adicionar aqui a mensagem botando aqui botando aqui é versão versão 2.0 certo executo agora git tag eu tenho a minha tag 2.0, beleza, eu criei aqui a 2.0, mas se eu voltar aqui no git log, vamos botar aqui um commit aqui embaixo, vamos pegar esse merge aqui, fit arquivo xpto.

**[02:36]** Esse cara é a minha versão 1.0, só que eu esqueci de colocar tag nele, não consegui colocar ele no momento, alguém esqueceu. Vamos fazer o seguinte, vamos adicionar esse cara agora. Eu vou pegar esse hash, vou colar aqui, vou dar um zoom aqui para ficar melhor, e eu vou agora adicionar aqui a tag nesse carinha git tag mesma coisa botar aqui menos a vou botar aqui versão 1.0 e vou botar aqui a mensagem versão 1.0 e agora eu vou adicionar aqui no final o resto do meu comit, executo, vem aqui agora git tag, tem agora as duas tags, a v1 e a v2, e se eu quiser ver aqui os detalhes, eu venho e boto aqui git show 2.0 e ele mostra aqui os detalhes dessa minha tag qual o commit que representa o que foi feito e por aí vai beleza agora coloquei errado esse cara a minha 2.0 esse meu último commit não vai ser 2.0, não tem problema, eu posso remover também, utilizando git tag "-d", vou botar aqui v2.0, deleto, eu viro aqui git log, não está lá mais, a 2.0, mas

**[04:19]** se eu viro aqui embaixo, eu tenho a tag versão 1.0. Ok? Então, sempre que você quiser criar um marco no seu projeto, você utiliza o Git Tag.

---

← [Cherry pick](../m04-branches/dp04-m04-a05-cherry-pick.md) · [Introdução](../m05-repositorio-local-e-remoto/dp04-m05-a01-introducao.md) →
