---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Entidades"
aula: 4
titulo: "Regras de negócio"
duracao: "07:01"
status: transcrita
conteudo_id: 7638
video_id: "6eae185d-ff63-4f86-8e67-f0c588146818"
temas: []
---

# Regras de negócio

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Entidades](f319-m03-entidades.md)

← [Criando entidade anêmica](../m03-entidades/f319-m03-a03-criando-entidade-anemica.md) · [Consistência constante em primeiro lugar](../m03-entidades/f319-m03-a05-consistencia-constante-em-primeiro-lugar.md) →

## Transcrição

**[00:00]** Pessoal, no vídeo anterior, a gente falou sobre entidades anêmicas. Ela tem um ID único, tem atributos e elas acabam tendo getters e setters que no final das contas não vão nos servir pra nada, apenas pra gente transferir e guardar esses tipos de coisas. Então a primeira coisa que você tem que pensar é que quando você criar uma entidade, obviamente você vai ter que pensar nos atributos, porque esse atributo é o que vai representar aquele modelo que você mapeou quando você trabalhou com o Domain Driven Design. Perfeito, até aí não tem erro nenhum. O grande ponto que você tem que pensar agora aqui é o seguinte, o que esse cara tem de comportamento?

**[00:50]** E a primeira regra que eu daria pra você entender quando a gente está falando sobre isso é o seguinte, o que muda nesse cara? Quando a gente começa a pensar em motivos para mudança, normalmente a gente está pensando em regra de negócio. Olha só que interessante, né? Então eu vou dar um exemplo aqui pra você. Se eu vou dar um setName aqui pra mim, qual que é a diferença de eu dar um setName ou criar um método chamado de changeName, onde eu tenho um nameString e mudo isso aqui?

**[01:39]** Qual que é a diferença desses dois caras? Esse cara aqui, partindo do histórico que a gente tem de classes anêmicas, ele está mudando isso aqui sem nenhuma expressividade. Ele está ali por estar, caso eu queira mudar eu mudo. Quando eu estou pensando em changeName, eu estou pensando numa regra específica de negócio, de uma intenção que o sistema tem, porque ele precisa utilizar isso. É o motivo pelo qual o nome existe. É o motivo pelo qual o cliente precisa de um nome e eventualmente por alguma situação ele precisa mudar aquele nome porque, sei lá, foi cadastrado errado.

**[02:29]** Então perceba que esse changeName, ele não é só mudar um atributo, entendeu? A semântica aqui que a gente está utilizando de changeName muda tudo. Aqui é intenção de negócio, o outro setName é simplesmente uma forma de mudar o atributo. Na prática o resultado aqui está o mesmo? Nesse caso está, mas perceba que isso é um motivo de negócio. Eu vou dar um outro exemplo aqui para você. Vamos imaginar que eu vou colocar para saber se o meu cliente está ativo.

**[03:15]** Então eu vou colocar o seguinte, eu vou colocar aqui active e eu vou colocar um boolean. Aí o que normalmente a gente faz? Get active para saber se o cara está ativo e set active. Opa, set assim que não. E o set active. Você entendeu? Eu tenho um get e o set do active aqui para mim. Agora, set active igual a true ou set active igual a false representa alguma coisa? Não representa nada, porque a intenção do sistema não é falar se alguma coisa é true ou false.

**[04:07]** A intenção de mudança nesse cara é ativar ou desativar aquele cliente. Então nesse caso, quando eu vou criar meu método, eu vou criar algo desse tipo, activate. E nesse activate eu vou dar um active igual a true. E eu posso criar algo chamado deactivate que seta como false. Mas perceba que isso aqui, por que ele está dando esse cara aqui? Ah, porque ele não foi inicializado. Eu vou colocar igual a true aqui para mim e beleza. Então o que acontece? Eu não sei se você consegue perceber, mas tem uma diferença gritante em falar entre set active igual a true ou set active igual a false.

**[04:59]** Porque isso aqui é mudança de regra. É o porquê que o negócio existe. E eu posso ativar e desativar um cliente por uma questão mercadológica. O cara ficou três meses sem pagar, eu dou um deactivate nele. Ele voltou a pagar, eu dou um activate nele. Mas isso não significa mudar um set active igual a true. Perceba que a modelagem do domínio rico expressa o negócio e não métodos getters e setters. Olha só que interessante. Vamos imaginar que eu tenho aqui o meu name.

**[05:46]** E no caso do meu name, se o cara colocou aqui, por exemplo, apenas um nome, mas eu estou esperando o nome completo dele, eu tenho que na hora retornar uma exception. E essa exception pode ser, por exemplo, um invalid argument exception, um domínio exception. Seja o nome que você queira dar. Mas o grande ponto é que isso aqui feriu uma regra de negócio. Entende qual que é a ideia? A validação, por exemplo, por ela mesma, não significa nada. Mas a validação, quando a gente está falando em DDD, ela significa fazer com que o Estado atual da minha entidade esteja sempre correto.

**[06:47]** E é aí que a coisa começa a pegar. Eu vou falar com você sobre isso daqui a pouquinho. Então no nosso próximo vídeo, porque isso é algo fundamental para a gente trabalhar. Beleza? Um grande abraço e até a próxima.

---

← [Criando entidade anêmica](../m03-entidades/f319-m03-a03-criando-entidade-anemica.md) · [Consistência constante em primeiro lugar](../m03-entidades/f319-m03-a05-consistencia-constante-em-primeiro-lugar.md) →
