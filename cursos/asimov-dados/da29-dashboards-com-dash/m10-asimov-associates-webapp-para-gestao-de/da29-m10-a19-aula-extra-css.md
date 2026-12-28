---
tipo: aula
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Asimov Associates – WebApp para gestão de escritório de advocacia"
aula: 19
titulo: "Aula Extra CSS"
duracao: "03:50"
status: transcrita
conteudo_id: 1607
video_id: "1fffd422-5d69-4e5d-9aa5-aec976ee5d85"
temas: []
---

# Aula Extra CSS

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Asimov Associates – WebApp para gestão de escritório de advocacia](da29-m10-asimov-associates-webapp-para-gestao-de.md)

← [Quiz – 4](../m10-asimov-associates-webapp-para-gestao-de/da29-m10-a18-quiz-4.md) · [Teste Final](../m11-teste-final/da29-m11-a01-teste-final.md) →

Material: <https://drive.google.com/file/d/1H3sGGjNUM-ASXB7fCuibI9gUohxcEA54/view?usp=sharing>

## Transcrição

**[00:00]** Então pessoal, voltando aqui para nossa aula complementar, nessa aula a gente vai para o arquivo CSS eu vou mostrar para vocês algumas das edições, que vai ser interessante vocês fazerem. Vamos sem mais delongas, para não enrolar muito, afinal essa aula já é complementar. Não sei, muita gente não deve nem aguentar mais ver minha cara aqui. Mas a primeira coisa que a gente vai fazer, a gente vai mudar as cores, aqui no arquivo CSS que está dentro do Assets A gente vai mudar as cores do nosso navPills, o navPills são essas pílulas de navegação aqui, que estão na nossa esquerda. Então o que a gente vai fazer? Como a gente vai ter um somar em amarelo, a gente quer que as letras estejam em preto. Então, vindo aqui para o código, esse é o código que vocês tem que botar para as navPills, ou seja, .navPills, ou seja, para a classe navPills Quando elas estiverem ativas, e a gente instanciou lá na sede de barca, elas estão sempre ativas, o background vai ser amarelo e a cor vai ser preta.

**[00:54]** Eu não botei um preto absoluto, eu botei meio que um cinzinha, mas tendendo ao preto. Mas então editando elas já ficou assim, esse é o nosso processo que a gente está fazendo agora, esse é o original. A princípio é isso, então, tendo editado essas cores, tudo continua funcional, é só uma questão de estilo. Outra coisa que a gente vai fazer também no CSS é o hover do card, uma animação para o hover do card. Então, eu vou copiar o código aqui e vou explicar para vocês com um pouquinho mais de calma. Então, a gente vai vir aqui para baixo e essa é a nossa animação. A gente não tem aula de CSS aqui, então isso daqui é super complementar, mas eu vou explicar bem por cima para vocês. Arroba keyframes, isso daqui vai ser um código para a gente poder fazer uma animação de um ponto a outro ponto.

**[01:44]** Então, eu vou chamar essa animação de border in, ou seja, quando a borda entra. Então, a gente vai de uma borda de 3 pixels sólida e transparente para uma borda de 3 pixels sólida e amarela. Por que a gente teve que dizer que antes a borda era transparente? Porque se ela não fosse, ele ia criar a borda no meio da animação e ele ia meio que dilatar o nosso card. E o border out é o nome da segunda função, que é quando a gente tira o mouse. Então, quando eu tiro o mouse, eu não quero que o amarelo suma automaticamente, eu quero que ele tenha uma leve transição da borda de 3 pixels sólida e amarela para a borda de 3 pixels sólida e transparente. Então, aqui a gente criou essas funções. Espera aí, deixa eu identificar corretamente aqui para vocês.

**[02:31]** Aqui a gente criou essas funções. O que a gente quer? A gente quer atribuir essas duas funções de keyframes para a nossa classe de card padrão, que é a nossa classe aqui embaixo. Então, vou identificar eles corretamente. Então, aqui o que a gente tem? No card padrão, quando ele estiver normal, a gente vai ter um border out de 1 segundo, ou seja, durante 1 segundo aquele amarelo vai sumir do cartão. E o animation fill mode é forward, ou seja, forward significa que ele vai na direção que a animação é suposta ir. Existe o backwards, existem outras opções, mas só foquem no que a gente vai usar aqui. E quando a classe de card padrão estiver sobre hover, ou seja, quando o mouse estiver em cima do card, a gente vai usar a animação de border in por 0.5 segundos, ou seja, a entrada tem o dobro da velocidade da saída e o animation fill mode é forward também.

**[03:23]** Então, a gente vai vir aqui e o nosso projeto já está atualizado. Quando a gente passa o mouse em cima dos nossos projetos, a gente tem aqui a nossa animação. Então, pessoal, a princípio é isso, está concluído o nosso projeto. Eu só fiz essa aula a mais para adicionar o CSS, que dá um estilo interessante para o nosso projeto a gente ter esse CSS adicionado. E é isso, espero que vocês tenham gostado. Até o próximo projeto, até uma próxima aula e bons estudos para todo mundo. Valeu!

---

← [Quiz – 4](../m10-asimov-associates-webapp-para-gestao-de/da29-m10-a18-quiz-4.md) · [Teste Final](../m11-teste-final/da29-m11-a01-teste-final.md) →
