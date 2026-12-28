---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Domain category"
aula: 13
titulo: "Tdd ativar e desativar a entidade"
duracao: "05:02"
status: transcrita
conteudo_id: 10821
video_id: "4ddb32a1-541a-4e09-9d2f-4775f552439a"
temas: []
---

# Tdd ativar e desativar a entidade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Domain category](f339-m05-domain-category.md)

← [Tdd e validar a entidade](../m05-domain-category/f339-m05-a12-tdd-e-validar-a-entidade.md) · [Tdd e atualizar a entidade](../m05-domain-category/f339-m05-a14-tdd-e-atualizar-a-entidade.md) →

## Transcrição

**[00:00]** Vamos agora adicionar comportamento a nossa entidade, porque uma entidade também tem que ter comportamento, é isso que garante também que ela seja uma entidade, não só ter ID, não só trabalhar com objeto de valor, não só auto se validar, mas também ela precisa ter comportamento. Quanto mais coisinhas adicionar aqui nela, ela ser contida em si, trabalhar no coração dessa entidade, que é o coração do nosso software, é melhor. Então a gente tem questões de comportamento também que nós vamos validar agora. Vamos abrir aqui o nosso teste, vamos pegar o nosso Category Unit Test, e vamos criar um novo teste aqui. Então vamos criar um teste, o que é isso que a gente vai fazer, vamos show, chamar esse teste de Activate, vamos passar uma função de callback, então aqui a gente vai criar uma entidade, vamos pegar a categoria, e o que a gente vai validar aqui, vou criar um new category, nessa categoria eu vou passar aqui as informações que eu preciso, no caso apenas o name, e o name eu vou dar um nome que passa pela validação, um teste, beleza.

**[01:14]** A próxima coisa que a gente precisa colocar aqui, eu vou colocar esse isActive como falso. Então a primeira coisa que eu valido, eu faço o nosso objeto de categoria, posso pegar já o nosso isActive, e eu espero que esse valor seja falso, então eu espero que ele realmente esteja atribuindo o valor de falso, isso aqui já vai estar, porque eu estou testando a orientação objeto, mas se relaxa, porque a orientação objeto em si da linguagem já foi testada, então, se fosse só esse teste aqui, estaria não errado, mas estaria necessário. Beleza, esse aqui deve passar, opa, não passou, tá, ficou testando que seja true, eu podia fazer um false, igual a gente fez aqui em cima, eu podia fazer um not null também, maravilha, só isso aqui, passou, beleza, esse primeiro teste aqui passou, e agora, o que é que eu vou fazer, eu vou pegar nossa categoria e vou desativar ela, vamos chamar aqui, de Activate, ou melhor, vou chamar esse método de Disable, já que eu estou mudando o status dela, onde que eu vou desabilitar essa categoria, depois que eu desabilitar

**[02:56]** ela, aliás, eu vou ativar né, eu estou viajando aqui no teste, então, a gente está ativando a categoria, estava falso, agora vai ser true, mas agora a gente vai ativar ela, então, Activate, beleza, está dando erro, porque esse método não existe, se eu rodar aqui agora vai dar a etapa ready do nosso teste, a gente está trabalhando bem o nosso TDD, e vamos abrir a categoria, nossa entidade, e vamos adicionar esse novo comportamento, vou escrever aqui embaixo, onde eu quiser, public function, Activate, vou retornar um void, deixar bem claro, não vou retornar nada, não tem que retornar mesmo, o que é que eu vou fazer aqui, eu vou simplesmente fazer um isActive e passo para true, beleza, é isso, se eu rodar aqui, já passou, aqui estava falso, eu chamei nosso Activate e ativei nossa categoria, então mudei o estado dela, o estado dessa categoria, vou duplicar esse aqui, agora a gente vai fazer um deactivate, o disable, beleza, agora a gente vai fazer um disable, que eu chamo metadisable, então vou deixar o valor de food true, aqui precisa de true, vou só inverter, o valor de food true, chamo nosso disable, aí tem que ser falso, maravilha, vamos ver isso aqui, chamo nosso metadisable, e aqui ele passa o isActive

**[04:41]** para falso, maravilha, e eu dei o teste, passou, então com isso, a gente chegou a adicionar um comportamento na nossa entidade, um comportamento onde eu ativo e desativo ela, e a gente testou isso também, então é isso aí, e bora para a nossa próxima aula.

---

← [Tdd e validar a entidade](../m05-domain-category/f339-m05-a12-tdd-e-validar-a-entidade.md) · [Tdd e atualizar a entidade](../m05-domain-category/f339-m05-a14-tdd-e-atualizar-a-entidade.md) →
