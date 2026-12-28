---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "gRPC"
modulo: "Protocol Buffer"
aula: 4
titulo: "Tipos Escalares"
duracao: "06:30"
status: transcrita
conteudo_id: 15700
video_id: "2684aae9-e5d9-4133-92c0-f113e1d39c99"
temas: []
---

# Tipos Escalares

[Full Cycle 4.0](../../00-full-cycle-4.md) › [gRPC](../f407-grpc.md) › [Protocol Buffer](f407-m03-protocol-buffer.md)

← [Implementando o Server](../m03-protocol-buffer/f407-m03-a03-implementando-o-server.md) · [Enums e Nested Types](../m03-protocol-buffer/f407-m03-a05-enums-e-nested-types.md) →

## Transcrição

**[00:00]** Bom pessoal, as duas mensagens que nós definimos lá no nosso arquivo .proto são mensagens bem simples e ambas as mensagens possuem um único campo do tipo string. Mas é claro que nós podemos utilizar vários outros tipos que nós temos aqui disponíveis no protocol buffer. Nós falaremos sobre esses tipos nessa aula, mais especificamente sobre os tipos escalares, começando aqui com os tipos numéricos. Nós temos para trabalhar com valores decimais, tanto os tipos double como float, e esses dois tipos aqui são muito comuns na maioria das linguagens de programação. Já para trabalhar aqui com valores inteiros, nós temos o int32, que aceita valores que ocupam até 32 bits, ou então int64, que aceita valores que ocupam até 64 bits. ou então índice 64, que aceita valores que ocupam até 64 bits.

**[00:50]** Porém, existe uma observação aqui, uma nota na documentação do protocol buffer, que diz que esses tipos inteiros são ineficientes quando eles forem números negativos. Então, caso seja esse cenário, caso um campo possa assumir um valor negativo, considere utilizar outros tipos que são recomendados aqui pela documentação e nós falaremos sobre esses tipos, que são os tipos com sinal ou sem sinal. Nós temos aqui o unsigned int 32, onde nós podemos declarar um tipo sem sinal, ou seja, somente valores positivos, ou então o unsigned int 64, que também declara valores positivos, porém agora um valor maior que pode ocupar até 64 bits. Mas caso você precise trabalhar com valores negativos, utilize o signed int 32 ou caso você precise de um tamanho maior, o signed int 64, que são mais eficientes do que os dois inteiros que nós vimos no slide anterior.

**[01:45]** Bom, além disso, nós podemos trabalhar também com valores de tamanho fixo. Bom, os exemplos que nós vimos anteriores, todos eles possuem tamanho variável. Então, dependendo do valor, dependendo do número que nós queremos representar, nós vamos ter um valor encodado que ocupa menos bits, no máximo 32 ou 64, porém pode ocupar menos do que esses valores. Caso você declare, por exemplo, 1, você vai ocupar muito menos bits do que caso você declare 1 milhão. Porém, nós podemos definir tipos que são fixos. O fixe de 32 ou 64, por exemplo. Aqui no caso do 32, nós sempre vamos armazenar 4 bytes e no caso do 64, sempre vamos armazenar 8 bytes, independente do valor que você esteja declarando ali, seja 1, seja 1 milhão.

**[02:35]** E nós temos aqui que esses dois tipos, eles são mais eficientes quando nós estamos trabalhando com valores bem grandes, com valores maiores do que 2 elevado a 28 para o fixed 32, ou valores maiores do que 2 elevado a 53 para o fixed 64. Então, se você tem um campo que ele vai assumir, na maioria das vezes, um valor bem grande como esses, você pode optar por esses campos aqui, que eles são mais eficientes. E nós temos aqui a versão também com sinal, porque esses dois primeiros são somente para sem sinal, ou seja, somente valores positivos. E bom, esses são os tipos numéricos, mas nós temos também um tipo booleano, nós podemos declarar ali um campo com tipo booleano, um campo com tipo string, como nós já vimos, que esteja encodado como UTF-8 ou então como ASCII, e nós não podemos também definir um texto que seja maior do que 2 elevado a 32, mas eu acho que 2 elevado a 32 é um limite suficiente para a maioria dos nossos cenários.

**[03:34]** E é claro que nós podemos também ter bytes que representam qualquer informação de forma arbitrária que não pode ser maior do que 2 elevado a 32. E esses daqui são os tipos escalares. Porém, existem alguns detalhes aqui que nós precisamos nos atentar e são os valores default. Nós não temos para esses tipos escalares o valor null. Nós não podemos especificar null para um campo. Isso significa que quando nós estamos compondo uma mensagem do lado do cliente, se nós não especificarmos um campo e esse campo for do tipo numérico, nós vamos receber do lado do servidor zero. Porém, se nós especificarmos o campo do lado do cliente como sendo zero, na hora que chegar no servidor, nós vamos receber a mesma informação, nós vamos receber o zero. Então não dá para distinguir entre um campo que não foi setado e um campo que foi setado com o valor default. Isso é bem importante notar.

**[04:31]** Para booleano nós temos aqui falso, para bytes nós temos vazio e para string nós temos vazio. Mas isso aqui pode ter te deixado um pouco preocupado, porque em muitos cenários nós precisamos de uma distinção entre um campo que é nulo e um campo que possui um valor default. Então lá no banco de dados, quando nós formos armazenar alguma informação, por exemplo, recebida a partir de um request, a partir de uma chamada de RCP, nós queremos saber se aquele valor vai ser zero no nosso banco de dados, ou então se nós vamos deixar aquele campo como sendo nulo no banco de dados. E tem uma forma de nós solucionarmos isso. Então não se preocupe, porque quando nós falarmos sobre cardinalidade, nós veremos como nós podemos resolver esse problema. E a questão aqui, somente, que eu queria trazer, é que você deve entender que esses daqui são os campos, ou são os valores de full, E algo importante porque o que acontece por trás dos panos, o que acontece na implementação do gRPC, é que quando um campo assume o valor de full, esse campo não é enviado.

**[05:33]** Então, para economizar espaço, para nós aumentarmos a nossa eficiência, quando um campo não é setado, ou então ele é setado com o valor de full, esse campo simplesmente não é enviado na mensagem. E aí quando o server recebe essa mensagem e faz ali o decode da mensagem, ele sabe que aquele campo não está presente na mensagem, portanto deve assumir o valor default. Certo? Então, eu acho que ficou claro aqui os tipos escalares. Nós veremos exemplos nas próximas aulas, mas aqui essa aula foi simplesmente para nós entendermos a teoria, para nós entendermos a teoria, para nós vermos essa listagem. E algo que eu não mencionei é que cada um desses tipos que nós vimos possui um tipo correspondente em cada uma das linguagens suportadas pelo protocol buffer. Lá na documentação existe uma tabela mostrando cada uma dessas correspondências, então caso você tenha alguma dúvida, verifique lá, ou então simplesmente declare o tipo que você precisa,

---

← [Implementando o Server](../m03-protocol-buffer/f407-m03-a03-implementando-o-server.md) · [Enums e Nested Types](../m03-protocol-buffer/f407-m03-a05-enums-e-nested-types.md) →
