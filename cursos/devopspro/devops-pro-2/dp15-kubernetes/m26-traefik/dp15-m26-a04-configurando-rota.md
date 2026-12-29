---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Traefik"
aula: 4
titulo: "Configurando Rota"
duracao: "06:15"
status: transcrita
conteudo_id: 199
video_id: "be1f3a51-b59a-4e51-b6e1-8d6ae217bfcb"
temas: []
---

# Configurando Rota

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Traefik](dp15-m26-traefik.md)

← [Criando a Aplicação de Exemplo](../m26-traefik/dp15-m26-a03-criando-a-aplicacao-de-exemplo.md) · [Middleware](../m26-traefik/dp15-m26-a05-middleware.md) →

## Transcrição

**[00:00]** Agora vamos entender como inserir Midware nas nossas rotas. Existe uma porrada de Midware disponíveis no Traffic. Todas elas estão lá na documentação. Eu vou colocar o link aí embaixo na plataforma para vocês darem uma olhada. Mas aqui, como exemplo, eu vou utilizar o Rate Limit. O Rate Limit limita a quantidade de requisições que um endpoint vai receber em um certo intervalo de tempo. Assim, eu garanto que eu não vou ter ali uma sobrecarga de requisições que um endpoint vai receber em um certo intervalo de tempo. Assim eu garanto que eu não vou ter uma sobrecarga de requisições em um endpoint. Para criar o nosso Midware, para inserir o Midware na nossa rota, eu preciso primeiro ter o Midware. Então a gente vai primeiro criar o Midware. Só que antes eu quero fazer um teste eu vou fazer um teste de carga que utilizando a ferramenta chamada forte que serve para fazer testes de carga simples ele não dá muito detalhe do que ele tá fazendo mas para cá porque a gente vai utilizar atende muito bem e ele roda em docker é bastante interessante eu vou colocar o link dele aí também na plataforma então eu vou fazer um teste aqui com ele, eu vou executar ele dentro do docker docker container run fortio barra fortio load http dois pontos, barra barra veronese.net executo e começa a fazer a execução e olha lá, beleza, ele me deu o resultado aqui tudo retornou com um code 200

**[01:42]** é claro que ele vai retornar 200 né tá tudo lá no ar tá tudo funcionando ó minha aplicação tá funcionando de boa mas agora eu vou colocar esse rate limit eu vou limitar a quantidade de request que eu vou receber e para isso primeiro tem que criar o middleware, então vou criar aqui mais um arquivo para o middleware, certo? está aqui criado, e eu vou botar aqui API version traffic .container .us .us Barra. V1. Alfa.

**[02:29]** 1. Kind. Middleware. Metadata. Vou botar aqui o name como. Hate limit. Vou botar aqui o name como hate limit. Vou botar aqui o spec, hate limit. Opa, hate limit. E agora eu vou setar os valores. O primeiro deles é o average. é o average esse cara é o que vai determinar a quantidade máxima de requisições que eu vou tratar no caso aqui eu vou colocar 5 e depois eu vou colocar o period que é a quantidade de tempo aí o range de tempo que eu vou tratar essa quantidade de requisições que eu vou suportar essa quantidade de requisições então aqui eu tô acertando que eu vou aceitar cinco requisições por segundo certo ctr apply-f middleware executo foi vamos dar uma olhada ctr get middleware tá lá vou executar aqui kubectl describe middleware Está aqui também, que eu configurei.

**[04:10]** Tudo certo. Ok. E agora, para vincular esse middleware à minha rota, eu tenho que mudar lá o meu ingress route. Eu tenho que adicionar logo aqui embaixo os meus middlewares só que no caso aqui é um só vou colocar aqui o name do meu middle que no caso é o rateLimit vou salvar e aplico aqui novamente o meu meu ingress route apply f ingress route aplicou beleza então agora tá limitado o número de requisições para o meu endpoint agora vamos fazer o teste só que com o middleware limitando a quantidade de acesso.

**[05:05]** Eu vou utilizar o Forte novamente. Então vou executar aqui docker container run Forte load http://veronese.net executo e aqui ó ele já começou a retornar 429 se a gente for dar uma olhada 429 é um status de toManyRequest. Aqui, ele recebeu 19,200, ok, e 21,429.

**[05:51]** Vamos dar uma olhada aqui. HTTP, status code 429, aqui, toManyRequest. Ele diz que eu tive muitas requisições nesse endpoint nesse período de tempo então aqui eu consegui inserir um middleware limitando a quantidade de requisições no meu endpoint

---

← [Criando a Aplicação de Exemplo](../m26-traefik/dp15-m26-a03-criando-a-aplicacao-de-exemplo.md) · [Middleware](../m26-traefik/dp15-m26-a05-middleware.md) →
