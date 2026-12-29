---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Traefik"
aula: 5
titulo: "Middleware"
duracao: "05:30"
status: transcrita
conteudo_id: 200
video_id: "c0c5a0b7-def9-4825-8084-61f850b19ad1"
temas: []
---

# Middleware

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Traefik](dp15-m26-traefik.md)

← [Configurando Rota](../m26-traefik/dp15-m26-a04-configurando-rota.md) · [Dashboard](../m26-traefik/dp15-m26-a06-dashboard.md) →

## Transcrição

**[00:00]** Um recurso irado que o Traffic também tem é a visualização das rotas, todos os recursos dele, todos os objetos do Traffic em um dashboard. Só que eu não tenho acesso a esse dashboard aqui ainda. Ele está lá no meu Kubernetes, já está instalado quando eu fiz o uso do Helm, só que eu não tenho acesso. E para ter acesso aqui, eu vou utilizar um ingress route para acessar o meu dashboard. Então, eu vou criar esse cara aqui para poder utilizar o dashboard. Vou botar aqui dashboard.yaml e eu vou criar aqui o meu ingress route. ingressRoute metadata name-bord vou botar aqui no namespace do traffic system faz sentido, ele está lá no meu traffic system spec vou botar aqui entry points

**[01:40]** entry points points entre points, coloca aqui o meu web, routes, vou colocar aqui o match, e eu vou usar o host só que aqui eu vou botar o meu eu tenho lá um service criado que o traffic cria que é o opa kind traffic service beleza vou aplicar aqui kubectl apply f dashboard criou agora eu vou tentar acessar esse cara deixa eu até copiar aqui o url coloco aqui tá lá o meu dashboard e você vê que ele mapeia aqui para mim as minhas rotas bota aqui a saúde das minhas rotas os

**[03:27]** CERSs os MIDORs tem tudo aqui configurado ele diz aqui ó quais são os providas eu posso utilizar kubernetes single sou kubernetes CRD aqui no caso para conectar um traffic pilot mas a gente não vai utilizar, aqui as notificações, aqui no caso o disco é registrado, eu não vou fazer nada disso, e aqui ele me mostra as minhas rotas HTTP, minhas rotas TCP, no caso aqui eu não tenho nenhuma, e minhas rotas UDP, meus endpoints, né, no caso. os endpoints no caso aí mostra aqui os endpoints web, traffic, web, traffic no caso eu tenho aqui o dashboard tenho o Veronese esse aqui são do traffic que ele inst utilizando aqui ó, minha rota lá com o Kubernetes e o middleware que eu criei se eu vier por exemplo na rota lá que eu criei veronix.net ele mostra aqui ó, que ele está utilizando o middleware hate limit se eu tivesse outros ele ia me mostrar também me mostra os valores aqui o TLS no caso não tem, a gente ainda vai ver utilizando o set manager e aqui ele me mostra exatamente o entry point, no caso aqui é a porta 80 que internamente ele usa a 8000, eu tô fazendo aqui redirecionamento e aqui o http route middleware e para qual service ele vai

**[05:08]** certo então beleza é assim que funciona a configuração de acesso ao dashboard e é legal visualizar aqui como é que está funcionando todos os elementos do traffic é legal você ter esse acesso para verificar se está tudo ok se está tudo funcionando beleza

---

← [Configurando Rota](../m26-traefik/dp15-m26-a04-configurando-rota.md) · [Dashboard](../m26-traefik/dp15-m26-a06-dashboard.md) →
