---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Estratégias de Atualização da sua Aplicação"
aula: 5
titulo: "Ramped - Introdução"
duracao: "02:21"
status: transcrita
conteudo_id: 845
video_id: "78bf64b5-221d-4ff8-835d-46ad6f880354"
temas: []
---

# Ramped - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Estratégias de Atualização da sua Aplicação](dp06-m16-estrategias-de-atualizacao-da-sua.md)

← [Recreate - Prática](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a04-recreate-pratica.md) · [Ramped - Prática](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a06-ramped-pratica.md) →

## Transcrição

**[00:00]** Agora vamos falar sobre o Rampage Deployment. Como é que funciona um deploy utilizando o Rampage Deployment? Quando eu utilizo o Rampage Deployment, eu vou fazer a migração aqui da minha versão progressivamente. Eu vou aos poucos eliminando aqui um pod antigo e criando aqui um novo. antigo e criando aqui um novo ou eu posso também criar um pod novo da minha nova versão da minha aplicação e depois eliminar o antigo tudo depende de como você configura isso no kubernetes mas eu vou fazer a troca progressivamente criando um pó de novo e quando ele tiver em execução eliminando um pódio antigo ou eliminando um pódio antigo e criando um novo ou eu posso fazer a combinação dos dois também tá permitir que ele elimine o antigo e crie um novo simultaneamente tudo isso depende de como você vai fazer a configuração beleza a vantagem aqui é que eu tenho um downtime zero da minha aplicação e eu consigo progressivamente fazer aqui a atualização da minha da minha aplicação mas eu aqui eu posso precisar de hardware extra eu posso precisar de recurso computacional extra porque eu tô criando aqui um pod novo sem eliminar o antigo ou eu posso ter uma diminuição das minhas réplicas atuais na da quantidade de réplicas que eu tenho em execução para poder criar um novo porque dependendo da regra que eu coloco eu elimino um antigo né E aí

**[01:42]** eu tô perdendo aqui a quantidade de réplicas atuais, e enquanto ele estiver criando aqui o novo, eu vou ter um número menor, e aí ele vai depois, claro, se ajustando. Então, eu posso ter ou não redução de recebimento de workload, de capacidade de escala, por conta dessa redução dos pods antigos para poder criar os novos ou eu vou precisar de recurso computacional extra aí sou eu que vou escolher na cada escolha é uma perda certo mas vamos fazer aqui agora a criação na prática do Remped deployment

---

← [Recreate - Prática](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a04-recreate-pratica.md) · [Ramped - Prática](../m16-estrategias-de-atualizacao-da-sua/dp06-m16-a06-ramped-pratica.md) →
