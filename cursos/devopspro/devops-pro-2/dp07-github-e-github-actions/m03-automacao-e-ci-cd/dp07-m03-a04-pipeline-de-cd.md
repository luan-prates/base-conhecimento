---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Automação e CI/CD"
aula: 4
titulo: "Pipeline de CD"
duracao: "09:03"
status: transcrita
conteudo_id: 890
video_id: "440fe93f-31e9-45a8-8e88-38b95ea4a4ef"
temas: []
---

# Pipeline de CD

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Automação e CI/CD](dp07-m03-automacao-e-ci-cd.md)

← [Pipeline de CI](../m03-automacao-e-ci-cd/dp07-m03-a03-pipeline-de-ci.md) · [GitHub Actions](../m03-automacao-e-ci-cd/dp07-m03-a05-github-actions.md) →

## Transcrição

**[00:00]** CD vem de Continuous Delivery ou Continuous Deployment. Tem uma diferença entre esses dois que eu vou explicar daqui a pouquinho. E a gente vai implementar na prática também com o GitHub Actions. Mas o conceito de CD, de Continuous Delivery ou Continuous Deployment, ele vem logo depois da pipeline de CI, da integração contínua, do continuous integration. A função da pipeline de CD é garantir que essa nova release gerada, esse novo pacote, esse novo entregável, ele vai ser executado em um ambiente. Ah, Fabrício, mas o CD só é utilizado para produção? mas o CD só é utilizado para produção? Não, eu posso utilizar a pipeline de CD para fazer o deploy no ambiente de homologação, de teste, pré-produção da vida, eu posso utilizar a pipeline de CD também.

**[00:57]** Nada me impede. Inclusive, uma boa prática que eu vou falar para você aqui é implementar a pipeline de CD num ambiente que tenha menos impacto, um ambiente de desenvolvimento, ambiente de homologação, algo desse tipo. Não começa direto lá em produção não, pelo amor de Deus. O processo da pipeline de entrega contínua, o continuous delivery, o continuous deployment, ele começa no momento em que eu crio ali a nova release, né? Onde onde eu pego a nova release, ou seja, no final da minha pipeline de CI, de integração contínua, e o resultado final, o meu final aqui, a minha outra ponta, vai ser o que? O meu deploy em ambiente.

**[01:44]** Opa, ambiente, certo? O resultado vai ser o deploy em ambiente. Opa, ambiente. Certo? O resultado vai ser o deploy em ambiente. Não importa se é teste, não importa se é homologação, não importa se é produção. Eu tenho que fazer o deploy aqui em um ambiente. Beleza? E aí, o que eu vou ter aqui na minha pipeline de CD? No meu continuous delivery ou no meu continuous deployment? Eu vou ter aqui todas as etapas para garantir essa entrega. Então, também seja feita para garantir a qualidade dessa entrega. Então, o que eu vou ter aqui? Eu posso ter aqui teste, certo? E aí, aqui a gente fala mais sobre teste funcional, certo?

**[02:36]** Teste funcional ou teste de regressão, teste de funcionalidade, onde a gente tem ali, normalmente, um Selenium fazendo ali a navegação no sistema para verificar se tá tudo realmente funcionando eu posso ter também aqui teste manual sim como eu tenho um ambiente aqui eu posso ter aqui a minha equipe de que a fazendo a validação posso ter uma pessoa realmente navegando na aplicação fazendo todos os testes verificando se tudo está funcionando corretamente. Então, eu posso ter o teste funcional e o teste manual. Só é importante entender que se eu estou trabalhando com o teste manual, esse teste vai ser mais lento, que tem uma pessoa ali realmente testando e validando. E essa mesma pessoa pode fazer o teste de uma maneira errada pode acabar fazendo o teste de uma maneira pulando em alguma etapa ou porque a documentação não está bem claro algo desse tipo e ter algum problema isso aqui não impede que vão barbante ali pro meu ambiente de homologação ou de produção, né?

