---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Entidades"
aula: 3
titulo: "Criando entidade anêmica"
duracao: "07:44"
status: transcrita
conteudo_id: 7637
video_id: "da8a15ca-c406-4b52-8cb0-d965e1604312"
temas: []
---

# Criando entidade anêmica

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Entidades](f319-m03-entidades.md)

← [Configurando projeto typescript](../m03-entidades/f319-m03-a02-configurando-projeto-typescript.md) · [Regras de negócio](../m03-entidades/f319-m03-a04-regras-de-negocio.md) →

## Transcrição

**[00:00]** Bom pessoal, o seguinte, zerei aqui a minha pasta src e agora a gente vai começar a brincar, criando algumas classes aqui, pra gente ir avançando e sentindo um pouco os pontos conceituais. Eu não tô aqui querendo te ensinar a programar, esse módulo não é pra ensinar programação, é um módulo pra você entender os conceitos por trás de cada elemento, quando a gente tá falando de DDD, legal? Então vamos lá, vamos pensar nosso principal ponto aqui, eu vou criar uma classe aqui, um arquivo chamado Customer, e nesse arquivo criado Customer, eu vou criar uma classe aqui chamada Customer aqui pra mim, legal?

**[00:46]** Nessa classe criada Customer, eu vou colocar aqui um id desse Customer, vou colocar o name desse cara e vou colocar o address desse cara aqui, legal? E no construtor eu vou ter exatamente essas opções, legal? Agora o que é mais comum ainda na hora que a gente cria uma entidade, essa classe no dia a dia? Dessa forma como a gente aprende a trabalhar. Eu vou lá, crio um get string, não um get string não, um get id, daí eu vou lá e coloco um get name, vou colocar aqui um get address, depois eu vou dar um set name, vou colocar um set address aqui pra mim, e beleza, não vou nem colocar toString e nada disso, tá?

**[01:54]** Agora o que acontece, primeiras conclusões aqui que a gente pode começar a tirar na hora que a gente olha essa classe. Primeira coisa, normalmente quando a gente está criando esse cara, eu vou até criar aqui dentro, não, deixa assim, vou criar uma pasta chamada de Entity, e dentro dessa pasta Entity eu vou jogar meu Customer aqui dentro, legal? Então o que significa esse cara aqui, por que a gente chama esse cara de entidade? Primeira coisa é porque a gente tem um id, uma entidade é algo que é único, ou seja, você não pode distinguir um objeto do outro se o id for igual, tá?

**[02:42]** Outra coisa, uma entidade ela é única, porque ela tem um id, mas os outros atributos que ela tem, eles podem ir mudando com o tempo, legal? Eu acho que isso aí é chover no molhado pra você, mas é importante ressaltar isso aqui porque daqui a pouco a gente vai ter alguns detalhes aqui pra gente brincar, legal? Agora o que acontece aqui pessoal, seguinte, quando a gente tem esse cara aqui, exatamente dessa forma, nós temos algo que a gente chama de entidade anêmica, tá? E o por que que isso aí é uma entidade anêmica? Porque no final das contas, se você perceber o que esse camarada tá fazendo, ele simplesmente está armazenando, ele está apenas guardando dados, tá?

**[03:43]** Existe um padrão, depois a gente vai falar nele, que é chamado de DTO, DTO significa Data Transfer Object, tá? O que que significa? Significa que a gente quer mandar dados de uma camada pra outra camada da nossa aplicação. Se você olhar esse cara aqui, ele parece muito com o DTO, porque ele não carrega regra de negócio, tá? Ele basicamente, ele só carrega dados, e a mudança mais próxima de comportamento que esse cara tem, é alterar o nome das próprias propriedades, que nesse caso aqui, se eu deixasse tudo isso aqui como público, o que que iria acontecer no final das contas, iria ser apenas algo que não carrega regra de negócio.

**[04:30]** Agora, o por que que toda vez que a gente vai trabalhar com orientação a objetos, etc, a gente cria isso aqui? É muito comum a gente criar. A gente cria isso por uma coisa chamada normalmente de ORM. A gente tá criando o nosso software orientado ao banco de dados, porque a gente sabe que esse ID vai ter que ser a tabela ID, esse name vai ser o campo ID da tabela, né? Esse address vai ser esse cara, e aí a gente fica preso, porque a gente tá criando a nossa aplicação orientada ao ORM. Mas uma entidade, a gente tem que lembrar que ela tem um ID único, ela carrega valores que alteram com o tempo, ela tem comportamento, e o mais importante nesse nosso caso, ela contém regras de negócio, e essas regras de negócio é o que fazem o DDD ser o DDD.

**[05:31]** E o por que que eu tô dizendo? É porque nessas regras de negócio, você consegue deixar com que esse camarada aí manipule o coração da sua aplicação. Então você vai deixar de encarar a entidade como um cara que tem getters e setters, e que vai falar com o banco de dados, pra um cara que carrega as regras de negócio do seu sistema. Isso significa modelagem de domínios ricos. Por quê? Porque se você tem alguma coisa que tem que acontecer com o cliente, é aqui que você tem que mudar.

**[06:16]** Então o que que são regras de negócio no final das contas? As regras de negócio, no final das contas, são formas de você mudar o comportamento da sua entidade, aplicando validações, fórmulas, qualquer coisa que satisfaça o que o sistema está pedindo. Então o que que vai acontecer, galera? Nessa nossa classe Customer, ela não tem regras de negócio no final das contas. Ela tem esses getters e setters aqui, mas ela não tem, então ela é totalmente anêmica. Ela só carrega dados. Nos próximos vídeos, o que que a gente vai começar a perceber?

**[07:04]** Que qualquer coisa que acabe validando um objeto, qualquer coisa que traga uma exceção, e qualquer coisa que atenda de forma expressiva uma regra que a aplicação precisa, é considerada uma regra de negócio. Então vamos para o nosso próximo vídeo, que a gente vai tratar disso de uma forma um pouco mais prática, mas de uma forma também que você entenda essas nuances, beleza? Então vamos nessa!

---

← [Configurando projeto typescript](../m03-entidades/f319-m03-a02-configurando-projeto-typescript.md) · [Regras de negócio](../m03-entidades/f319-m03-a04-regras-de-negocio.md) →
