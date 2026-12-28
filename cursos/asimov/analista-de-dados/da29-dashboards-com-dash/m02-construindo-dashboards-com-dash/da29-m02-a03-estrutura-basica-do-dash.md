---
tipo: aula
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Construindo dashboards com Dash"
aula: 3
titulo: "Estrutura básica do Dash"
duracao: "04:02"
status: transcrita
conteudo_id: 1913
video_id: "7b965396-1634-4108-a522-c584d1d28992"
temas: []
---

# Estrutura básica do Dash

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Construindo dashboards com Dash](da29-m02-construindo-dashboards-com-dash.md)

← [Instalação Dash](../m02-construindo-dashboards-com-dash/da29-m02-a02-instalacao-dash.md) · [Layout 1](../m02-construindo-dashboards-com-dash/da29-m02-a04-layout-1.md) →

Material: <https://drive.google.com/file/d/1H3sGGjNUM-ASXB7fCuibI9gUohxcEA54/view?usp=sharing>

## Transcrição

**[00:00]** Nesse vídeo, eu vou explicar para vocês como é que funciona a estrutura básica de qualquer projeto que a gente for desenvolver com Dash. Então, eu vou começar aqui olhando um projeto bem simples que eu desenvolvo depois, ao longo desse curso, que é um dashboard para analisar dados de um determinado hospital, quantidade de pacientes que tinham determinado horário em cada um dos setores do hospital, a pontuação que essas pessoas tinham. Então, todo projeto em Dash vai ter dois grandes elementos. Ele vai ter a parte de layout, onde a gente vai especificar todos os componentes que a gente quer utilizar, onde eles vão se localizar, estilos dele, a parte visual do projeto. E é muito padrão, dentro do Dash, que a gente tem embaixo do nosso código toda a funcionalidade dele.

**[00:47]** Então, nesse caso aqui, a gente tem uma série de componentes que eu vou mostrar para vocês, como a gente pode buscar e pesquisar pela base deles, mas eu vou mostrar os básicos. Então, eu tenho aqui alguns componentes de texto, eu tenho alguns componentes de seleção, que são as chamadas drop-down menu. Então, eu tenho algumas dessas caixinhas que a gente tem que inserir. Eu tenho um drop-down múltiplo, eu tenho alguns botões, aqui eu tenho alguns gráficos, aqui uns outros gráficos que usam a biblioteca Platini. Então, tudo isso aqui vai fazer parte do nosso layout. E esses botões e essas funcionalidades, quando a gente interage com elas, existem códigos em Python que vão reprocessar os dados e vão sugerir e mandar atualizações para esse layout. Então, eu vou vir aqui para o tablet agora para mostrar um pouquinho de como essa estrutura vai funcionar e qual que é a lógica que eu vou utilizar ao longo das próximas aulas.

**[01:36]** Então, eu tenho aqui um desenho bem simples, onde eu vou... Então, aqui eu fiz um esquema bem simples, porque o projeto em si é simples, o Dash é simples. Então, eu tenho a estrutura padrão de projetos em Dash. Em geral, é muito comum a gente colocar todo o nosso projeto dentro de um único arquivo. Eu ensino em outros vídeos como a gente faz para poder segmentar e quebrar o projeto em múltiplas etapas, mas vocês vão ver que grande parte dos projetos o pessoal costuma colocar tudo dentro de um arquivo que eles chamam de app.py, mas vocês podem colocar o nome que vocês quiserem. Em cima, vai ser muito comum a gente fazer todos os importes de bibliotecas de Python e das bibliotecas de Dash, que a gente se interessar. Sempre a gente vai ter que instanciar o nosso aplicativo Dash com app. Então, vou ter que utilizar aqui dash.dash, vou fazer a instância para dizer que eu estou criando um aplicativo Dash.

**[02:25]** E aqui embaixo, eu vou acessar esse app e vou dizer app.layout. E aqui eu vou passar tudo que o layout do meu projeto vai ter. Então, todo esse layout que eu estou vendo aqui em tela com vocês, ele estaria disponível dentro de um app.layout. E aqui embaixo, a gente vai ter o que a gente chama de callbacks, que são essas funçõezinhas que fazem o nosso projeto ter vida. Então, esse curso vai ser dividido em duas partes. Primeira parte, eu vou mostrar para vocês como é que a gente faz para especificar os layouts. Segunda parte, a gente vai falar sobre os callbacks. E, claro, depois eu vou mostrar um exemplo de alguns projetos sendo desenvolvidos com Dash, como é que eu faria para pensar e refletir sobre eles, para servir de exemplo para vocês. Mas a estrutura básica é bem essa. No fim, a gente chama um app.runServe, que vai rodar o nosso projeto.

**[03:11]** Então, depois que a gente tem esse código pronto, simplesmente a gente abriria um terminal de comando, digitaria python3app. O Python faria com que o nosso projeto seria rodado dentro de um servidor, que a gente pode acessar pelo nosso navegador através de uma porta qualquer. Nesse caso aqui, eu acredito que seja 8080, a porta padrão. E esse projeto aqui, se vocês quiserem colocar na nuvem para outras pessoas acessarem em outros lugares do mundo, o procedimento é o mesmo. A única diferença é que, se vocês rodarem do computador de vocês, esse servidor vai ser hosteado no computador de vocês. E para colocar em produção, vocês vão ter que colocar em algum servidor da nuvem que não seja o PC físico de vocês. Mas o projeto vai estar disponível no navegador se vocês acessarem o IP e a porta adequada. Então, essa é a estrutura básica do Dash. Ela é bem simples.

**[03:59]** Vamos para a próxima aula agora ver isso em ação.

---

← [Instalação Dash](../m02-construindo-dashboards-com-dash/da29-m02-a02-instalacao-dash.md) · [Layout 1](../m02-construindo-dashboards-com-dash/da29-m02-a04-layout-1.md) →
