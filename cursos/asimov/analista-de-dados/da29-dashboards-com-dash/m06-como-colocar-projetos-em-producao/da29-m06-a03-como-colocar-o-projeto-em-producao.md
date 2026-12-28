---
tipo: aula
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Como colocar projetos em produção?"
aula: 3
titulo: "Como colocar o projeto em produção?"
duracao: "03:56"
status: transcrita
conteudo_id: 1775
video_id: "319efa1d-5aac-4b08-be13-78aa7307f466"
temas: []
---

# Como colocar o projeto em produção?

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Como colocar projetos em produção?](da29-m06-como-colocar-projetos-em-producao.md)

← [Estratégias de deploy](../m06-como-colocar-projetos-em-producao/da29-m06-a02-estrategias-de-deploy.md) · [Alternativas de mercado para colocar projetos em produção](../m06-como-colocar-projetos-em-producao/da29-m06-a04-alternativas-de-mercado-para-colocar-projetos-em.md) →

Material: <https://drive.google.com/file/d/1H3sGGjNUM-ASXB7fCuibI9gUohxcEA54/view?usp=sharing>

## Transcrição

**[00:00]** Beleza, agora vocês já entenderam as estratégias por trás de cada cenário. Eu quero mostrar o cenário mais difícil, que é como a gente coloca esse projeto para rodar dentro de algum servidor hospedado para a gente, para que ele seja acessível pelo mundo de maneira escalável e estável. Então, o projeto que eu vou colocar em produção é esse aqui, que a gente desenvolveu. Ele é um projeto relativamente simples. Eu estou seguindo aqui, pessoal, um tutorial da biblioteca do Plotly, do Dash, que ele nos explica algumas estratégias possíveis e alguns conceitos que a gente tem que cuidar quando for colocar um projeto em produção. Ele recomenda a solução que eu vou apresentar aqui, que eu acho extremamente simples. Vocês vão ver o quão fácil é isso. Mas se vocês querem trabalhar com um projeto mais pesado, com alguma solução altamente customizável, daqui a pouco vocês perceberam que o que eu estou apresentando aqui não encaixa perfeitamente bem no ambiente, no cenário que vocês querem.

**[00:58]** Eu sugiro darem uma olhadinha nessas outras soluções que eu vou apresentar agora. Então, o que a gente deseja fazer caso a nossa solução seja muito complexa? A gente vai precisar alugar uma máquina. Existem alguns serviços de internet de cloud muito populares. A gente tem o Google Cloud Engine. Eu acho que o mais popular de todos, na verdade, é a AWS, a Amazon. E a gente também tem, hoje em dia, o Microsoft Azure. São três opções de mercados muito conhecidas e muito sólidas onde a gente pode alugar uma máquina. Só que depois que a gente alugou essa máquina, é necessário fazer toda a configuração, tanto do servidor quanto abrir as portas, cuidar de segurança. Vai ser necessário um conhecimento técnico mais avançado desse ponto de vista. E caso seja essa a opção de vocês, caso vocês percebam que o Heroku, que é o que eu vou apresentar aqui, não seja necessário, a dica que eu dou é sigam os conceitos de implementação para colocar em decoração projetos que usem o Flask.

**[01:59]** Flask é uma biblioteca do Python que funciona por detrás dos pâneis do Dash. O Dash utiliza o Flask para poder fazer o que ele faz, para poder manter as componentes. É o chamado back-end do nosso projeto em Dash. E ele usa o Flask, então é necessário que, na hora de colocar em produção, vocês também sigam a forma como o Flask recomenda. Então, na dúvida, colocam deployment flask na internet. O nome da biblioteca é flask, aqui. Flask deploy. Vocês vão encontrar esse link aqui, tem um tutorial de como colocar para rodar aqui, também tem no Heroku, no Google Cloud Engine, na AWS, ele tem algumas outras soluções aqui na própria Azure. Então, isso aqui é um pouquinho mais complexo, eu precisaria de muitas horas para explicar, eu acho que não convém, porque com o Heroku, que é o que eu vou apresentar para vocês, a gente já consegue muita coisa.

**[02:53]** Então, para vocês acessarem o Heroku, simplesmente digitem Heroku, H-E-R-U-K-U, e ele é um site que permite que a gente crie algumas aplicações. Eu vou fazer um logout, porque eu já fiz um login na plataforma. Ele permite que vocês coloquem para rodar diversos tipos de projetos, ele não se limita ao Python, aqui a gente pode fazer muita coisa. Então, eu vou entrar aqui na página inicial dele, eu entrei aqui digitando heroku.com barra platform, ele vai explicar o que é, mas ele ajuda vários serviços, várias aplicações diferentes, em diferentes linguagens de programação, a irem à produção muito mais facilmente, com muito menos esforço. Então, a gente não precisa configurar a máquina, não precisa abrir as portas, não precisa cuidar de segurança, ele tem uma forma muito fácil de a gente jogar os nossos projetos daqui para o servidor deles e ele disponibilizar para o mundo.

**[03:45]** Então, vocês vão perceber que o tutorial que eu vou seguir aqui, como eu vou ensinar vocês a colocar aquele projeto seguindo isso, é muito fácil. Então, vamos partir da próxima aula.

---

← [Estratégias de deploy](../m06-como-colocar-projetos-em-producao/da29-m06-a02-estrategias-de-deploy.md) · [Alternativas de mercado para colocar projetos em produção](../m06-como-colocar-projetos-em-producao/da29-m06-a04-alternativas-de-mercado-para-colocar-projetos-em.md) →
