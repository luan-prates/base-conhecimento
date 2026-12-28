---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Python (Back-end)"
modulo: "Dominio"
aula: 3
titulo: "Testes ValueObject"
duracao: "06:49"
status: transcrita
conteudo_id: 15762
video_id: "00df66e7-7d5c-4031-a202-aae9dd6454a2"
temas: []
---

# Testes ValueObject

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Python (Back-end)](../f343-microsservico-assinaturas-com-python-back-end.md) › [Dominio](f343-m02-dominio.md)

← [Unit tests - Plan](../m02-dominio/f343-m02-a02-unit-tests-plan.md) · [Entidade UserAccount](../m02-dominio/f343-m02-a04-entidade-useraccount.md) →

## Transcrição

**[00:00]** Pessoal, rodando os testes, talvez você tenha percebido que a gente está recebendo esse aviso aqui. Warning, deprecation message, dizendo que o nosso config está deprecated e que é para utilizar o config dict. Se você seguir esse link, você vai ver que no fim das contas ele te leva para a documentação de como migrar da V1 para V2, principalmente. E ele fala sobre utilizar aqui o modo config. Change to config. Ele fala que agora você deveria aceitar esse atributo de classe aqui com os mesmos valores. Então a gente vai vir aqui em class config, vou comentar e vou colocar modo config e vai ser um dicionário com frozen os dois pontos, true, pronto. Agora vamos rodar os nossos testes mais uma vez, by test, e a gente já não tem mais aquela warning.

**[00:49]** Mas, falta a gente verificar se realmente o nosso value object aqui, o monetary value, ele realmente está se comportando como um value object. Ou seja, se eu consigo fazer uma comparação entre ele e se ele não me permite alterar um atributo por causa do frozen igual a True. Então eu vou criar aqui um teste MonetaryValue. Melhor, vamos criar um teste ValueObject, tá bom? Porque mais para frente a gente vai generalizar também esse ValueObject. E aí vamos lá, test Can, ou melhor Test equals compare Attributes E aí a gente vai criar um valor 1 Monetary value Eita, tá difícil aqui E MV2 Que vai ser a mesma coisa Tá bom? Então vamos importar E aí aqui ele vai reclamar porque... Ah tá, mais uma vez, Amount e Currency. Aqui Amount e Currency. E lembrando que aqui você pode colocar, ao invés de USD, você pode fazer Currency.USD para ter a referência da variável e não só utilizar um valor hardcoded.

**[02:06]** E aí vamos ter que importar. Importei. E vou garantir que a search MV1 é igual a MV2. E vamos rodar isso aqui. Perfeito, passou. Vamos verificar se realmente ele falha quando a gente faz assim. Falhou. Nossa, um monte de erro aqui, porque no fim das contas... Ah não, desculpa, eu coloquei o valor errado aqui, a sintaxe errada. Pronto, vamos verificar. Olha só, expected, actual, e aí clique to see difference. O que importa é que assertionError, ele falou que é igual, ou melhor, ele falou que eu tô tentando falar que é diferente, na verdade é igual. Enfim, vamos voltar aqui pra como tava antes, perfeito. E por fim, Tests cannot mutate attributes.

**[02:53]** E aí eu vou fazer a mesma coisa, eu vou criar um Monetary Value, opa, apertei Tab aqui, mas tá bom. Ó, vou criar um Monetary Value, e olha aqui, curiosamente o Copilot aqui tá utilizando o outro padrão que eu tinha comentado, que é o que eu costumo utilizar, que é o withPyTest.raises Inclusive eu nunca tinha visto esse frozen instance error, tá? Ele pelo visto é do data class, não é ele que a gente quer. A gente vai ter um validation error do próprio PyDantic. Vamos colocar as error de erro importar aqui o PyTest. E, por exemplo, se eu tentar mudar esse cara, ele vai dar um erro. E eu posso fazer um assert. Sempre esqueço qual é o erro que vai dar. Vamos ver aqui.

**[03:39]** Vamos fazer o seguinte. Vamos rodar só um. E vamos ver o erro que vai dar. Enfim, o teste passou, mas eu ainda quero ver qual é o o erro que dá que eu sempre esqueço. Eu vou dar um print e aqui dentro, tá bom? E vou rodar, vamos ver se ele vai mostrar. Print... não mostrou. Puxa vida. Ah não, desculpa. Enfim, eu sempre esqueço qual que é a mensagem de erro aqui do PyDantic. Eu vou fazer o seguinte, eu vou rodar sem o nosso PyTestRaises e você vai ver que vai dar um erro, olha só. Vamos rodar aqui para baixo, nameAmount, checkFrozen, raisePydentic, instanced isFrozen, tá bom? Então eu vou procurar por essa string aqui, basicamente. Então a gente vai fazer o quê? with PyTest.raises e a gente pode colocar o validation erro do próprio PyDent, que é como você pode ver aqui embaixo, é o erro que foi lançado no fim das contas, tá bom?

**[04:34]** Ah, e aí a gente pode fazer aquele asEar e tentar fazer o assert na string dentro desse valor, ou a gente pode utilizar também o match igual, e não é isso aqui não peraí, a gente vai colocar instance is frozen e eu acredito que isso vai passar, vamos testar outra coisa vamos errar aqui propositalmente falhou, beleza, porque não vai encontrar esse padrão, quer ver olha só, rejects instance is frozen não encontrou, e o input que ele recebeu foi esse aqui, monetarys instance frozen, não encontrou. E o input que ele recebeu foi esse aqui. Monetary value, instance is frozen. Então, esse é um pequeno macete para você, ou melhor, um macete para você descobrir qual é a mensagem de erro, utilizar esse match. E, de novo, não tenho preferência, desculpa, eu tenho preferência, mas não acredito que tenha uma grande diferença de você utilizar o try-except, eu particularmente acho isso aqui um pouco mais limpo, mas a sintaxe pode não ser tão óbvia e você precisa especificamente do pytest aqui, mas não acho que seja um problema também, já que você vai utilizar o pytest a maioria das vezes para rodar os seus testes. Então com isso a gente garante que esse nosso value object está funcionando para não alterar atributos e que ele também retorna verdadeiro se todos os valores forem iguais. Por exemplo, vamos fazer para garantir test not equals e aí vou deixar o PyCharm verificar aqui para mim, rodar aqui e aqui vou deixar o copilot preencher para mim porque é um teste muito bobo, exatamente o op desse aqui, e vamos executar perfeito também, passou e agora no nosso terminal, vamos rodar um pytest para ver se está tudo passando maravilha, e por fim a última coisa que a gente pode fazer aqui é pegar esse

**[06:15]** nosso model config e jogar para um objeto chamado value object base model e ele vai ter só um ModelConfigRosen com dois pontos true. E aí agora ao invés do meu MonetaryValue herdar de BaseModel, ele vai herdar de ValueObject. Bom, assim como a gente fez quantidade, a gente cria um ValueObject padrão aqui para gente. Eu acho que tá bom de testes por hoje, queria terminar aqui o teste do nosso

---

← [Unit tests - Plan](../m02-dominio/f343-m02-a02-unit-tests-plan.md) · [Entidade UserAccount](../m02-dominio/f343-m02-a04-entidade-useraccount.md) →
