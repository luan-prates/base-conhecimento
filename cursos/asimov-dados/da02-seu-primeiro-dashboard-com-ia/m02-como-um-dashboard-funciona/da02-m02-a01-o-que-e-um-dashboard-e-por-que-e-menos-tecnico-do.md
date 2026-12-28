---
tipo: aula
curso: "Analista de Dados"
disciplina: "Seu Primeiro Dashboard com IA"
modulo: "Como um dashboard funciona?"
aula: 1
titulo: "O que é um dashboard (e por que é menos técnico do que você pensa)?"
duracao: "05:19"
status: transcrita
conteudo_id: 87306
video_id: "10cbdac1-9db4-4e97-bf93-94c9b36bcf6e"
temas: []
---

# O que é um dashboard (e por que é menos técnico do que você pensa)?

[Analista de Dados](../../00-analista-de-dados.md) › [Seu Primeiro Dashboard com IA](../da02-seu-primeiro-dashboard-com-ia.md) › [Como um dashboard funciona?](da02-m02-como-um-dashboard-funciona.md)

← [Utilizando os seus próprios dados](../m01-criando-seu-dashboard-com-ia/da02-m01-a03-utilizando-os-seus-proprios-dados.md) · [Entendendo o código dentro de um dashboard](../m02-como-um-dashboard-funciona/da02-m02-a02-entendendo-o-codigo-dentro-de-um-dashboard.md) →

Material: <https://drive.google.com/file/d/1wnk87dE-Buvqg5vAD4QK8BfnCWcKrrEm/view?usp=sharing>

## Transcrição

**[00:00]** Bom, galera, nas aulas iniciais, eu quis mostrar bastante coisa prática para que vocês conseguissem já construir os primeiros dashboards de vocês realmente em pouco tempo, sabe, o mais rápido possível. Mas aqui a gente vai com um pouquinho mais de tempo, um pouquinho mais de calma, para explicar melhor alguns conceitos e deixar claro o que a gente está fazendo aqui, inclusive começando por o que de fato é um dashboard. Bom, gente, dashboards vai ter vários conceitos por aí tentando explicar, mas uma forma que eu gosto de entender um dashboard é um site que exibe alguma informação relevante para tomar uma decisão. Então, isso aqui é uma coisa que, para mim, resume bastante o que é um dashboard. Mas vocês podem notar que alguns desses componentes aqui têm mais a ver com aspecto técnico, e outros desses componentes aqui da frase têm a ver mais com conhecimento de negócio.

**[00:47]** E essa é a principal distinção que eu queria frisar nessa aula aqui. Começando pela parte um pouquinho mais técnica, tá? Site, quando eu estou falando de site, eu estou falando de uma página web, ou seja, uma página que eu acesso através de algum link, eu vou lá no meu navegador, entro nela e ela me devolve a informação. Então, um dashboard funciona com essa lógica, a gente já vai falar um pouquinho mais sobre isso nas próximas aulas, mas é importante ter essa clareza de que um dashboard se comporta como se fosse um site. A principal diferença de um dashboard para um site normal é o fato de ele exibir dados, e aí quando a gente está falando de exibir dados, a gente tem que se perguntar de onde estão vindo esses dados, quem tem acesso a esses dados para conseguir olhar eles ou não, e de quanto em quanto tempo esses dados são atualizados. Se é um dashboard mensal, pode ser que ele não precisa ser atualizado todo dia, mas se é um dashboard diário, ele precisa ser atualizado, sei lá, a cada 15 minutos, a cada 5 minutos, ou até em menos tempo que isso.

