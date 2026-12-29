---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps no Azure"
modulo: "Introdução"
aula: 2
titulo: "Introdução ao Azure"
duracao: "08:45"
status: transcrita
conteudo_id: 1107
video_id: "66240f20-c639-41ce-81f1-7c258c6ee650"
temas: []
---

# Introdução ao Azure

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps no Azure](../dp17-devops-no-azure.md) › [Introdução](dp17-m01-introducao.md)

← [Introdução](../m01-introducao/dp17-m01-a01-introducao.md) · [Criação da conta no Azure](../m01-introducao/dp17-m01-a03-criacao-da-conta-no-azure.md) →

## Conteúdo

Região e Zona de Disponibilidade

[https://datacenters.microsoft.com/globe/explore/](https://datacenters.microsoft.com/globe/explore/)

## Transcrição

**[00:00]** O que é o Azure? O Azure é o serviço de cloud da Microsoft. Assim como a gente tem a AWS que pertence à Amazon, tem o GCP que pertence ao Google, o Azure é o serviço de cloud da Microsoft. E hoje, no momento que eu estou gravando aqui esse vídeo, o Azure está em segundo lugar em relação à adoção dos cloud providers no mundo. Então significa que o Azure é a segunda cloud mais adotada hoje no mundo, ficando atrás só da AWS e na frente do Google. Ah, Fabrício, quer dizer então que o Azure está em segundo lugar, não vale a pena estudar o Azure? Não, cara. O fato de ele estar em segundo lugar não significa que ele não é utilizado ou que ele não é muito utilizado.

**[00:48]** Até porque segundo lugar, quando a gente fala em cloud, utilização de cloud pelo mundo, já é muita coisa. E a gente tem diversas empresas, grandes empresas inclusive, que utilizam a tecnologia do Azure, como por exemplo, Ambev, Avivo e por aí vai. Tem diversas empresas que utilizam o Azure. E, principalmente, se você já tem contato com o ecossistema Microsoft, se você desenvolve em .NET, por exemplo, que é o meu caso, eu comecei a minha carreira como desenvolvedor .NET, ou você já trabalha com um contrato, parceria com a Microsoft, aí faz mais sentido ainda você investir o seu conhecimento em Azure porque a integração do .NET com o Azure e com as tecnologias da Microsoft são muito simples e funcionam muito bem, fora que tem aquele jeito Microsoft de criar recursos que é muito parecido Fora que tem aquele jeito Microsoft de criar recursos que é muito parecido com o que o Azure faz.

**[01:50]** Então, se você já tem contato com essa forma Microsoft de trabalhar, você vai ter muito mais facilidade. Inclusive, o Azure foi o primeiro Cloud Provider que eu tive contato. Mas não significa que se você nunca teve contato com o Microsoft, você não deve estudar o Azure. É um excelente Cloud Provider e vale a pena você investir seu tempo e aprender como trabalhar com ele. E assim como a AWS, como o Google, ele também tem a sua distribuição global, ele tem também o conceito de regiões e zonas de disponibilidade onde a região é onde o Azure tem ali o seu conjunto de data centers, tem ali operação, tem realmente data center naquela localização global, naquela localização no mundo e dentro de cada região eu vou ter as zonas de disponibilidade, que vão ser os data centers, tendo ali comunicação entre eles com links de alta velocidade onde eu tenho a possibilidade de trabalhar com várias zonas de disponibilidade para garantir a resiliência da minha solução da minha arquitetura de cloud então basicamente se você não assistir os outros módulos de cloud provar eles aqui do curso como é que funciona eu tenho tenho aqui, deixa eu abrir aqui, mas eu vou ter aqui, dentro da minha arquitetura do Azure,

**[03:34]** eu vou ter a região, certo? E dentro da região eu vou ter um conjunto de data centers, que são as zonas de disponibilidade, ou também chamadas de AZs, ou Availability Zones. Eu vou botar aqui AZ, que é a sigla, fica mais fácil de visualizar. Então, eu posso, dentro de uma região, ou melhor, eu vou ter dentro de uma região, várias AZs e essas AZs elas se comunicam através de links de alta velocidade para que você tenha comunicação entre eles e a vantagem de você trabalhar com múltiplas AZs com múltiplas zonas de disponibilidade é que se você tem ali os recursos em múltiplas zonas uma dessas zonas aqui caem você não tem problema porque você ainda tem a sua solução rodando aqui numa outra zona de disponibilidade numa outra aze e aí tudo fica funcionando até que essa aze aqui volte então é uma boa prática você trabalhar com múltiplas zonas de disponibilidade a posso trabalhar com múltiplas zonas de disponibilidade.

**[04:45]** Ah, posso trabalhar com múltiplas regiões? Pode, mas você vai encarecer a sua arquitetura, a sua solução de cloud, fora que você tem que escolher muito bem por uma questão de latência, por conta da distância entre as regiões e os seus clientes. Dependendo da distância, vai ter ali queda de performance, o tempo de resposta pode ser maior, então você tem que escolher sabiamente. Se você não precisa, como requisito na sua arquitetura, ter essa alta disponibilidade baseada em regiões também, eu recomendo que você só trabalhe com múltiplas zonas de disponibilidade, para você não encarecer o seu projeto, certo?

**[05:32]** E aí, se você quiser ver as regiões do Azure, quase que eu ia falar aqui a AWS, mas para você ver as regiões do Azure, é só você entrar aqui nesse link que vai estar aí embaixo na plataforma e é bem legal ver aqui o modo que a Microsoft mostra aqui os serviços do Azure, os seus data centers, porque fica legal de ver esse globo aqui maneiro e aí você consegue dar um zoom aqui e ver onde a Microsoft tem regiões, então por exemplo aqui, Brasil é um lugar que a Microsoft tem região disponível, você consegue trabalhar com os data centers da Microsoft aqui no Brasil. Então aqui, ele mostra o ano que foi criado, foi em 2014.

**[06:26]** Ele fala a localização, que no caso aqui é São Paulo. No caso, só tem a região de São Paulo, certo? E aí ele mostra também, além disso, a quantidade de zonas de disponibilidade, de availability zones. No caso aqui, a nossa região do Brasil tem três zonas de disponibilidade. Então, eu tenho aqui três data centers disponíveis, que tem ali o isolamento, link de alta velocidade, para você ter a alta disponibilidade da região do Azure aqui no Brasil. Mas, se a gente subir aqui para os Estados Unidos, a gente tem aí um monte de regiões.

**[07:12]** Eu tenho aqui o North Central. Aqui no caso, ele tem... Não consegui ver aqui quantas eles têm aqui. Mas vamos ver aqui. Aqui no caso tem três no East US. Aqui, Canadá, ele tem três também. Normalmente tem três zonas de disponibilidade por região. Pode ter mais, mas menos. Dois, provavelmente não. O mínimo que normalmente eu vejo os cloud providers de uma forma geral trabalharem com o mínimo de 3, então se eu olhar aqui do lado, eu tenho 3 também, no centro US eu tenho aqui cadê?

**[07:59]** eu tenho aqui outro aqui com 3 e por aí vai, se eu vier aqui na Europa, mesma coisa. Na Europa tem aqui três também. Tem aqui três na Polônia. Eu tenho aqui na Suíça, eu tenho aqui três. Deixa eu ver aqui. França também aqui tenho três e por aí vai. Eu vou deixar o link aí embaixo da plataforma, o site aqui com o endereço certinho para você acessar, e aí você pode dar uma olhada aqui e explorar as regiões do Azure, certo? Agora, no próximo vídeo, vamos falar um pouquinho sobre criação da conta, camada gratuita, para a gente já começar a preparar o nosso ambiente para trabalhar com o Azure.

---

← [Introdução](../m01-introducao/dp17-m01-a01-introducao.md) · [Criação da conta no Azure](../m01-introducao/dp17-m01-a03-criacao-da-conta-no-azure.md) →