**[03:46]** Mas diminui consideravelmente, né? E é comum também, né? Eu ter aqui nessa etapa, eu ter aqui uma liberação manual, sei lá, uma aprovação. Uma aprovação aqui manual. E aí quando a gente vê, né? Que aprovação já dá ali um certo receio, já bate ali um desespero porque quando a gente fala em processo manual, quando a gente não implementa DevOps, essa aprovação normalmente é um e-mail envio de documento, aprovação em cartório, pedido a bênção para o Papa, aquele processo extremamente burocrático mas aqui quando eu boto um processo de aprovação ele tem que ser tão simples quanto um clicar de botão tem que ser tão simples quanto entrar ali na página fazer um clipe no botão e aí fazer ali o processo de deploy no ambiente, certo?

**[04:45]** Então, esse processo aqui de aprovação não pode ser burocrático. Pode ser um envio de e-mail com um link para a pessoa ir aprovar ou um envio para um chat no Discord ou no Slack, no Teams, não importa. Mas esse processo tem que ser o mais ágil e menos burocrático possível certo E aí qual é a diferença entre entrega contínua e deploy contínuo a entrega contínua ela é o processo onde eu faço o depósito no ambiente de forma contínua Claro mas aprovação para o ambiente de produção o processo aqui de promoção na vamos dizer assim de homologue ou homologue o teste ou não importa mas do meu ambiente de homologação para o meu ambiente final aqui é produção na corrente trabalha com entrega contínua, esse processo aqui, ele tem um momento, ele tem uma etapa aqui manual.

**[05:51]** Certo? Aqui, manual. Aqui é manual. Isso quando eu falo da entrega contínua. Certo? No meu CD, que é o Continuous Del continuous delivery aqui de homologação para a produção eu tenho um processo manual já quando a gente fala no continuous deploy ou deploy contínuo eu colocar aqui ó deploy contínuo a gente tá fazendo aqui o processo todo automático então ele vai do do meu comitê de código até a produção de forma automática sem intervenção humana quando a gente fala em entrega contínua eu tenho essa diferença aqui certo E aí vão minhas dicas para você montar a sua primeira pipeline de decidir primeiro tá eu recomendo que você comece com a entrega contínua principalmente se você não tem ainda a execução das boas práticas de qualidade de entrega de software se você não faz teste se você não tem ali o teste é funcional se não tem teste manual né tudo isso você tem o teste funcional, se não tem teste manual, tudo isso, se você não tem o teste manual, você vai fazer entrega manual.

**[07:10]** Mas, enfim, é importante você começar pela entrega contínua. Principalmente porque produção acaba tendo um processo com mais... não é cuidado, vamos dizer assim, um processo ali com mais... não é cuidado, vamos dizer assim, mas eu tenho ali um passo a mais na hora de colocar em produção. E uma outra coisa é, não comece colocando processo automático para produção. Coloca a sua pipeline para fazer o deploy em um ambiente de menos impacto, como por exemplo desenvolvimento. Ganhou maturidade, ganhou confiança no processo, na automatização, coloca para ir rodar também em homologação, depois coloca em produção. E de novo, mesma dica da pipeline de CI, da integração contínua.

**[08:07]** Se você não tem todas essas etapas ainda definidas de teste funcional, teste manual, aprovação, não tem problema. Começa pegando a release e fazendo o deploy no ambiente. É claro, pode fazer isso no ambiente de teste, no ambiente de desenvolvimento, porque aí você já está testando aqui o processo. Ganhou maturidade, começou a adotar as práticas de teste, insere aqui também de forma automática. Testa manualmente e depois coloca ela aqui de forma automática. Você vai ver que o processo não só de maturidade da sua equipe, mas também de automação em todo esse fluxo vai aumentar e vocês vão conseguir entregar software com muito mais eficiência, com muito mais eficiência com muito mais qualidade beleza bom então agora que você entendeu o conceito de pipeline DCI e pipeline DCD vamos falar aqui agora um pouquinho sobre o GitHub Actions que é a ferramenta que a gente vai utilizar aqui em todo o processo então vamos lá

---

← [Pipeline de CI](../m03-automacao-e-ci-cd/dp07-m03-a03-pipeline-de-ci.md) · [GitHub Actions](../m03-automacao-e-ci-cd/dp07-m03-a05-github-actions.md) →
