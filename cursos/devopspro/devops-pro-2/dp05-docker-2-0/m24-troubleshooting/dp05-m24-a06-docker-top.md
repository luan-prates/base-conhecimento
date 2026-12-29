---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Troubleshooting"
aula: 6
titulo: "Docker Top"
duracao: "02:21"
status: transcrita
conteudo_id: 573
video_id: "fd623859-492c-4e38-9646-06749e9c4f8c"
temas: []
---

# Docker Top

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Troubleshooting](dp05-m24-troubleshooting.md)

← [Docker inspect](../m24-troubleshooting/dp05-m24-a05-docker-inspect.md) · [Docker Stats](../m24-troubleshooting/dp05-m24-a07-docker-stats.md) →

## Transcrição

**[00:00]** Muitas vezes, quando você está verificando o que está acontecendo com o container, com a sua aplicação, você vai precisar ver quais processos estão sendo executados no container naquele momento. E é aí que entra o Docker Top. O Docker Top vai listar os processos de execução no container. Então, por exemplo, eu tenho aqui Docker Container LS. Tem uma porrada de container aqui em execução. Então, eu vou pegar o id aqui de um container, posso pegar o nome também, todas as vezes que eu coloco o id aqui em um comando, o nome também vai funcionar, então se eu colocar aqui docker top, colocando aqui o nome do container e executar, ele mostra para mim os processos em execução nesse exato momento dentro do container. Você deve estar perguntando, pô Fabrício, mas cara, uma porrada de processo aí, eu não tenho que ter ali só um processo, uma aplicação rodando no container?

**[00:53]** Sim, mas aqui no caso, como eu estou rodando o Nginx, ele cria ali vários processos filhos, e cria vários subprocessos, é normal isso acontecer. Mas por exemplo, deixa eu pegar aqui um outro exemplo aqui, vou aumentar aqui um pouquinho e executar docker container run menos d, menos p, 8080, vou botar aqui 8181, não sei se eu estou utilizando a porta 8080, colocar aqui 8080, não, vou botar aqui o meu namespace, né, Fabrício Veronese, barra conversão temperatura, colocando aqui V1, executo, eu vou executar aqui, ó, a minha aplicação conversão temperatura, certo?

**[01:44]** Tá aqui, ó, rodando, se eu vir aqui, ó, o conversão temperatura, certo? Está aqui rodando. Se eu vir aqui, o conversão temperatura está aqui rodando, 81, 81. E se eu executar agora pegando aqui o container ID docker top, colocando aqui o ID do container, ele mostra aqui para mim o processo e execução do Node Server. Aí eu só tenho realmente um processo que ele não vai criar subprocessos. Mas esse comando docker top vai ajudar muito também a você visualizar e entender mais a execução do que está acontecendo no seu container.

---

← [Docker inspect](../m24-troubleshooting/dp05-m24-a05-docker-inspect.md) · [Docker Stats](../m24-troubleshooting/dp05-m24-a07-docker-stats.md) →