**[01:40]** Então, esses aqui, na minha opinião, são os principais aspectos técnicos de um dashboard. É um site, a gente tem que colocar ele no ar, por assim dizer, e ele tem a parte de dados que a gente precisa exibir, a gente precisa manipular, a gente precisa lidar com os dados para que a gente consiga exibir eles da melhor forma possível. Só que esses aspectos técnicos, galera, querendo ou não, a IA está fazendo cada vez mais. E isso é mais ou menos o que eu comentei um pouco antes aqui nesse curso, quando eu falei que para chegar num dashboard assim, galera, a gente precisava estudar no detalhe diversos aspectos técnicos, às vezes meio chatinhos mesmo, de como é que eu exibo isso nesse card, nesse tamanho, como é que eu formato essa fonte aqui específica, como é que eu boto essa corzinha vermelha aqui nesse indicador. Fazer esse tipo de coisa na mão consumia muito tempo, muito mais tempo do que a parte interessante, por assim dizer, de responder perguntas, de conseguir ter ideias novas de como analisar, que acaba sendo a parte também mais produtiva ou mais interessante do ponto de vista do negócio.

**[02:38]** E a grande mudança que está surgindo com a IA é que a gente consegue ficar menos tempo nessa parte técnica, ou fazer a parte técnica de uma forma bastante rápida, e a gente tem mais tempo para a parte que tem mais valor para o negócio, que são justamente esses próximos aspectos aqui. Então, um dashboard é um site que exibe alguma informação, então informação relevante. A gente está falando de algo que importa para o negócio, pode ser faturamento, pode ser lucro, pode ser número de clientes, pode ser aumento no número de lojas, de funcionários, e a gente está tratando do que esses números de fato significam. Pode parecer óbvio, mas em mais de oito anos trabalhando com análise de dados, eu já vi muitos analistas que tecnicamente são muito bons, sabem fazer todas as análises, mas não conseguem entender quais números importam para a empresa.

**[03:26]** Então, eles montam um dashboard onde eles botam todos os dados de uma vez, um monte de informação. Então, se eu estou construindo um dashboard assim, que tem um número grande, destacado, eu tenho que saber para quem eu estou construindo esse dashboard, que número que eu tenho que mostrar ali, por que isso é importante ou não é importante para a empresa. E por fim, já comentei um pouco sobre isso, mas essa informação relevante tem que ajudar a tomar uma decisão, senão ela não serve para nada. Então, quem está construindo o dashboard tem que ter clareza de qual decisão precisa sair dali e quem vai tomar essa decisão, porque de novo, se eu sei qual decisão é mais importante tomar, eu sei exatamente qual gráfico é importante exibir aqui, quais números é importante mostrar aqui do lado, e o que pode ser não tão relevante, talvez eu nem precise exibir no dashboard. E isso aqui, galera, eu estou falando de conhecimento de negócio.

**[04:12]** Então, quanto mais os aspectos técnicos estão sendo feitos pelas IAs, mais a parte de conhecimento de negócio ganha valor. Isso, inclusive, abre espaço para pessoas que não são tradicionalmente de TI conseguir ocupar também esse espaço aqui, criando seus próprios dashboards, as suas análises, e conseguindo entregar coisas que têm muito valor para a empresa. Talvez vocês já passaram por essa experiência de, sei lá, interagir com times mais técnicos de TI, e aí tentar passar aquele conhecimento de negócio, vocês não têm acesso aos dados, aí precisam fazer várias reuniões, e aí o pessoal não entende o que vocês precisam, e dá aquela sensação de, cara, eu queria só ter acesso àqueles dados específicos, eu precisava só disso, o pessoal não está entendendo bem o que eu preciso. Pois é, agora esse tipo de pessoa consegue fazer isso por conta própria.

**[04:59]** E é sobre isso que essa trilha aqui vai falar, desse poder de analisar dados, de construir os dashboards, e fazer com que gente que até então não conseguia fazer dashboards, agora consiga. Mas para isso, a gente vai sim precisar saber de algumas coisas técnicas, para que a gente consiga, de fato, guiar AI, e não o contrário. E é isso que eu quero apresentar na próxima aula.

---

← [Utilizando os seus próprios dados](../m01-criando-seu-dashboard-com-ia/da02-m01-a03-utilizando-os-seus-proprios-dados.md) · [Entendendo o código dentro de um dashboard](../m02-como-um-dashboard-funciona/da02-m02-a02-entendendo-o-codigo-dentro-de-um-dashboard.md) →
