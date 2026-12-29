---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Network"
aula: 7
titulo: "Rede none na prática"
duracao: "02:50"
status: transcrita
conteudo_id: 543
video_id: "d62ff7ab-9ed4-45fb-bfcd-24c80c5a95dc"
temas: []
---

# Rede none na prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Network](dp05-m19-network.md)

← [Rede Host na prática](../m19-network/dp05-m19-a06-rede-host-na-pratica.md) · [Como adicionar domínios no seu container](../m19-network/dp05-m19-a08-como-adicionar-dominios-no-seu-container.md) →

## Transcrição

**[00:00]** Para encerrar aqui os tipos de rede, eu quero te mostrar a rede do tipo None. Esse cara não vai estar vinculado a nenhuma rede. Se eu linkar um container a esse driver aqui, a esse tipo de rede, ele vai estar totalmente isolado. Dessa forma aqui. Eu vou vir aqui e vou isolar totalmente o container não vai ter adaptador de rede nada disso ele vai estar aqui completamente isolado para fazer isso docker container run vou "-it", aí eu vou botar aqui a minha imagem Ubuntu, barra bin, barra bash, ponto também importante, botar a network, botar aqui, network known, certo? Dessa forma.

**[01:05]** E aí, quando eu executar, ele vai criar aqui o meu container e ele não vai estar em rede nenhuma. Beleza? Vira aqui. Se eu rodar aqui docker container rs, tá aqui o meu Ubuntu. docker container inspect. Colocar aqui. Ele não tem aqui nenhuma interface de rede. Inclusive, se eu vir aqui, apt update. Ele nem vai funcionar. Por quê? Porque ele não tem nem conexão com a internet. Olha lá. Vai dar erro como ele tá isolado não tá em rede nenhuma ele não vai nem ter acesso à internet para fazer nenhum processo e aí você deve me perguntar por favor beleza por aqui que eu vou utilizar um container que não tem conectividade não tem nada disso você pode utilizar um container isolado, sem rede nenhuma, caso você queira rodar algum processo de transformação de arquivo. Você pode fazer o uso de volume, mapear o volume, isso vai funcionar, porque volume é diferente de network, e fazer alguma transformação ali, ler um arquivo, inserir em outro, você pode fazer para isso., mas de uma forma geral, eu só vejo o caso de uso nesse cenário, porque, cara, container ali isolado, sem conectividade nenhuma, acaba não fazendo tanto sentido, principalmente quando a gente fala em arquitetura de microserviços, você tem vários processos comunicando, persistindo dados e tal, mas nesse cenário, transformação de arquivo,

**[02:45]** utilizando um volume compartilhado e mapeado, aí faz sentido.

---

← [Rede Host na prática](../m19-network/dp05-m19-a06-rede-host-na-pratica.md) · [Como adicionar domínios no seu container](../m19-network/dp05-m19-a08-como-adicionar-dominios-no-seu-container.md) →
