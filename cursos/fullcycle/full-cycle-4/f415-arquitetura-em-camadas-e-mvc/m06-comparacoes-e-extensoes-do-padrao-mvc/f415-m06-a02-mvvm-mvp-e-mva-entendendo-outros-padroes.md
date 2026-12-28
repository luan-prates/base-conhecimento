---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura em camadas e MVC"
modulo: "Comparações e Extensões do Padrão MVC"
aula: 2
titulo: "MVVM, MVP e MVA - Entendendo outros Padrões"
duracao: "05:33"
status: transcrita
conteudo_id: 16032
video_id: "a08c15c7-9f8d-49d4-a684-cec164bb0911"
temas: []
---

# MVVM, MVP e MVA - Entendendo outros Padrões

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura em camadas e MVC](../f415-arquitetura-em-camadas-e-mvc.md) › [Comparações e Extensões do Padrão MVC](f415-m06-comparacoes-e-extensoes-do-padrao-mvc.md)

← [Benefícios e Desvantagens de Arquitetura em Camadas](../m06-comparacoes-e-extensoes-do-padrao-mvc/f415-m06-a01-beneficios-e-desvantagens-de-arquitetura-em.md) · [Considerações finais](../m06-comparacoes-e-extensoes-do-padrao-mvc/f415-m06-a03-consideracoes-finais.md) →

## Transcrição

**[00:00]** E aí, pessoal? Hoje temos aqui uma aula rápida, tá? Algo muito simples para vocês entenderem outros conceitos de arquitetura que se parecem um pouco com a questão do MVC que a gente aprendeu aqui juntos no curso, tá? Então, a gente tem alguns cenários aqui de outras arquiteturas que, basicamente, a gente consegue utilizar, onde a gente tem muito parecido com o MVC e até a sigla parecida. Aí você pergunta, tá? Tem MVC, tem MVP, tem MVA, tem MVVM, o que é cada coisa, quando eu devo utilizar, quando eu devo olhar para um projeto e identificar que é um MVVM, um MVP, um MVC ou um MVA. Então, é o que a gente vai aprender aqui rapidinho, quais são as diferenças aqui, muito por cima dessas arquiteturas, tá? Então, primeiro o MVC versus o MVA, tá? Quais são as diferenças aqui dele o padrão MVA ele é basicamente parecido com MVC assim todos são as homens parecidos mas aqui como você vê na imagem ele insere um adapter entre a viu EA model tá então ele tem essa diferença que a gente tem a viu EA model lá no nosso projeto a gente criou a nossa viu que o nosso controller e tal só que ele coloca um adapter um adaptador ali no meio desses dois, tá?

**[01:06]** Então esse adapter, ele basicamente traduz a comunicação entre os dois, permitindo maior desacoplamento. Então a gente consegue desacoplar um pouquinho mais ainda dessas duas tarefas, que já são bem desacopladas, se a gente for parar pra pensar. Então, ele é bastante útil quando a gente tem várias views, por útil quando a gente tem várias views, por exemplo, que consomem o mesmo model. Então vamos supor que a gente tem, vamos supor, uma model de endereço, algo do tipo. Essa model de endereço é utilizada pelo fluxo de empresa, pelo fluxo de funcionário, pelo fluxo de cliente, ou algo assim. Todo mundo utiliza a model endereço. Então pode ser utilizado. Claro que esse exemplo é muito raso, mas só pra vocês tentarem entender ali várias utilizações de um mesmo model então já o MVC ele é mais direto, como a gente já viu o controller ele coordena as ações então a gente tem ali o controller que basicamente ele recebe a informação ele vai mandar as informações pra frente, fazer algumas validações e pronto, ele vai controlar o que está acontecendo a view ela apenas renderiza, então a gente cria aquele render success, por exemplo, que ele só renderiza a mensagem.

