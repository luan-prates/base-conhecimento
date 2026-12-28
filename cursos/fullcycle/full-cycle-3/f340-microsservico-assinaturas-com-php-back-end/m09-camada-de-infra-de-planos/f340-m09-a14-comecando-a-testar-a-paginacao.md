---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Infra de Planos"
aula: 14
titulo: "Começando a testar a paginação"
duracao: "04:33"
status: transcrita
conteudo_id: 13199
video_id: "f3fd44f9-ef07-4e9f-bf7b-0447b964f22e"
temas: []
---

# Começando a testar a paginação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Infra de Planos](f340-m09-camada-de-infra-de-planos.md)

← [Testar se update esta funcionando](../m09-camada-de-infra-de-planos/f340-m09-a13-testar-se-update-esta-funcionando.md) · [Trabalhando com o padrão adapter para paginar os registros](../m09-camada-de-infra-de-planos/f340-m09-a15-trabalhando-com-o-padrao-adapter-para-paginar-os.md) →

## Transcrição

**[00:00]** Então agora a gente vai fazer a nossa implementação mais difícil no repositório que é justamente este cara daqui ó, e a gente tem que fazer de uma forma que eu possa reaproveitar, é justamente essa ideia, por quê? Porque aqui a gente definiu que vai retornar uma interface chamada Pagination Interface, então ele precisa de uma classe concreta que implementa essa interface e que retorne justamente isso Existem algumas estratégias, eu posso criar um presenter, outra alternativa também que eu utilizei no último projeto e deu muito certo normalmente se você olhar os outros dois microserviços, eu acabei utilizando a estratégia de utilizar um presenter, aqui eu posso utilizar um adapter, por quê? Como a gente utiliza o Eloquent URM, eu posso criar um adapter que adapta o retorno do Paginator Eloquent URM justamente para implementar, ou seja, adaptar uma interface a outra, esse é o padrão do adapter, eu vou pegar uma interface e adaptar o padrão dela a outra, então eu vou seguir nessa linha, certo?

**[01:01]** Então vamos começar aqui pelo teste, quero fazer um teste para falhar, uma vez que eu explanei como que é a estratégia, agora a gente faz o teste para falhar vamos criar aqui o teste, vamos começar por ele, teste primeiramente vamos fazer um caso que retorna vazio, fazer o show return array, acho que já fizemos esse teste com esse nome, então Paginator, não tem erro aqui porque se tiver dois testes com o mesmo nome, dá um erro insistente por causa disso entities, que no caso ele retorna o nosso objeto de Paginator Paginator, certo? O Paginator que a gente tem alguns parâmetros, vou abri-lo aqui eu tenho um filtro, eu tenho a ordem, eu tenho qual página que eu quero, então a gente pode criar N testes para cada um, para verificar se estão sendo as páginas certas veja que ainda não vou persistir nada no banco, é interessante, a gente até mesmo para validar aqui e aqui nesse cara, o que a gente pode fazer? Expect eu passo esse cara, esse Paginator, o que ele vai retornar? Ele vai ter um método aqui, vamos abrir nossa interface de Paginator, ela que vai determinar tudo vai ter um método chamado itens, que retorna um array de itens, no caso a gente retorna um array de stdclass mas eu poderia até converter esse cara para ser um array, no caso para ser um array de stdclass porque eu vou reutilizar esse cara em outros lugares

**[02:44]** se eu for reutilizá-lo apenas aqui, plano, então eu posso usar um array de plano, sem erro aqui está válido, posso falar que eu vou retornar um array de plano, porque está dentro do core de plano ok, tranquilo, mas se eu fosse utilizar de forma genérica, eu falaria que ele retornaria um stdclass beleza, a desvantagem de retornar dessa forma, é porque aí eu não consigo reutilizar meu presenter, aí eu teria que criar ali um vector method, teria que associar outros partners que talvez adicionariam um nível de complexidade maior então eu vou deixar apenas retornando um objeto genérico, stdclass, que já vai atender muito bem aí lá no meu use case, se eu quiser eventualmente pegar esse stdclass e converter ele para o tipo da entidade posso, inclusive eu acho que eu vou fazer isso, beleza então aqui a gente tem esse cara, deixa eu abrir ele aqui de novo então eu vou ter um método itens, que retorna um array então aqui no nosso teste, eu vou chamar o método itens que ele tem, prefix itens e ele fala que tem que ser um array vazio, subi, subi array, normalmente o array já, a interface obriga isso subi, vazio, beleza então por hora apenas isso, se eu rodar isso aqui, ele vai falhar porque a gente retornou um exception, aí falhou, beleza porque ele simplesmente retornou um exception, e é isso então o que a gente vai fazer na próxima aula, eu vou deixar isso para essa próxima aula que é algo mais complexo talvez eu traga até pronto e explico aqui, a gente vai trabalhar justamente com esse padrão adapter

**[04:29]** para adaptar esse carinha, então é isso aí e bora continuar

---

← [Testar se update esta funcionando](../m09-camada-de-infra-de-planos/f340-m09-a13-testar-se-update-esta-funcionando.md) · [Trabalhando com o padrão adapter para paginar os registros](../m09-camada-de-infra-de-planos/f340-m09-a15-trabalhando-com-o-padrao-adapter-para-paginar-os.md) →
