---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Outras Formas de Deploy"
aula: 12
titulo: "Headless Service"
duracao: "07:30"
status: transcrita
conteudo_id: 821
video_id: "736a0436-1dd9-4a4a-82e5-60ad48b3361f"
temas: []
---

# Headless Service

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Outras Formas de Deploy](dp06-m14-outras-formas-de-deploy.md)

← [StatefulSet - Retenção do Volume](../m14-outras-formas-de-deploy/dp06-m14-a11-statefulset-retencao-do-volume.md) · [Introdução](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a01-introducao.md) →

## Transcrição

**[00:00]** Você agora já sabe criar o StatefulSet de forma que ele consiga criar dinamicamente os volumes, consegue criar o ciclo de vida de cada volume, caso o seu StatefulSet escague ou seja deletado. Mas, faltou um ponto muito importante, que é a comunicação com essas minhas réplicas. Porque muitas vezes, quando a gente vai trabalhar com o Stateful Set, nós precisamos também de definição de endereço de acesso aos pods. Principalmente quando a gente fala em escala de banco de dados. O banco de dados, as réplicas do banco de dados, precisa ter uma comunicação direta sem passar por um balanceador de carga, que é justamente o que o service faz quando ele é criado. Ele cria o ponto de comunicação com todos os pods, mas ele também balanceia a carga entre eles. Eu não posso ter isso principalmente quando a gente fala em aplicações de bancos de dados ou até aplicações que precisam ter uma comunicação de ponta a ponta, sem balanceamento. É aí que entra o Headless Service, porque com o Headless Service, você vai ter um endereço de domínio definido para cada pod.

**[01:13]** Você não vai acessar via IP. Lembrando, de novo, já falei isso aqui antes, utilizar IP em containers não é uma boa prática, porque os containers são efêmeros, os pods são efêmeros, eles vão ser criados e destruídos a qualquer momento. Você precisa de um endereço fixo, você precisa de um DNS, você precisa de um domínio para cada um desses pods. É justamente o que o Headless Service vai fazer para você. Então sempre que você estiver trabalhando com o StatefulSet, provavelmente você vai precisar também de um Headless Service. Ah, Fabrício, mas eu quero criar um service onde eu tenha balanceamento de carga entre as réplicas e tal. Sem problemas. Você vai criar ali um service tradicional, como a gente já fez aqui. Inclusive, você pode ter os dois sem problema nenhum.

**[01:59]** Você pode ter um Headless Service para a comunicação entre as instâncias do seu banco de dados, por exemplo, e você pode ter também um Service para fazer esse balanceamento sem problema nenhum. Beleza? Bom, então vamos ver aqui como criar o Headless Service. Então, eu vou utilizar aqui como base esse serviço aqui, né? Esse meu próprio service. E o que eu vou alterar aqui é simplesmente, né? Aqui, deixa eu mudar aqui o type de load balance. Eu vou tirar esse carinha. E eu vou fazer aqui o seguinte. Eu vou botar ele aqui como cluster IP known, certo? Dessa forma aqui. Opa,a é maiúsculo certo e aí a gente vai deixa eu ver o que aconteceu aqui um velho de velho e bom deixa eu ver aqui cluster ip beleza dessa forma aqui não tem problema vamos criar aqui e alterar aqui o nosso o nosso serviço eu vou vir aqui clube CTR apply-f enginex certo aqui vamos alterar deixa eu ver aqui deixa eu ver o que que aconteceu aqui que ele tá como que acontece como esse cara já existe deixa eu fazer o seguinte vou ter que deletar pegar aqui o bctr get ctr delete service, beleza, vamos lá, agora sim, é porque o service já existia, faz certo que dá certo, né?

**[03:55]** kubectl get pod, vamos ver aqui o que acontece, vamos ver aqui, ó, menos o wide", se você reparar aqui, eu tenho aqui ó, o IP de cada pod, mas se eu vir aqui agora, kubectl get service, opa, get service, você vai ver que eu tenho aqui ó, o meu service, ele está como cluster IP, mas se você reparar ó, ele não tem aqui, né, o nome, ou melhor, o IP aqui do cluster IP. Por quê? Porque eu defini ele como known. Mas agora, se eu tentar acessar cada um dos meus pods, e aí eu vou fazer aqui, utilizando o curl, eu vou fazer o seguinte, eu vou criar aqui um pod interno no meu cluster com o kubectl run vou utilizar aqui run botar aqui um call ubuntu call certo e eu vou definir aqui a imagem vou botar aqui a minha imagem que tem o Ubuntu CURL instalado. Certo?

**[05:08]** E agora... Ah, faltou aqui o "-it", para entrar em modo interativo. Barra bin, barra bash. Executo aqui. Ele vai fazer aqui a criação do pod, para poder acessar cada um desses pods. Olha lá, beleza? eu vou fazer aqui a criação do pod para poder acessar cada um desses pods. Se eu vir aqui agora e colocar um call e colocar o endereço de cada pod que esse service criou para mim eu vou conseguir acessar aqui o http:// e aí como é que funciona aqui o padrão, o endereço criado pelo Headless Service? Eu vou colocar o nome do pod, e aí eu coloco aqui nginx 0, porque eu tenho a previsibilidade de nome.

**[05:55]** Então, vem aqui, cubctl get pod. Eu tenho aqui a previsibilidade do pod, aqui no caso é o zero, e aí eu vou colocar aqui o nome do service, que no caso é o nginx, ponto o namespace que é default, ponto svc, ponto cluster, ponto local. A gente já viu isso lá nas aulas de namespace, na aula de de service. Se eu executar aqui agora, olha lá, ele retorna para mim o html se eu colocar aqui né aqui no caso um ele vai funcionar também agora se vai deixar de funcionar kubectl delete service e aqui ó beleza vamos estar aqui novamente a lá get service ok e a lá ele não consegue resolver, eu preciso ter o headerless service aqui criado, certo?

**[07:09]** Então isso é muito importante, principalmente quando a gente está trabalhando com escala de banco de dados. Criei aqui novamente, vamos lá, eu volto a ter aqui o domínio definido. Então, você precisa criar o header excesso sempre que você quiser ter uma comunicação fixa com cada pod.

---

← [StatefulSet - Retenção do Volume](../m14-outras-formas-de-deploy/dp06-m14-a11-statefulset-retencao-do-volume.md) · [Introdução](../m15-resiliencia-e-alta-disponibilidade/dp06-m15-a01-introducao.md) →
