---
tipo: aula
curso: "Analista de Dados"
disciplina: "Python para Usuários de Excel"
modulo: "Trabalhando com tabelas"
aula: 5
titulo: "Miniprojeto 01 – Visualizando dados em um Web App"
duracao: "10:01"
status: transcrita
conteudo_id: 1205
video_id: "073f035a-642b-469f-8979-4d6d88311555"
temas: []
---

# Miniprojeto 01 – Visualizando dados em um Web App

[Analista de Dados](../../00-analista-de-dados.md) › [Python para Usuários de Excel](../da35-python-para-usuarios-de-excel.md) › [Trabalhando com tabelas](da35-m01-trabalhando-com-tabelas.md)

← [Visualizando Tabelas](../m01-trabalhando-com-tabelas/da35-m01-a04-visualizando-tabelas.md) · [Quiz – Trabalhando com tabelas](../m01-trabalhando-com-tabelas/da35-m01-a06-quiz-trabalhando-com-tabelas.md) →

Material: <https://drive.google.com/file/d/1i3JCUGgg6AHPfKqqAEPEoT0aRP39kJ_x/view?usp=sharing>

## Transcrição

**[00:00]** Bem-vindos, pessoal, a nossa quinta aula do nosso curso. Nessa aula, a gente vai começar a construir aquele webapp que eu mostrei lá na nossa primeira aula. Então, a gente vai começar aplicando o que a gente já aprendeu aqui nessa aula, como ler arquivos de Excel e já como visualizá-los. Então, vamos lá direto. Agora é mão na massa. Atenção, pessoal. Como eu falei pra vocês, agora a gente vai começar a utilizar a segunda ferramenta que eu comentei, que é o streamlit. O streamlit é essa ferramenta que nos facilita a criação de webapps. Vocês vão ver como é fácil e simples criar uma webapp a partir do streamlit. Caso vocês não tenham instalado ainda, é só instalar a pip. Instalos, streamlit.

**[00:47]** Caso vocês já tenham instalado, porque esse streamlit também estava ali no nosso arquivo requirements, então vocês já estão prontos, ready to go. Como é que eu rodo? Quando eu tenho um arquivo que ele é criado para ser um webapp que vai rodar através do streamlit, eu não rodo ele simplesmente com Python e o nome do arquivo, eu rodo ele através do streamlit. Como é que eu faço isso? Vocês vão ver que esse é o arquivo aqui, que é o arquivo dessa aula, visualizando tabela. Ele está dentro dessa pasta projeto, tá? Então, eu estou aqui com um terminal. Vocês lembram como é que se abre um terminal no VSCode? Caso não lembrem, é só terminal aqui, new terminal. Ou puxar aqui embaixo, que tem um setinho.

**[01:34]** Beleza. Streamlit, projeto, eu dou o tab e o VSCode, na verdade aqui é o PowerShell que completa automaticamente para mim. Agora eu vou zerar, dá um tab e vai completar automaticamente para mim. Opa, desculpa, está faltando. É streamlit, run, run significa rodar em inglês, e daí sim o meu arquivo .py, caminho para esse meu arquivo. Vou rodar ele, e olha aqui, ele já abriu, meu localhost, meu webapp. Tem aqui o nosso primeiro webapp, o webapp construído, legal, não, não terminou, estou brincando. Isso aqui então é a casca do streamlit, quando você abre o streamlit ele é assim.

**[02:20]** Isso aqui já é um webapp, só que um webapp vazio, sem nada. Digamos que, mesma coisa quando eu abro uma planilha, tem uma planilha vazia, ela é uma planilha, só não tem dado nenhum. Então a gente vai começar agora a preencher, colocar dados no nosso webapp com streamlit. Primeira coisa, vamos importar o streamlit, import streamlit sst. Mesma coisa como pandas, o padrão é chamar ele como pd, no streamlit é st. Uma coisa mágica, inclusive isso aqui se chama magic no streamlit, é que quando eu escrevo qualquer coisa, só deixo aqui o escrito solto, qualquer coisa, eu salvei esse arquivo, eu dei o ctrl s aqui para salvar esse arquivo.

**[03:06]** E sempre que eu salvo, modifico o meu arquivo, ele me dá essa opção de rerun, eu posso tanto dar um f5 ou clicar no botão rerun, e olha ali, qualquer coisa, já tem algo escrito. Simplesmente ele reconhece qualquer string, qualquer valor que possa ser printado e já printa automaticamente no meu webapp. Isso é muito mágico, se chama magic. Mas eu prefiro sempre dar um st.write quando eu quero printar alguma coisa no meu webapp, para eu saber certinho, como programador eu prefiro assim, para saber certinho o que eu estou printando. E vocês vão ver que vai dar exatamente a mesma coisa. Essa é a primeira forma de printar algo em um dashboard de streamlit.

