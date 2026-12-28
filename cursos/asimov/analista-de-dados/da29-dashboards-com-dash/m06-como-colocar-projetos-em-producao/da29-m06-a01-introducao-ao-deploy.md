---
tipo: aula
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Como colocar projetos em produção?"
aula: 1
titulo: "Introdução ao deploy"
duracao: "02:14"
status: transcrita
conteudo_id: 1783
video_id: "90d7cd68-8b2c-47ed-b8b7-9af1d8b5e4b6"
temas: []
---

# Introdução ao deploy

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Como colocar projetos em produção?](da29-m06-como-colocar-projetos-em-producao.md)

← [Quiz – 2](../m05-layouts-profissionais-com-dbc/da29-m05-a11-quiz-2.md) · [Estratégias de deploy](../m06-como-colocar-projetos-em-producao/da29-m06-a02-estrategias-de-deploy.md) →

Material: <https://drive.google.com/file/d/1H3sGGjNUM-ASXB7fCuibI9gUohxcEA54/view?usp=sharing>

## Transcrição

**[00:00]** Se vocês chegaram até aqui, já entenderam os principais conceitos de Python em pandas, aprenderam como criar gráficos e iterativos no Plotly e utilizar o Dash para criar um dashboard bem legal, utilizando tudo isso, e aí estilizar e deixar esse dashboard bonito com o Dash Core Components. E aí a gente chega em projetos com essa cara. Em tese, esse projeto está pronto, ele já está rodando, outras pessoas conseguiriam acessar isso aqui, a gente está bem feliz com o desempenho. E agora a pergunta que fica é, o que a gente faz a partir daqui? Qual é a melhor forma de a gente tornar esse projeto disponível para a nossa equipe ou para o mundo? Qual a melhor estratégia? E o que a gente faz nesse momento? Então, nosso objetivo agora vai ser colocar nosso projeto em produção. Colocar o projeto em produção é o termo que a gente vai utilizar para quando a gente quer que o aplicativo seja disponível para o mundo de maneira estável.

**[00:51]** Todos os aplicativos que a gente consome de alguma forma, seja no celular ou no computador, eles estão em produção. A gente não está acessando a versão deles de teste. E se a gente voltar aqui no nosso projeto, reparem que aqui embaixo a gente tem uma variável que a gente está dizendo que ele está no modo de teste. Então, existe uma diferença, dois termos que são muito comuns, que é o termo de projeto em debug, ou em desenvolvimento, e projeto em produção, ou em deploy. Isso aqui vai ser bem comum de vocês utilizarem, e basicamente é isso. Debug a gente está depurando, nosso projeto está encontrando erros, ainda não está 100% fiel. E deploy é quando a gente disse, ok, eu quero desenvolver e colocar esse projeto para o mundo. Então, o nosso servidor, quando a gente coloca debug aqui, ele até mostra um campinho aqui embaixo com algumas opções, alguns erros, ele vai nos ajudando a encontrar problemas.

**[01:37]** Se eu atualizar as coisas aqui em tempo real, ele já atualiza também. Só que quando ele está em modo de debug, especificamente o Plotly, ele é lento. Ele não é tão eficiente quanto ele deveria ser quando a gente vai disponibilizar para daqui a pouco 500, 1000, 5000 pessoas, por exemplo, acessando esse site. Esse aplicativo que a gente fez. Então, o objetivo aqui é a gente entender as melhores estratégias para colocar isso aqui para rodar. Eu vou apresentar um pouquinho para vocês da ideia por trás disso ao longo desse módulo. Eu vou colocar esse projeto aqui em produção em vocês, vão conseguir acessar aí da casa de vocês e colocar os projetos de vocês também na nuvem.

---

← [Quiz – 2](../m05-layouts-profissionais-com-dbc/da29-m05-a11-quiz-2.md) · [Estratégias de deploy](../m06-como-colocar-projetos-em-producao/da29-m06-a02-estrategias-de-deploy.md) →
