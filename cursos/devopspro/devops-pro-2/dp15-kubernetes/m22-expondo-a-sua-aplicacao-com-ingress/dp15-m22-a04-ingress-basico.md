---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Expondo a sua aplicação com Ingress Controller (Nova versão"
aula: 4
titulo: "Ingress básico"
duracao: "07:38"
status: transcrita
conteudo_id: 164
video_id: "5c1230ec-4b07-450f-b57b-8defaff2757b"
temas: []
---

# Ingress básico

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Expondo a sua aplicação com Ingress Controller (Nova versão](dp15-m22-expondo-a-sua-aplicacao-com-ingress.md)

← [Como trabalhar com domínios em um ambiente local](../m22-expondo-a-sua-aplicacao-com-ingress/dp15-m22-a03-como-trabalhar-com-dominios-em-um-ambiente-local.md) · [Ingress baseado em path](../m22-expondo-a-sua-aplicacao-com-ingress/dp15-m22-a05-ingress-baseado-em-path.md) →

## Transcrição

**[00:00]** Bom, então agora vamos começar a criar os nossos Ingress. E o primeiro que eu vou te mostrar é o Ingress basicão. Ele vai aceitar qualquer requisição vindo de qualquer domínio. Você pode colocar meuecommerce.com, pode colocar seudominio.com, enfim, vai aceitar qualquer domínio. O que vier de chamada ele vai redirecionar sempre para o mesmo service, beleza? O que vier de chamada, ele vai redirecionar sempre para o mesmo service. Beleza? Essa aqui é a forma que não é recomendado você utilizar, porque vai sempre redirecionar para um service apenas. Mas é mais ou menos assim. Eu tenho os três pods, o web page azul, o web page verde e o engine next. Tem o ingress control aqui na frente. Qualquer requisição que eu fizer aqui, não importa qual vai ser a URL, ele vai redirecionar para o service azul, certo? Por isso que eu falei que não é o ideal, porque você com certeza vai ter ali outros serviços, mas vamos começar a partir dele. Primeira coisa que eu vou fazer é vir aqui no meu VSCode e vou adicionar o arquivo aqui ingress.eml para criar os manifestos. Eu vou colocar todos os manifestos aqui no mesmo arquivo.

**[01:16]** E é importante o seguinte, o ingress é um objeto namespaced. Ele é separado por namespaces. Então é uma boa prática você criar o ingresso junto ali com a aplicação que vai utilizar essa regra de rota certo então beleza vamos começar aqui criando o nosso inglês é a coisa a perna na seguindo aquela estrutura clássica, API version, kind, metadata e aqui também o spec, esses quatro. Aí eu vou colocar aqui o API version, que vai ser o networking.k8s.io barra v1, beleza?

**[02:01]** v1, beleza? O kind vai ser ingress. O metadata, eu vou colocar aqui name simples ingress. Vou colocar aqui o ingress simples. E agora, eu vou colocar a especificação desse ingress. Primeira coisa que eu tenho que colocar aqui é as minhas rules. A especificação das minhas rules,ira coisa que eu tenho que colocar aqui é as minhas rules, especificação das minhas rules, que são as minhas regras. As minhas regras vão ser baseadas em HTTP, certo? Então no caso eu vou colocar aqui uma regra de HTTP, no caso ele recebe uma lista, e eu não vou especificar host nenhum nenhum porque ele vai aceitar qualquer host, qualquer domínio e eu vou colocar aqui os paths, eu vou declarar também apenas um path, certo?

**[02:55]** Que no caso vai ser um path raiz. Junto com a declaração do path, eu tenho que botar o path type, né? E aqui no caso eu vou botar o path type, né? E aqui, no caso, eu vou botar o prefix. Calma que eu vou falar sobre o path type prefix e o exec mais na frente. Aqui eu quero um basicão, não vamos aprofundar ainda em detalhes. Só a estrutura básica, realmente. Path type prefix, aí eu vou estruturar aqui o backend, que é para onde que ele vai redirecionar a chamada, e no caso eu vou redirecionar para um service, onde eu vou especificar o nome do service, aqui em name, que no caso vai ser o webblue, certo? E a porta, que no caso vai ter o número 80, beleza? Essa aqui é a criação de um ingress simples, basicão, recebendo qualquer requisição e redirecionando para o mesmo lugar no caso aqui para o WebBlue, então essa estrutura, o API version, o kind, metadata o spec, onde eu vou ter as rules, definidos aqui uma lista de HTTP, no caso um só, aqui, paths, eu vou definir o spec, poderia ter mais paths aqui também, calma, a gente vai ver mais sobre isso na frente, mas basicamente é isso aqui. Eu vou vir aqui e vou aplicar o kubectl apply-f ingress.

**[04:31]** Certo? Configurou aqui, kubectl, get ingress. Vamos ver. Ele me dá o ingress que eu coloquei, o host e aqui o endereço. No caso aqui o endereço vai ser o endereço do test que ele vai acessar. Certo? Então agora eu vou executar esse cara. Vamos lá. Vamos ver aqui. 127.0.1.nip.io Mas, mesmo assim, bateu 404. O que aconteceu aqui? Pô, ele não deveria estar funcionando? O que eu esqueci aqui?

**[05:18]** Se você olhar no terminal, aqui no get ingress, o ingress class tá como none, eu não defini o ingress class. Lembra que eu falei lá atrás que todo o ingress é vinculado a um ingress controller? No caso aqui eu só tenho um ingress controller rodando no meu cluster kubernetes mas eu preciso vincular esse ingress essa regra de rota ao ingress controller através do ingress class e como é que eu sei quais ingress class que eu tenho disponíveis eu executo kubectl get ingress class ah lá aí vai me dar aqui no caso eu tenho aqui o enginex vamos lá no enginex vamos lá voltar no meu ingress e aqui eu vou especificar o ingress class name o nome da classe do ingress no caso enginex agora sim aplico aqui configured trocou vamos lá vamos ver funcionou certo então faz certo que dá certo você precisa especificar o ingress class name se você criar sua regra lá de rota com o ingress não funcionar assim de cara dá uma olhada que você pode ter esquecido o ingress class name, assim como eu não coloquei aqui.

**[06:46]** Certo? Aqui, ó, quer ver qual é o ingress class que você tem disponível, é só executar o kubectl get ingress class. Ok? Bom, então esse aqui é o mais básico que eu posso criar. Se eu vir aqui e colocar um subdomínio desse cara colocando aqui, sei lá teste.127.0.1 ele vai lá, vai funcionar também, por quê? porque vai aceitar qualquer host pra redirecionar, beleza? então agora, vamos mudar um pouquinho esse cara vamos colocar algumas regrinhas a mais nesse acesso às páginas e também poder utilizar as outras páginas, porque por enquanto eu não estou podendo aqui utilizar.

**[07:37]** Certo? Vamos lá.

---

← [Como trabalhar com domínios em um ambiente local](../m22-expondo-a-sua-aplicacao-com-ingress/dp15-m22-a03-como-trabalhar-com-dominios-em-um-ambiente-local.md) · [Ingress baseado em path](../m22-expondo-a-sua-aplicacao-com-ingress/dp15-m22-a05-ingress-baseado-em-path.md) →
