---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Troubleshooting"
aula: 7
titulo: "Docker Stats"
duracao: "02:59"
status: transcrita
conteudo_id: 574
video_id: "0b0dc674-386e-4172-a5d8-e889ba80f6f2"
temas: []
---

# Docker Stats

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Troubleshooting](dp05-m24-troubleshooting.md)

← [Docker Top](../m24-troubleshooting/dp05-m24-a06-docker-top.md) · [Docker exec](../m24-troubleshooting/dp05-m24-a08-docker-exec.md) →

## Transcrição

**[00:00]** Um outro ponto muito importante quando eu quero resolver um problema de execução na minha aplicação é saber quanto de recurso minha aplicação, meu container está consumindo. E para isso eu tenho o comando docker stats. Esse cara vai mostrar o consumo de recurso aqui dos meus containers. E se você reparar, ele mostra não só o consumo de CPU, mas também memória network e também a ior e um ponto muito importante é que você está olhando aqui ele está sempre que atualizando é e adicionando aqui fica confuso visualizar para facilitar aqui é o uso do espécie tem aqui alguns parâmetros que ajudam bastante, como por exemplo, o dock e você inserindo aqui no stream, ele vai mostrar aqui um exato momento, ele não vai simplesmente atualizar e ficar ali atualizando o tempo inteiro, ele vai mostrar esse exato momento e aí você consegue ver aqui, consumo de CPU, consumo de memória, consumo de network, de I. é consumo de Network de iO certo isso tudo ajuda você a entender mais o que que tá acontecendo na sua aplicação você pode inclusive pegar simplesmente aqui ó um container apenas eu posso colocar aqui docker container ls pegar aqui o id do container, ou o nome dele, e executar aqui sozinho, docker stats, passando o id ele mostra só aqui o do meu container eu posso colocar aqui também o docker ou melhor, docker stats, passando aqui

**[01:43]** o no stream, certo? Opa, no-stream. E colocando aqui o "-i", vai mostrar também os containers que estão parados. É claro que o container que está parado, ele normalmente não está consumindo ali recurso nenhum, né? Ele está parado, ele não vai consumir recurso. Então, você normalmente não vai utilizar esse cara. E eu posso também executar aqui, ó, o docker stats colocando aqui, ó, o no trunk e aí ele vai exibir aqui as informações pra mim, ó, de uma forma muito mais amigável, ele não vai ficar descendo aí o tempo inteiro ou melhor melhor ele vai exibir aqui é direto aqui ó vai imprimir várias vezes mas fica muito melhor de visualizar porque ele mesmo aqui ó vai descendo aqui o cursor para mim e eu consigo ver a atualização sem ter que ficar baixando o terminal o tempo inteiro então o docker stats ele vai ajudar você a ver consumo de recurso no seu container, nos seus processos e nas suas aplicações.

**[02:49]** Isso aqui ajuda muito porque, cara, consumo de recurso normalmente também está relacionado a problemas. Então, já anota aí também o Docker Stats.

---

← [Docker Top](../m24-troubleshooting/dp05-m24-a06-docker-top.md) · [Docker exec](../m24-troubleshooting/dp05-m24-a08-docker-exec.md) →
