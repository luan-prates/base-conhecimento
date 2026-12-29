---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "VPC e Redes"
aula: 5
titulo: "Cidr Block"
duracao: "05:10"
status: transcrita
conteudo_id: 377
video_id: "ab4fa567-af3e-4556-9c87-761aa17328f2"
temas: []
---

# Cidr Block

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [VPC e Redes](dp14-m06-vpc-e-redes.md)

← [Criando uma VPC](../m06-vpc-e-redes/dp14-m06-a04-criando-uma-vpc.md) · [Criando uma Subnet](../m06-vpc-e-redes/dp14-m06-a06-criando-uma-subnet.md) →

## Transcrição

**[00:00]** Bom, como eu disse, nós utilizamos ali para criar a VPC esse carinha aqui chamado Ciderblock. Mas o que é esse cara, afinal de contas? Qual é o papel dele aqui quando a gente fala em criação de rede, seja no ambiente de cloud, seja no ambiente on-premise? Quando a gente fala em endereço IP, o endereço IP nada mais é do que o endereço de um dispositivo na minha rede. Todo dispositivo que está ligado a uma rede, ela tem ali um IP. E o IP é um conjunto de quatro números que vão de 0 a 255. Isso significa que cada número que define o endereço IP, ele utiliza uma cadeia de 8 bits.

**[00:49]** Eu utilizo 8 números binários para definir um número no meu endereço IP. E o que é o CiderBlock? Caderblock nada mais é do que a definição de que parte desses números vão ser utilizados para definir o meu endereçamento de rede. Então sempre quando eu coloco aqui um endereço e defino barra 16 ou barra 24, barra 32, enfim, barra 21, eu estou definindo o que? Eu estou falando que definidos para que eu crie redes, para que eu crie subredes dentro da minha rede.

**[01:49]** E aqui eu vou utilizar o resto, o restante, para definir os meus dispositivos. Então, quanto mais eu defino aqui bits para criar as minhas redes, para trabalhar com as minhas subredes, aqui bits para criar as minhas redes para trabalhar com as minhas subredes eu tô ali abrindo mão da quantidade de dispositivos que eu posso ter em cada um deles então aqui nesse cenário que a gente tá trabalhando por exemplo onde eu vou criar várias subnet eu posso definir a minha VPC com o Cider bloco 10.0.0.0 barra 16 e aí as minhas subnets vão utilizar subredes dessa definição aqui. Eu vou utilizar o 10.0.0.0 barra 24 10.0.1.0 barra 24 você vê que aqui eu estou utilizando sempre os mesmos números, esses mesmos números, esses mesmos aqui.

**[02:47]** Por quê? Porque eu tenho que definir que eu vou estar na mesma rede, certo? Eu estou sempre na mesma rede e eu vou criando aqui subredes, certo? Então, é assim que funciona o CiderBlock. Eu tenho aqui diversos sites na internet que me ajudam a calcular as minhas subnets. Por exemplo, eu tenho esse aqui. Eu vou colocar esses endereços juntos aí na plataforma para que você consiga visualizar também. E aí eu coloco aqui, ó, calculadora. Já tem aqui, ó, 10.0.0.0 barra 16. Ele calcula aqui para mim, ó, que que eu tô utilizando como rede o que que eu tô utilizando como dispositivo ele me dá aqui as máscaras de sub rede e tem um outro aqui que é a calculadora de sub rede onde ele me dá até mais detalhes eu posso colocar colocar aqui 10.0.0.0, botar aqui o 16, certo?

**[03:49]** E olha que legal, esse aqui é bem bacana, porque ele me diz aqui a máscara de subredes que eu coloquei aqui, o CIDR Block, ele me dá o range de IP que eu posso utilizar. Então aqui, para fazer parte da mesma rede, uma rede de IP que eu posso utilizar então aqui ó vai fazer parte da mesma rede eu posso utilizar o 10.0 o 10.0.255255 melhor do 00 até o 255255 ele vai me dando aqui vários elementos eu tenho também um outro cara que é uma calculadora de sub rede onde eu consigo definir o meu fider bloco vou colocar aqui ó do um update e ele me dá aqui ele me dá o endereço de sub rede me dá o range de endereço e se eu quiser dividir a criar subnet ele já me dá aqui ó todo o esquema de endereços que eu posso utilizar e da toda a parte de IP aqui já prontinha. Então, por exemplo, eu quero utilizar esse esquema 24, aqui, ó, eu vou utilizar duas redes de 24 e ele me diz, ó, eu posso utilizar, ó, o 10.1, o 10.0.0 barra 24 e o 10.0.0 barra 24, que, inclusive, é o que a gente vai utilizar agora em seguida para criar as subnets.

---

← [Criando uma VPC](../m06-vpc-e-redes/dp14-m06-a04-criando-uma-vpc.md) · [Criando uma Subnet](../m06-vpc-e-redes/dp14-m06-a06-criando-uma-subnet.md) →
