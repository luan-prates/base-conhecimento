---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Value Objects"
aula: 3
titulo: "Value Objects na prática"
duracao: "07:36"
status: transcrita
conteudo_id: 7645
video_id: "45df02e5-2e1a-41b5-9aca-bca1a2648f50"
temas: []
---

# Value Objects na prática

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Value Objects](f319-m04-value-objects.md)

← [Entendendo Value Objects](../m04-value-objects/f319-m04-a02-entendendo-value-objects.md) · [Introdução aos agregados](../m05-agregados/f319-m05-a01-introducao-aos-agregados.md) →

## Transcrição

**[00:00]** Bom, pessoal, olhando o nosso código agora, a gente começa a perceber que ele deixa de ter expressividade aqui no nosso address, porque no final das contas, esse cara aqui ele representa apenas uma string, e não as regras necessariamente que um endereço precisa ter. Ele precisa ter número, ele precisa ter cidade, estado, CEP, etc, ou seja, a gente está trabalhando com um tipo primitivão aqui, que realmente acaba não ajudando muito em tudo que a gente está fazendo. Então, como que a gente consegue resolver isso aqui? Através de um objeto de valor. Então, eu posso colocar aqui, por exemplo, address.ts, aí eu vou colocar aqui uma class address, aqui para mim, e aqui, nossa, o Autopilot está me ajudando, então eu não vou descartar a ajuda não, galera.

**[00:52]** Aqui é o Autopilot e aqui é o preenchedor automático, inteligência artificial do GitHub. Então, mas aqui tem algumas coisas que a gente vai ter que mudar, tá? Seguinte, primeira coisa que a gente tem que pensar em um objeto de valor. Ele não tem ID. Por quê? Ele é apenas um conjunto de propriedades que representa algo para o nosso sistema, tá? Então é isso que a gente tem que pensar. Outra coisa é que a gente não precisa desse active aqui também, tá? Então o endereço, vamos dizer aqui para a gente, eu não preciso nem de country aqui também. Vamos deixar só o endereço simples, tá? Então o que que acontece? Eu vou remover o ID, eu vou remover o country, e o que que eu vou fazer também? Então vamos lá, remover o ID, vou remover o country aqui também, beleza?

**[01:39]** Então o que que acontece aqui nesse caso? Eu tenho um objeto de valor, mas o que que acontece aqui nesses casos aqui, deixa eu só tirar essa validação, espera um pouquinho que a gente já chega lá, o que que tem de particular nessa classe, se você perceber agora aqui comigo? Você vai perceber que todos esses caras aqui, eles são caras privados, são atributos privados, e como eles são atributos privados, eu não consigo fazer alteração direto neles. Você vai perceber aqui também que eu tenho um construtor, então toda vez que eu for criar esse meu objeto, eu vou ter que passar todas essas propriedades aqui para o meu construtor e ele vai colocar aqui dentro.

**[02:26]** Uma outra coisa que você vai perceber é que esse cara tá se validando, aqui a gente botou qualquer regra, a gente pegou até a regra que veio do Autopilot, mas o importante aqui é você entender que esse objeto de valor, ele vai se manter consistente o tempo inteiro, principalmente porque ele possui uma validação, e aí vai depender o nível de validação que você vai querer, legal? E uma coisa que você vai perceber é que depois que eu criar, depois que eu criar esse meu objeto de valor, não vai ser mais possível eu fazer a alteração, por quê? Porque eu não consigo mais mudar os atributos privados e eu não tenho getters e setters, então se em algum momento eu setar para o meu usuário um endereço, a única forma de eu mudar o meu usuário de endereço é criando um novo objeto de valor e atribuindo esse cara para ele, então aqui que é o coração da coisa que você tem que se ligar.

**[03:29]** Uma outra coisa interessante que você consegue fazer com o objeto de valor é que você, com ele, você pode também criar diversas formas de visualizar essas informações quando você precisa, por exemplo, eu posso colocar aqui um, sei lá, um toString, tá? E nesse meu toString eu vou retornar aqui esse emprego, street, number, zip code e cidade, então eu posso colocar rua José Bonifácio, número XPTO, cidade e o estado aqui que eu moro, por exemplo, legal? Eu posso colocar dessa forma e daí eu consigo visualizar, ou eu posso dar um toString no padrão americano, um toString no padrão brasileiro, sei lá, qualquer coisa desse tipo.

**[04:24]** Então o grande ponto aqui que a gente tem é que eu consigo visualizar de diversas formas esse meu objeto, caso eu precise, mas eu não consigo fazer as alterações. Uma outra coisa interessante aqui é que, imagina que você está fazendo isso com CPF, você pode retornar um CPF com máscara, um CPF sem máscara, um CPF sem o dígito verificador, então por quê? Porque você consegue manipular esse objeto, mas ele não pode ser alterado e ele não é único, a ideia dele não é só uma identidade, é carregar propriedades e essas propriedades elas podem ser exibidas de diversas formas. Então quando a gente chega aqui, tem que dar aqui nesse caso um export, default, class address, e aqui o que eu vou fazer?

**[05:19]** Eu vou mudar esse meu address para o meu tipo, address que eu acabei criando aqui pra mim. Ele já fez importação, ele está obrigando inicialização, como eu não quero que ele inicialize, eu posso falar que ele vai inicializar, que ele pode inicializar em branco, e aqui o que acontece? Ele não é obrigatório no construtor, por exemplo, mas eu posso colocar sem nenhum problema um set address aqui pra esse cara, onde ele vai receber um endereço, mas o endereço que ele vai receber é do tipo address, então não tem como eu setar um endereço diferente desse camarada aqui, e se eu quiser mudar, eu dou um outro set passando um novo cara aqui pra ele, e obviamente esse cara aqui não pode ser, ele não tem um lent, ele tem que ser diferente de undefined, em relação a isso aqui pra gente.

**[06:19]** Então se você começar a perceber, eu tenho aqui, apesar de ser uma classe muito simples, ela é muito expressiva, então eu tenho um identificador único, eu tenho o nome do cliente, se eu quisesse ser um pouco mais expressivo ainda, eu poderia falar que, sei lá, um campo full name, onde o full name é um objeto de valor, onde eu tenho o first e o last name, às vezes a gente não precisa chegar nesse ponto, e a gente vê se o cara ativa ou não, mas pra eu ativar e desativar, o que eu faço? Eu tenho um método de ativar e desativar, eu não mudo algo pra true ou pra false, eu simplesmente ativo ou desativo esse camarada aqui pra mim, legal? Então era isso que eu queria passar pra você sobre o objeto de valor, fica ligado nos seus tipos primitivos, será que você precisa dele, será que não vale a pena você trabalhar, e novamente galera, isso aqui não tem nada a ver com banco de dados, eu não tô dizendo que no meu banco de dados eu vou ter que ter uma tabela e endereço, tanto porque o endereço não tem um ID, isso aqui, essa modelagem, não tem nada a ver com a minha modelagem de persistência, modelagem de persistência é uma outra etapa do processo de desenvolvimento.

**[07:31]** Maravilha? Um grande abraço pra você, tudo de bom e até o nosso próximo vídeo.

---

← [Entendendo Value Objects](../m04-value-objects/f319-m04-a02-entendendo-value-objects.md) · [Introdução aos agregados](../m05-agregados/f319-m05-a01-introducao-aos-agregados.md) →