**[02:08]** Ela não faz nada além disso, que o resto o controller que faz, tá? E o model, ele representa o dado que está no banco, o dado que está em qualquer outro lugar. Então, a gente tem uma model que representa a informação, a gente tem a view que renderiza só para o usuário de uma forma mais bonitinha organizada e se o controller que organiza isso tudo então seria basicamente a ideia do MVC versus o MVA tá agora o MVP tá então a gente tem MVC MVA agora a gente tem um MVP tá o no MVC o controle ele recebe os dados então vocês lembram que a gente recebe os dados a gente tá aquele request. Para nos. Aí de ou request., a gente recebe os dados, e a gente atualiza a model, e a gente decide como a view vai responder. Então, a gente tem essa informação, a gente tem uma interface que cai no service, o service faz o que tem que fazer, atualiza a model no banco de dados, e aí, depois a gente decide lá na frente como a gente vai fazer com essa informação a partir do view, tá?

**[03:00]** Já no MVP, o presenter, então no caso aqui, quem apresenta a informação, a view, ela substitui o controller e no caso ela vai até um pouquinho além disso, tá? Ela controla ativamente a view, então ela deveria ser passiva nesse caso, né? Então, ao invés da view tomar decisões, na verdade ela só mostra ali a informação. A gente não quer colocar informações, regras lá dentro no MVC. Só que no MVP ela tem ações, ela não é só uma regrinha passiva que mostra informações, tá? Então a gente começa a ter uma mudança nesse caso do formato do view. Então você vê que o MVC e o MVA, ele é muito parecido nas diferenças com relação ao view. E o MVC e o MVP também muda muito a questão do view. Mas a gente não mudou muito a questão da persistência de dados e do service até o momento, porque realmente é bem parecido, tá?

**[03:50]** E agora, por último, o MVVM, tá? Então, a gente tem MVC, MVP, MVA, MVVM agora. Então, no padrão MVC, a gente já viu que o controller recebe o dado, ele valida o dado, ele faz ali o tratamento da informação, chama VIE informação, chama a view, chama o service, ele faz esse gerenciamento para a gente. Então, a gente viu isso muito claramente ali no nosso projeto. Já no MVVM, o controller pega essa informação e envia para um view model, que ele vai basicamente não persistir, mas ele vai guardar, ele vai cuidar dessa informação. Então, ele que vai gerenciar essa informação. Então, a gente tem uma outra peça que é o ViewModel. Por isso que é MVVM, tá? Então a gente basicamente tem ali dentro o controller, que a gente já conhece, e a gente vai direto pra uma ViewModel. A gente não tem ali, por exemplo, um View ou um Service. A gente tem um ViewModel, que é basicamente a persistência e a visualização daquela informação, tá?

**[04:45]** Então a View, ela basicamente se conecta a esse ViewModel e ela fica reagindo a alterações. Então ela meio que fica como se fosse um listener de eventos, vamos assim dizer. E ele fica olhando para esse Model, para esse ViewModel, para ele saber quais alterações ele tem que mostrar para o usuário ou não. É um pouco diferente, na verdade é muito diferente do MVC. De todos aqui o MVVM é realmente o mais diferente do MVC. Então quando vocês verem MVP e MVA vai ser um pouco mais fácil de entender, mas o MVVM é realmente bem mais diferente. Só que eu quis trazer aqui pra vocês conhecerem aqui esses conceitos, tá? Então é basicamente isso, espero que tenha feito sentido aí a diferença dessas arquiteturas. Se vocês verem aí, espero que vocês entendam ou aprendam falar, ah, realmente, essa daqui é MVP, esse daqui é MVC, ou MVA, ou MVVM, e daí pelo menos pra identificar e assim ficar mais fácil pesquisar e entender um pouquinho sobre arquitetura, beleza? Então é isso, vejo vocês na próxima aula e até a próxima.

---

← [Benefícios e Desvantagens de Arquitetura em Camadas](../m06-comparacoes-e-extensoes-do-padrao-mvc/f415-m06-a01-beneficios-e-desvantagens-de-arquitetura-em.md) · [Considerações finais](../m06-comparacoes-e-extensoes-do-padrao-mvc/f415-m06-a03-consideracoes-finais.md) →
