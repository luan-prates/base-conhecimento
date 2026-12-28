---
tipo: aula
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Como colocar projetos em produção?"
aula: 2
titulo: "Estratégias de deploy"
duracao: "03:38"
status: transcrita
conteudo_id: 1778
video_id: "14ac3a19-f7c7-405a-86c4-8590c5bb66e5"
temas: []
---

# Estratégias de deploy

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Como colocar projetos em produção?](da29-m06-como-colocar-projetos-em-producao.md)

← [Introdução ao deploy](../m06-como-colocar-projetos-em-producao/da29-m06-a01-introducao-ao-deploy.md) · [Como colocar o projeto em produção?](../m06-como-colocar-projetos-em-producao/da29-m06-a03-como-colocar-o-projeto-em-producao.md) →

Material: <https://drive.google.com/file/d/1H3sGGjNUM-ASXB7fCuibI9gUohxcEA54/view?usp=sharing>

## Transcrição

**[00:00]** Então, o que é o deploy? O que a gente quer fazer? Eu vim aqui para o tablet para a gente fazer um pequeno desenho para explicar esse conceito. Não é um conceito muito complexo, vocês já devem estar imaginando o que vai acontecer. Mas hoje, aqui está o projeto de vocês e ele roda dentro da própria máquina de vocês. Então, quando a gente coloca ele para rodar aqui no Python, por exemplo, ele está sendo executado aqui dentro. E, naturalmente, só nós conseguimos acessá-lo através desse IP. .0.1. Esse IP aqui é muito comumente acessível apenas da máquina que executa ele. Então, só nós, se digitássemos esse IP no nosso terminal, nós teríamos acesso ao nosso projeto. Se, ao longo do meu projeto, eu colocasse o debug igual a false, esse meu projeto, em tese, estaria em produção.

**[00:52]** Então, aqui eu já teria colocado ele para rodar e outras pessoas poderiam acessar. Que outras pessoas? Aqui a gente teria que pensar um pouco em quem que consegue ver a nossa máquina. Então, vão existir duas possibilidades. Uma possibilidade são pessoas que estão na nossa rede, ou seja, se eu coloco esse computador, esse projeto, para rodar dentro de alguma rede de outros computadores, todo mundo que está nessa rede ao procurar pelo meu IP na porta que eu especifiquei vai conseguir acessar o meu projeto. Então, é muito importante que, ao colocar um projeto em produção, vocês reflitam qual é o objetivo real. Por exemplo, vocês querem que o projeto seja apenas disponível dentro da intranet da empresa de vocês, ou da faculdade, por exemplo.

**[01:39]** Então, essa solução aqui já é suficiente. Basta colocar o projeto para rodar que todo mundo vai ter acesso aqui. Claro que é importante vocês perceberem que esse projeto precisa estar rodando. Eu preciso, de alguma forma, ter algum comando que mantenha ele de pé, com algum comando de Python ou algo do tipo. Mas o projeto, naturalmente, seria acessível por todo mundo. Eu também poderia vir aqui e abrir as portas de acesso à minha máquina, por exemplo, poderia abrir a porta 8050 dessa forma, e o mundo inteiro teria acesso a ele, naturalmente, só que as pessoas teriam que ter acesso ao IP na qual eu coloquei. Então, existem algumas estratégias para que a gente, daqui a pouco, troque o nosso IP para algum domínio fixo, mas eu acho que se a intenção de vocês é fazer com que o projeto seja acessível ao mundo, muito provavelmente vocês vão estar pensando que querem que o projeto seja escalável.

**[02:29]** Aqui, num ambiente pequeno, controlado, dentro de uma empresa, ou dentro da faculdade, ou mesmo projetos pessoais, a gente tem um número pequeno de pessoas que vai acessar esse projeto. Às vezes, vai se limitar a 100 pessoas, no máximo, daqui a pouco, 200 máquinas. Então, não é um grande problema a gente colocar dessa forma no Python. A melhor forma que a gente tem, quando a gente quer abrir para o mundo, ou seja, nesse espectro aqui, é, ao invés de utilizar a nossa máquina, a gente alugar algum outro computador, mais forte, que a gente costuma chamar de algum servidor na nuvem, tá? Esse é um termo que, eu não sei se vocês têm experiência, ou já ouviram falar desse termo, mas a gente poderia alugar um computador de alguém, que vai nos fornecer um serviço de manter o nosso projeto sempre ligado, e aqui, a gente pode dizer que a gente fez um deploy na nuvem, ou fez um deploy na cloud.

**[03:22]** Eu vou apresentar agora algumas soluções e algumas ideias para vocês, mas o conceito por trás de colocar em produção é esse. Primeiro, reflitam sobre qual objetivo que vocês querem, para depois decidir qual que é a melhor estratégia para cada um desses objetivos.

---

← [Introdução ao deploy](../m06-como-colocar-projetos-em-producao/da29-m06-a01-introducao-ao-deploy.md) · [Como colocar o projeto em produção?](../m06-como-colocar-projetos-em-producao/da29-m06-a03-como-colocar-o-projeto-em-producao.md) →
