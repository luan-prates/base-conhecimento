---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Python (Back-end)"
modulo: "Dominio"
aula: 2
titulo: "Unit tests - Plan"
duracao: "06:41"
status: transcrita
conteudo_id: 15761
video_id: "630876dd-5b6f-444a-b5c1-5e5f92a44fae"
temas: []
---

# Unit tests - Plan

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Python (Back-end)](../f343-microsservico-assinaturas-com-python-back-end.md) › [Dominio](f343-m02-dominio.md)

← [Entidade plan](../m02-dominio/f343-m02-a01-entidade-plan.md) · [Testes ValueObject](../m02-dominio/f343-m02-a03-testes-valueobject.md) →

## Transcrição

**[00:00]** Muito bem pessoal, a gente tem a nossa entidade plano criada aqui, né? E os nossos value objects, que inclusive a gente pode colocar em outro arquivo se a gente quiser. Muito bem pessoal, então a gente tem aqui o nosso plano, que é a nossa entidade, e os nossos value objects. Inclusive, é interessante a gente mover para um outro arquivo aqui. Vamos chamar de ValueObjects por enquanto. Na verdade, vou chamar de... deixa eu ver... MonetaryValue... ValueObjects. Só por enquanto. Vou mover para lá. E esse aqui também vou mover para lá. E provavelmente eles vão ser utilizados por outras entidades também, tá bom? Qualquer uma que tenha algo relacionado a preço, vai acabar utilizando esse monetary value, beleza?

**[00:46]** E agora vamos criar um teste unitário muito simples para o nosso plan, não vou testar todos os casos, mas só para a gente garantir que ele está funcionando como esperado, né? Então vamos colocar aqui embaixo e vamos pensar aqui test, create plan with default values ou só, create plan with name and price. E aí a gente vai fazer o que? Vai simplesmente, e aqui ele vai ajudar bastante a gente, mas ele não está muito correto, né? Vamos ver. Monetary value, por exemplo, eu não posso passar assim. Eu tenho que passar, eu não sei porque ele não está dando erro de import ainda. Enfim. Em algum momento ele vai dar o erro de import. Se ele não der, eu mesmo vou vir aqui, ó. From source.plan Não está em source ainda, né? From plan import plan. From value objects import monetary value E o que mais? Currency, eu preciso de currency Não necessariamente, mas eu posso É, vou colocar aqui, tá bom?

**[01:50]** E aí só falta eu configurar Acho que o caminho do meu Python Deixa eu ver, ah não Coloquei o test plan dentro do venv sem querer galera Deixa eu tirar aqui Bem que eu estranhei que ele não estava autocompletando nem nada Vamos ver se agora tá Ah beleza, agora eu posso ir para o, beleza. Agora eu posso ir para o meu Monetary Value. Agora eu posso ir para o meu Currency. Inclusive, acabei de ver um erro aqui. Vamos deixar para a gente ver o que vai acontecer? Vamos lá. Currency. E o que eu vou fazer? Estou criando o plano básico. Price Monetary Value com Amount igual a 100. E Currency igual a Currency.brl. Então, foi por isso que eu quis importar, tá bom? Só porque é melhor do que futuramente, se você mudar algum valor lá dentro do seu StringNum, por exemplo, a brl agora é br, por algum motivo, ou brd, brasileiro em dólar, você não precisa ficar mudando todos os lugares do seu código.

**[02:40]** Você pode simplesmente continuar utilizando a mesma chave e só mudar o valor. Mas Mas enfim, detalhes, não tem grande problema. A search plan ponto name basic, igual, e aqui ele tem que botar amount e ok? Então, basicamente, tô criando o meu plano e tô verificando que ele tem um nome e tem um preço e eu vou garantir também que ele tem ele tem um ID, tá bom? Só pra garantir que ele realmente tá herdando da entidade, né? Da nossa entidade base ou algo assim. Eu acredito que eu possa rodar isso utilizando aqui. Opa, olha que legal.. Então a gente achou um erro, vamos ver o que aconteceu.

**[03:27]** Aqui nesse arquivo, vou botar para o lado, acho que vai ficar melhor né? Aqui do lado assim, perfeito. Vê... Aqui em ValueObjects, o que aconteceu? Não está definido. Por quê? Porque a gente colocou ele aqui embaixo. Olha só, então o teste unitário também ajuda a gente a encontrar esses errinhos. E vamos tentar rodar de novo. Não sei porque ele não tá com o botãozinho aqui pra rodar aqui do lado, mas eu posso rodar aqui em cima. Run test. Funcionou perfeitamente. Então com isso a gente criou o nosso primeiro teste. É claro que a gente pode test, raise error, for invalid price, por exemplo, algo assim. E aí, vou deixar até o copilot aqui ajudar a gente, olha, try plan, ele vai tentar colocar um plano, price, monetary value, amount menor que 100, inclusive, bom ponto, a gente pode depois utilizar o Pydantic para garantir que o nosso amount seja positivo, tá bom? Não vou fazer isso agora, mas na documentação do Pydentic tem como você dizer que um campo tem que ser positivo, tem como adicionar validações para aquele campo, então curiosamente foi bom isso aqui, mas eu vou aqui em Currency e vou colocar ABC, beleza? E aí eu não sei qual que é o erro exatamente que dá? Acho que isso, invalid value for currency ABC, eu estou assumindo, tá bom? Então, eu vou fazer um try, accept e assertion pra garantir e que senão ele dá um assert false.

**[04:53]** Então, esse aqui é um padrãozinho interessante, eu geralmente utilizo o with pytest.razors, mas esse padrãozinho aqui também faz sentido, por quê? Ele vai tentar executar essa linha de código, se der uma ex exceção ele vai pegar essa exceção e vai verificar se essa exceção bate com isso aqui caso não deu uma exceção ele vai dar um assert falso diretamente seu teste vai falhar você garante que ele tem que ter uma exceção vamos rodar olha só perfeito também foi vamos ver aqui ó vamos quebrar propositalmente para ver se isso realmente está funcionando. Tá, então na verdade o meu teste não está rodando como esperado. O que falta aqui? Não sei porque ele não... Acho que é porque eu não instalei o PyTest, gente. Acho que faltou instalar o PyTest. PIP install PyTest.

**[05:39]** E eu selecionar o PyTest como nosso... Cadê? Faz tempo que eu não configuro isso assim pela ideia. Então, eu vou rodar pelo terminal mesmo, tá bom? Então, deixa eu pegar aqui. Path, no content root. PyTest. Test plan. Ah, agora sim, olha só, falhou. Invalid value for currency. E, na verdade, ele deu currency. Input should be..., alguma coisa assim. Então, eu vou copiar essa mensagem aqui, InputShouldBe um outro, e vou fazer o seguinte, Assert InputShouldBe in String E. Então, basicamente, eu estou verificando um pedaço da nossa string, tá bom? Que deve estar naquela mensagem de erro. Ah, agora sim ele está mostrando a setinha, tinha esquecido de instalar o PyTest Então vamos rodar aqui, perfeito o teste passou, bem que estava esquisito, vamos rodar esse de cima O teste passou também, então foi de bola gente Nossos testes estão passando e é assim que a gente verifica que a nossa entidade funciona como a gente espera

---

← [Entidade plan](../m02-dominio/f343-m02-a01-entidade-plan.md) · [Testes ValueObject](../m02-dominio/f343-m02-a03-testes-valueobject.md) →
