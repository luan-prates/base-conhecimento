---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Api Gateway"
modulo: "Introdução"
aula: 2
titulo: "Diferenças arquiteturais"
duracao: "07:50"
status: transcrita
conteudo_id: 16222
video_id: "547f7461-8137-4745-9a43-f223cab61946"
temas: []
---

# Diferenças arquiteturais

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Api Gateway](../f408-api-gateway.md) › [Introdução](f408-m01-introducao.md)

← [Introdução](../m01-introducao/f408-m01-a01-introducao.md) · [Tradeoffs vs implicações](../m01-introducao/f408-m01-a03-tradeoffs-vs-implicacoes.md) →

## Transcrição

**[00:00]** Fala pessoal, tudo bem? Bem-vindo de volta ao curso sobre API Gateway. Hoje a gente vai estar falando um pouquinho sobre as diferenças arquiteturais quando a gente está olhando um BFF, um Backend for Frontend, e um Gateway de borda e gateways internos. O BFF é um tipo de backend que serve exclusivamente um tipo específico de requisição, podendo ser consumida por um ou mais clientes. Os clientes, o nosso front-end. Então, o Android, o iOS, um site web, um IoT, ele pode ter um tipo de requisição que ele precise de um dado um pouco mais estruturado, às vezes indicando que é um bullet, uma determinada formatação, um conjunto menor de dados.

**[00:51]** Então, diferente de um gateway tradicional, o BFF não é genérico. Ele é projetado para atender a essas necessidades específicas do front-end, independente de plataforma que a gente esteja falando. Então, cada front pode ter requisitos distintos, como formato da resposta, dados específicos que precisam ser incrementados, indicações do tipo de formatação que o front precise saber para poder estar estilizando ali para o cliente. Ele vai reduzir também a carga do lado do cliente então quando a gente pensa num mundo onde a gente tem ainda devices com menos de 8GB de memória RAM compactar esses dados para a economia de banda do dispositivo do cliente quanto de bateria é muito importante então o com um bf você consegue garantir essa utilização de recursos às vezes pode ter a necessidade de ter algum tratamento de lógica esse livro para cada plataforma então é muito comum você ver bff para cada plataforma um promo por um android outra pls outra web mas também não é Uma para o Android, outra para o iOS, outra para o Web.

**[02:11]** Mas também não é nada estranho você estar vendo um BFF atendendo todas essas plataformas. Porque talvez ele só precise de uma agregação de informações. E o próprio front já lida com essa estilização do dado. Então, com o BFF, cada cliente vai receber os dados do formato ideal. Vai reduzir a sobrecarga no front e vai evitar esse processamento extra de forma desnecessária. Quando a gente olha para um gateway de borda, ele atua como um ponto de entrada para o tráfego externo. Então, ele vai conectar os clientes à rede interna, ele vai atuar protegendo principalmente serviços e otimização do tráfego externo. Então ele vai conectar os clientes à rede interna, ele vai atuar protegendo principalmente serviços e otimização do tráfego de acesso a eles. Então quando a gente olha ali os pilares que ele entrega pra gente, além dele impedir que clientes internos se conectem diretamente aos nossos serviços, aos nossos micro serviços internos, ele vai implementar camadas de segurança como autenticação e controle de requisições antes que eles alcancem a nossa infraestrutura.

**[03:10]** Então imagine um cenário onde o usuário vai acessar um app de stream de vídeo, o Gator vai receber essa requisição, vai ver se o usuário está autenticado, e só então ele vai direcionar para os serviços internos. Se houver dados já armazenados em cache, ele pode responder sem precisar consultar microserviços. Um exemplo comum do nosso dia a dia é o próprio API Gateway da AWS e serviços de CDN, como o próprio CloudFront. Ou seja, além dele proteger, organizar e melhorar o desempenho dessas APIs externas, além dele proteger, organizar e melhorar o desempenho dessas APIs externas, ele consegue garantir, através do logaritmo, uma otimização para conseguir encontrar o melhor roteamento entre as conexões de rede.

**[03:56]** E a gente ganha também a performance através do uso de cache e proteger também a nossa aplicação contra um DDOS eventualmente, no caso aí o rate limit quando a gente está falando do gate internos, eles funcionam dentro da infraestrutura da nossa aplicação e eles servem justamente para organizar e facilitar a comunicação entre os nossos microserviços a diferença principal para um gate de borda é que o de borda vai estar lidando com todo o tráfego externo, usuários e dispositivos, enquanto o gate interno vai tratar todo o tráfego entre nossos microserviços, aplicação e aplicação. sistema bancário, que você pode ter diversos microserviços. Um para agência a contas, outro para processar pagamentos, outro para notificações por e-mail, push, SMS.

**[04:52]** Em vez de cada microserviço saber exatamente para onde ele tem que enviar aquelas requisições, o Gate Interno vai gerenciar tudo isso. Ou seja, vai simplificar a minha arquitetura e melhorar a escabilidade dela Porque eu vou ter um único ponto de entrada e ele vai ter o auto-discovery e vai fazer esse roteamento inteligente Sem contar que a gente vai ganhar muito com monitoramento e observabilidade Ajudando a gente a conseguir identificar gargalhos e comunicações internas então a gente concluindo aqui o nosso o nosso tópico quando a gente olha para a arquitetura de BFF a principal função é garantir que o back-end seja específico a um front-end para um tipo de experiência um tipo de plataforma vai ser muito comum o uso em web e mobile apps, com essas necessidades distintas para cada um deles, ou, a depender da necessidade, vai ser o mesmo BFF e estilização no front.

**[05:58]** O gateway de borda a gente vai estar ali protegendo, otimizando o nosso tráfego de rede. Então o uso vai ser muito para segurança, autenticação e autorização de usuários, cache, rate limit para proteger a nossa infraestrutura. E os gateways internos vão ajudar a gente nessa organização e otimização do nosso tráfego interno, entre os nossos micro serviços. Então, a comunicação entre eles, além do balanceamento de carga, e vai garantir também que eu consiga ter uma autenticação entre serviços, então além de eu também ter uma garantia de segurança, que ele vai estar impedindo que outra aplicação acesse um outro serviço eu consigo usar em conjunto todas essas arquiteturas.

**[06:45]** Então, é muito interessante que vocês conheçam esses tipos de ferramentas, porque se você já estiver projetando uma arquitetura mais modernizada, utilizando recursos em cloud, é praticamente algo diário que a gente faz. Principalmente quando a gente tem comunicação com parceiros, então a gente fala muito do uso de de gates de borda quando você tem um aplicativo, porque ele vai estar fora da rede da sua empresa então ele vai ter que acessar via internet, então ele vai ter que passar pela borda, e aí com isso você vai ter um gate interno onde seus micro serviços vão estar se comunicando a depender da sua experiência vai ter um gateway interno onde os seus microserviços vão estar se comunicando, a depender da sua experiência. Vai ter um BFF que vai estar chamando esse gateway, que vai estar orquestrando essas diversas chamadas.

**[07:32]** Então, entender todos esses contextos pode fazer toda a diferença na segurança e escabilidade, e principalmente a experiência e desempenho da sua aplicação. Então, é muito importante que você conheça e se aprofunde nesses temas. Eu espero que você tenha gostado dessa aula até aqui. Um forte abraço!

---

← [Introdução](../m01-introducao/f408-m01-a01-introducao.md) · [Tradeoffs vs implicações](../m01-introducao/f408-m01-a03-tradeoffs-vs-implicacoes.md) →
