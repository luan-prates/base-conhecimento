---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Estrutura do projeto"
aula: 3
titulo: "ContextMap"
duracao: "07:43"
status: transcrita
conteudo_id: 8493
video_id: "f622ce7b-5960-46d6-9890-0046adb38c1c"
temas: []
---

# ContextMap

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Estrutura do projeto](f323-m03-estrutura-do-projeto.md)

← [Relembrando DDD](../m03-estrutura-do-projeto/f323-m03-a02-relembrando-ddd.md) · [Comunicação entre módulos](../m03-estrutura-do-projeto/f323-m03-a04-comunicacao-entre-modulos.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora, neste vídeo, a gente vai olhar os contextos aqui, realmente, desse nosso mini projetinho que a gente vai fazer, para ficar um pouco mais simples o entendimento e, principalmente, porque esses contextos vão evoluir na própria estrutura do nosso sistema monolítico. Então, o que acontece aqui, pessoal? Eu fiz uma separação extremamente chula mesmo, de uma possível loja virtual. Então, o que acontece aqui, eu quero que você entenda. Quando nós estamos separando qualquer coisa por contextos, você sempre vai lembrar que você vai ter o quê? O domínio principal. E o nosso domínio principal, no final das contas, é a razão daquela parada existir. E, eventualmente, você pode até mais do que domínio dos principais. Mas, de forma geral, quando a gente está pensando em um e-commerce, o que você pensa? É o cara entrando em uma loja, tendo uma diversidade enorme de produtos, para que ele consiga navegar e, depois, fazer a compra. Então, na minha interpretação aqui, nessa visão que eu estou tendo para simplificar as nossas coisas, o que eu estou pensando? Eu estou pensando que esse cara aqui é o meu cara principal.

**[01:27]** Como assim o meu cara principal? Eu estou pensando que, sem isso aqui, a gente não tem a razão da minha loja existir. Sem produto, sem navegação, sem categoria, sem organização, sem verificação, não tem necessidade do meu sistema existir. Por outro lado, o que você vai perceber? Você vai perceber que, em algum momento, eu vou, por exemplo, a minha loja, ela vai precisar de ter os meus produtos. E esses meus produtos, o que vai acontecer com ele? Ele vai ter que ter uma área, um departamento específico para a geração, para a criação desses produtos. E a criação desses produtos tem diversos processos que eu, que não sou da área de varejo, não consigo nem imaginar. Então, tem os fornecedores, tem a pessoa que vendeu o produto para você, você tem as notas fiscais de compra do produto, você deve ter uma infinidade, os lotes, deve ter muita coisa ali, o estoque daquele produto e coisas desse tipo. E, obviamente, tudo isso é feito para suportar, no final das nossas contas, a nossa loja virtual. Então, o que vai acontecer aqui? Esse cara aqui, ele é um domínio auxiliar aqui para mim, porque ele é um contexto aqui que ele trabalha de forma auxiliar. Ele existe para que essa minha loja fique no ar, para que os meus clientes possam entrar. Legal? Da mesma forma, qualquer loja que se preze, ela precisa ter o quê? Uma forma de administrar os seus clientes. Uma forma para que os seus clientes possam

**[03:12]** fazer a compra. Uma forma para que os seus clientes possam ter suporte. Uma forma para que o seu cliente tenha a parte de pós-venda. Então, eu estou jogando tudo no mesmo balaio e deixando isso aqui. Como Customer ADM, Administração do Consumidor. Provavelmente, esse contexto, ele também, se você olhar, ele poderia ser dividido em múltiplos outros contextos. Suporte, ticket, saque, a parte de atendimento. Poderia ter muita coisa aqui em relação ao cliente, o login do cliente, os dados cadastrais do cliente. Então, perceba que a gente tem tudo isso aqui. Então, esse cara veio para auxiliar esse cara aqui. Legal?

**[04:07]** Então, nesse nosso caso, eu tenho o meu cara principal, eu tenho esse cara que veio para me ajudar. Outro cara que veio para me ajudar aqui também. O meu checkout. Afinal de contas, eu não consigo finalizar uma compra sem um carrinho de compras com o meu processo de checkout, que eu clico em finalizar pagamento. Esse checkout, eventualmente, ele pode ter estratégias de cupom de conto. Ele tem que saber, por exemplo, se esse produto tem estoque. Tem diversas coisas nesse momento que esse meu checkout precisa ter. Mas lembrando, esse checkout só existe para suportar esse cara aqui. Então, esse cara também auxiliar. Agora, olha só que interessante. O meu cara de pagamento, eu poderia dizer que esse cara, ele é um domínio genérico. O que significa um subdomínio genérico? É um cara que eu consigo substituir facilmente. É um cara que pode ser um cara de prateleira. Pode ser uma gateway de pagamento, onde eu posso mudar de várias gateways.

**[05:22]** Eu posso ter um outro cara genérico aqui também, para parte de nota fiscal. Onde esse cara, eu posso pegar um sistema de prateleira e fazer uma integração, que quando uma compra é realizada, eu mando esses dados para esse sistema de prateleira e ele vai emitir as notas fiscais para mim. Então, depende muito de como cada empresa trabalha. Eu vou dar um exemplo para você. Tem empresas que não querem se responsabilizar com essa parte de nota fiscal, porque realmente é algo complexo. E ela tem diversos sistemas de prateleira que ela pode ter. Então, ela pega um sistema de prateleira, faz uma integração e o sistema de prateleira gera as notas. Porém, tem outras empresas que eu conheço, em casos extremamente específicos, que o que ela faz? Ela tem o seu próprio processo e o seu próprio sistema de gerar notas fiscais, porque é uma parte core que ele não quer substituir. Eu vou dar um exemplo para você. O Mercado Livre, ele tem uma área de geração de notas fiscais. Os caras emitem, sei lá, mais de milhão de notas fiscais por dia. Ele não quer passar esse bastão para outra pessoa, porque é algo extremamente crítico. Um produto não sai de distribuição sem nota fiscal. Legal? Então, esses dois caras aqui, eles podem, de acordo com o contexto da empresa, com a visão que a empresa tem, estratégica naquele momento, ser um cara tanto auxiliar como genérico. Se for genérico, significa provavelmente eu vou usar soluções de terceiro. Se

**[07:07]** for auxiliar, é porque realmente é um cara bem estratégico que vai me ajudar a trabalhar aqui no Brasil. Então, eu quero que você pense dessa forma, somente para ficar um pouco mais claro aqui para gente. Legal? Então, essa que é a nossa ideia desses nossos contextos aqui, somente para a gente relembrar. E você vai ficar pensando, Wesley, por que você tá falando disso? Eu tô falando disso porque vai ser baseado nesses contextos que a gente vai organizar o nosso sistema monolítico. Beleza? Então, é isso aí. Um grande abraço para você e até o nosso próximo vídeo.

---

← [Relembrando DDD](../m03-estrutura-do-projeto/f323-m03-a02-relembrando-ddd.md) · [Comunicação entre módulos](../m03-estrutura-do-projeto/f323-m03-a04-comunicacao-entre-modulos.md) →
