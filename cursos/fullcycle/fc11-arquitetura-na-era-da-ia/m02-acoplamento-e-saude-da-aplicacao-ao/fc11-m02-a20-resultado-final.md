---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Acoplamento e saúde da aplicação ao longo do tempo"
aula: 20
titulo: "Resultado Final"
duracao: "03:44"
status: transcrita
conteudo_id: 18130
video_id: "363c1109-9352-44d3-97ba-5b80c4900202"
temas: []
---

# Resultado Final

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Acoplamento e saúde da aplicação ao longo do tempo](fc11-m02-acoplamento-e-saude-da-aplicacao-ao.md)

← [Removendo Todos Os Itens da Zona de Perigo](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a19-removendo-todos-os-itens-da-zona-de-perigo.md) · [Considerações Finais](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a21-consideracoes-finais.md) →

## Transcrição

**[00:01]** Bom, pessoal, finalmente aqui ele terminou o processo de refatoração. Demorou um pouco porque ele mexeu em bastante coisa, inclusive alguns bugs plantados que eu tinha colocado, tá? E ele fez aquele processo de Code Review. Isso foi um ponto também que demorou. Agora, tem um ponto aqui importante, é que a ideia que ele trouxe aqui é que ele pegou módulos como Order Service, Notification, Sales, Logger, etc. onde estavam na zona de dor ou com um acoplamento referente muito grande, e ele conseguiu meio que reequilibrar aqui, e aqui principalmente a parte de Logger, ele conseguiu melhorar bastante em relação a isso aqui, as classes helpers aqui ele também removeu, aqui não precisava, e acabou refatorando mesmo aqui de forma geral.

**[00:49]** Meu objetivo aqui é não ficar mostrando os detalhes de informação, a qualidade do código, não é disso que se trata, eu falei isso aqui várias vezes, mas realmente entender a possibilidade que você tem de tentar melhorar isso. O gráfico da geração acabou ficando dessa forma agora aqui. Então, se você perceber, todos os caras da zona de dor acabaram saindo. Esses caras pequenininhos aqui... Eu nem considero, de forma geral, eles como se fossem uma zona de dor, porque eles são caras muito pequenos, com uma instabilidade média aqui. Então, se você começar a perceber, a gente está aí, de forma geral... deixando o nosso sistema ali menos acoplado. A gente está trabalhando com diversas interfaces, tem uma interface gordona aqui, que é o de types, ou seja, basicamente muita gente depende dele, mas é uma interface.

**[01:42]** E aqui nós temos o nosso composition.ts, que ele realmente virou uma classe de Deus, mas ele está equilibrado em relação a isso, porque ele está mais próximo da linha, mas... Tem pouca dependência, mas ele é sim para ser um cara que tem classes concretas nele. O ponto principal é, como ele é de alta instabilidade, ele pode ser quebrado ali em relação a diversos aspectos quando os outros caras podem quebrar. Mas o grande ponto é que ele depende... desses caras, então ali nesses tipos de coisas, caso não tem muito o que fazer, obviamente a gente poderia mudar, criar outras estratégias para esse composition ou usar outros padrões de coisas desse tipo, principalmente quando a gente está trabalhando com framework, aí a coisa ela muda muito de figura, tá?

**[02:36]** Então, a gente realizou essa refatoração e conseguiu basicamente atingir, ou principalmente trazer o ponto aqui para vocês de como que é possível você ir mexendo e trabalhando e acompanhando. Mas eu acho que uma das coisas que é interessante e que antigamente, eu sempre soube... Sempre que estudei muito sobre arquitetura, conceitos de abstração, a parte de instabilidade, acoplamentos aferentes e eferentes, todos esses tipos de coisas. O problema é o que eu faço com esse conhecimento? Com a IA agora as coisas ficaram mais simples. Agora as coisas ficaram mais úteis. Para pegar esses conceitos que antes eram bonitos, mas difíceis de praticar, para um conceito que agora a gente consegue ver isso de forma... tangível, tá?

**[03:29]** No próximo vídeo eu vou fazer minhas últimas considerações em relação a isso e como que você deve daqui pra frente trabalhar e dicas pra que você consiga aplicar isso no seu dia a dia.

---

← [Removendo Todos Os Itens da Zona de Perigo](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a19-removendo-todos-os-itens-da-zona-de-perigo.md) · [Considerações Finais](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a21-consideracoes-finais.md) →
