---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Laboratório HandsOn 01"
aula: 3
titulo: "VPC"
duracao: "08:06"
status: transcrita
conteudo_id: 389
video_id: "45b4a85d-037b-4b16-9340-1fd48cda33d5"
temas: []
---

# VPC

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Laboratório HandsOn 01](dp14-m07-laboratorio-handson-01.md)

← [IAM](../m07-laboratorio-handson-01/dp14-m07-a02-iam.md) · [Internet gateway nat](../m07-laboratorio-handson-01/dp14-m07-a04-internet-gateway-nat.md) →

## Transcrição

**[00:00]** Então vamos lá, vamos agora voltar aqui para o terminal e agora eu vou vir nas configurações da VPC. No caso, eu já tenho aqui, recentemente eu utilizei, mas eu vou vir por aqui, é o caminho mais longo e padrão para você acessar. Botei aqui VPC, vou entrar aqui em VPC e vamos criar aqui a nossa VPC. Aqui no caso eu tenho duas, deixa eu ver aqui, tem aqui um projeto VPC, beleza, não vou utilizar. E agora eu vou fazer o seguinte, eu vou criar uma nova VPC do absoluto zero. Eu poderia aqui criar todas as soluções, todos os elementos da minha VPC aqui, diretamente.

**[00:47]** Botar VPC, subnet, route table, internet connection, colocando o internet gateway. Mas, aqui, eu não vou fazer isso. A gente vai passo a passo. Eu vou mostrar aqui do absoluto zero. Então, eu vou mostrar aqui do absoluto zero então eu vou colocar aqui a vg né a empresa nossa empresa e a vendas enterprise tal eu vou botar aqui a vgvpc você pode colocar aí o nome que você achar melhor certo e aqui eu vou definir o ciderIDER block. No caso aqui eu não vou trabalhar com o CIDER block utilizando o IPv6. Só vou utilizar o IPv4. Eu poderia colocar para ele alocar aqui para mim, mas eu vou colocar para alocar manualmente.

**[01:35]** Vou utilizar o 10.0.0.16. Ok? Não vou utilizar aqui o IPv6 o Tenancy vai ser default, eu não quero utilizar nada dedicado dedicado sai mais caro, então você tem que utilizar só caso realmente seja necessário você utilizar uma infraestrutura dedicada e aqui no caso eu vou colocar default aqui eu poderia colocar tags, aqui no caso tem vou colocar default, aqui eu poderia colocar tags, aqui no caso tem aqui o nome da VPC, eu poderia colocar aqui projeto, botar aqui, sei lá, labs, é importante você utilizar tags aqui para a governança dos seus elementos de infraestrutura, saber para que aquilo ali foi criado, a equipe.

**[02:24]** Aqui eu não vou colocar, só vou deixar aqui o projeto Labs mesmo, mas no seu ambiente é importante você colocar esses elementos. Você pode colocar aqui até 50 tags. Então, dá para você descrever, detalhar bastante os seus elementos de infraestrutura. Vou criar aqui a minha VPC, certo? Beleza, criei aqui a minha VPC e agora eu vou criar a minha subnet, ou melhor, as minhas subnets. Vem aqui em subnets. Aqui, no caso, eu já tenho uma porrada. E eu vou criar duas subnets.

**[03:14]** Aqui eu vou definir qual vai ser a VPC que eu vou utilizar. No caso, vai ser a AVG VPC. Ele já me mostra aqui o CIDR block. Vai pedir aqui o nome da minha subnet no caso vai ser avgsubnet vou botar aqui pub de pública e vou copiar aqui o nome que depois eu vou criar lá embaixo também mais uma e agora vou botar a zona de disponibilidade. No caso aqui, eu vou colocar as duas na US East 1A. Vou colocar as duas na mesma zona de disponibilidade. Certo? E aí, eu vou inserir aqui o CIDR Block.

**[04:00]** Lembrando que eu tenho que utilizar um CIDR Block para criar uma subrede baseado no CIDER block da VPC Então por exemplo, se eu colocar aqui 10.1.0.0.16 não vai rolar Por quê? Porque não faz parte dessa rede aqui, não está endereçado como fazendo parte dessa rede principal então tem que ver aqui no caso aqui eu vou botar o próprio zero tá poderia colocar as tags vou botar aqui tag também projeto botar aqui labs certo e aqui eu posso a subnet e criar uma nova indo lá na listagem e tal.

**[04:46]** Mas eu não vou fazer isso. O que eu vou fazer aqui? Eu vou adicionar uma nova subnet. Eu tenho a opção de adicionar uma nova subnet aqui. Então eu venho aqui. Ele já abre aqui com todo o setup novamente. Eu colo aqui o nome que eu já tinha pegado aqui. Vou colocar aqui como priv, de privado. A zona de disponibilidade, vou colocar aqui como o Sist1A. Poderia colocar em uma outra zona? Poderia, mas aí, cara, lembrando o seguinte. Se eu coloco em uma outra zona de disponibilidade, Lembrando o seguinte, se eu coloco numa outra zona de disponibilidade, esses dois vão estar em availability zones, em zonas de disponibilidade diferentes. Lembrando que eu tenho aquela distância mínima de 100 km entre duas zonas de disponibilidade.

**[05:38]** E aí, o que iria acontecer? Iria ter uma latência muito maior, porque como estão em data centers diferentes, o trajeto, o percurso para a aplicação acessar o banco de dados seria muito maior. É claro, quando a gente pensa numa aplicação com alta disponibilidade, onde eu preciso garantir, caso uma zona caia, a outra zona consiga receber as requisições, eu teria que colocar em uma outra zona de disponibilidade uma réplica dessa infraestrutura que eu criei. Duplicar as minhas subnets e duplicar também as instâncias. A gente vai fazer isso mais para frente, mas vamos focar nesse cara aqui por enquanto, certo?

**[06:28]** Então, beleza, vou criar aqui 10.0.1 barra opa, .0 barra 16 e no caso eu botei 16, né? No caso aqui, desculpa, é 24, né? No caso aqui eu vou botar 24, né?ar aqui certinho 24, porque eu estou criando uma subnet baseada nesse CiderBlock, colocar aqui 10.0.1.0 barra 24 no caso aqui eu vou botar projeto labs também poderia colocar vou botar aqui mais coisa poderia e tal não vou criar mais subnet vou criar essas duas subnets aqui show de bola já criou aqui já tem as minhas duas subnets tem a minha vpc mas só isso não torna a minha subnet pública privada nada disso não é só botar aqui o nome que vai definir isso eu primeiro tem que algumas tem que fazer algumas regras aqui para fazer com que as minhas subnet sejam públicas e privadas lembrando que a subnet pública ela tem acesso à internet e a privada não tem não vai ter acesso à internet então pra começar a definir os acessos de internet eu tenho que definir o internet gateway e o NAT Gateway para minha rede privada então vamos fazer isso agora

---

← [IAM](../m07-laboratorio-handson-01/dp14-m07-a02-iam.md) · [Internet gateway nat](../m07-laboratorio-handson-01/dp14-m07-a04-internet-gateway-nat.md) →