**[03:52]** Agora eu queria retornar, retomar algum conhecimento que a gente teve lá do nosso curso de lendo e escrevendo arquivos, não sei se vocês já fizeram ainda, se não fizeram, estão convidados a fazer, eu que também fui o instrutor desse curso, mas que é como a gente trabalha com caminhos, com Python. O que é caminhos? Eu estou com o meu arquivo, um arquivo aqui está dentro dessa pasta projetos, e meus datasets estão dentro dessa pasta datasets. Como é que eu chego e mostro para o Python? O Python quer abrir aquele arquivo que está lá na pasta datasets, vamos ver. Então eu pego o path, e daí no curso de lendo e escrevendo arquivos a gente aprendeu a fazer isso aqui, pasta atual, que é o path do file, vou printar essa pasta atual que eu escrevi, pasta atual, na verdade não vai ser a pasta atual, na verdade vai ser o arquivo atual, depois eu mostro para vocês um pouco mais.

**[05:26]** Salvei, vou lá para o meu dashboard, vou rodar, e olha, o arquivo atual, então ele mostra exatamente o caminho de onde está o arquivo que eu estou utilizando agora, que é o 01 visualizando a tabela .py. Então se eu quero a pasta atual agora, o que eu faço? Agora sim vai ser a pasta atual, vou trocar a tabela aqui, pasta atual, eu pego o pai desse caminho, parent, agora eu estou na pasta projeto, mas o meu dataset não está na pasta projeto, ele está na pasta datasets, então eu tenho que voltar mais um, porque eu tenho que estar nessa pasta aqui que o nome dela é material aula, parent, mais um pouco, rerun, agora estou no material aula, agora na verdade não vai mais para a pasta atual, o que é minha de interesse é a pasta datasets, data sets, aqui é o do barra, data sets, pasta datasets, vou botar aqui, show de bola, estou no material aula, data sets, caminho arquivo, caminho do meu arquivo, caminho vendas, eu vou pegar e a gente vai importar, o que a gente vai estar fazendo nessa aula?

**[06:53]** Eu quero simplesmente ver aqueles dados CSV no meu webapp, então o que a gente vai fazer? A gente vai fazer o load desses dados com as funções que a gente aprendeu, e depois mostrar eles no nosso webapp, fazer a visualização desse dado, então eu vou pegar a pasta datasets, e vou pegar o vendas, vou abrir como o .csv poderia abrir o .xlsx, a gente sabe fazer de ambas as formas, vamos pegar o devs vendas, agora vai ser pd.read, esqueci de importar o pandas, aqui é importante, pandas.spd, read, CSV, o caminho está aqui, caminho vendas, caminho da venda, rapaz, o .virus, o sets, lembra que a gente sempre coloca isso também, e agora eu vou pedir para o Streamlit mostrar esses dados, ele tem uma função específica para mostrar dados dataframe, e a gente vai utilizar ela agora, que é Streamlit, ast.dataframe, e olha, diferente do dataframe que a gente define, ele tem d e f minúsculos na Streamlit, atenção pessoal, e agora eu vou colocar o devs vendas, salvei, vou ir lá para minha aba, dar um rerun, caminho vendas, set.virus, décimo.virus, não sei o que estava errado,

**[08:44]** e está aqui a nossa tabela, a gente conseguiu ler toda a tabela, são 12 mil itens, e olha que a gente já, sério gente, isso aqui são 6 linhas, essas 6 linhas a gente tem um webapp, esse webapp aqui pode ser compartilhado por toda a empresa, então se a gente passar o caminho, dar um deploy nele, depois a gente mostra como é que, não nesse curso, mas a gente tem outros cursos para mostrar como se faz o deploy, cara, qualquer pessoa dentro da nossa empresa pode ter acesso a esses dados, simplesmente colocando lá no seu rl, abrindo seu browser, não precisa instalar nada no computador de ninguém, e olha essa mágica, então vocês veem que isso aqui é poderoso, acho que não tem como dizer que não, isso aqui é fácil, não pode me dizer que é difícil, não vou dizer que não dá trabalho nenhum, mas tem só 6 linhas aqui né gente, então olha o poder que a gente consegue ter sabendo um pouco de programação, sabendo os caminhos, sabendo quais ferramentas utilizar, e já construir uma aplicação que é algo, é legal já, é bonito, é agradável, já é compartilhável, isso é importante, mais pessoas podem utilizar, e é de vocês, feito por vocês, então espero que vocês tenham gostado e nos vemos na próxima aula.

**[10:00]** e others..

---

← [Visualizando Tabelas](../m01-trabalhando-com-tabelas/da35-m01-a04-visualizando-tabelas.md) · [Quiz – Trabalhando com tabelas](../m01-trabalhando-com-tabelas/da35-m01-a06-quiz-trabalhando-com-tabelas.md) →
