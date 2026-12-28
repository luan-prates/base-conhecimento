---
tipo: aula
curso: "Analista de Dados"
disciplina: "SalesApp – WebApp para controle e análise de vendas (projeto)"
modulo: "Criando a estrutura"
aula: 2
titulo: "Criando a home e páginas em branco"
duracao: "08:30"
status: transcrita
conteudo_id: 1174
video_id: "a004958c-3f10-406a-b162-a4b896ac37bf"
temas: []
---

# Criando a home e páginas em branco

[Analista de Dados](../../00-analista-de-dados.md) › [SalesApp – WebApp para controle e análise de vendas (projeto)](../da33-salesapp-webapp-para-controle-e-analise-de.md) › [Criando a estrutura](da33-m01-criando-a-estrutura.md)

← [Apresentação do projeto – SalesApp](../m01-criando-a-estrutura/da33-m01-a01-apresentacao-do-projeto-salesapp.md) · [Importando tabelas em todas as páginas](../m01-criando-a-estrutura/da33-m01-a03-importando-tabelas-em-todas-as-paginas.md) →

Material: <https://drive.google.com/file/d/1LtHcj2RX-2zufvqalXU7GJ1fRzN_iUqA/view?usp=sharing>

## Transcrição

**[00:00]** Então, pessoal, vamos lá, mão na massa, já começar a construir o nosso projeto. Primeira coisa que a gente vai fazer é a construção da nossa página home, como essa aqui. Então, a primeira coisa que eu vou criar é simplesmente um script Python com o nome home e abrir ele com o streamlit, tá? Eu aqui vou criar na pasta C ou ZEP. Aqui tem todo o material do curso Python para usuários de Excel. Caso você esteja fazendo só o projeto, também a gente tem o material só com o conteúdo do projeto. Então, você não precisa se preocupar com todo o resto do conteúdo aqui. Então, vamos criar um home.py. Então, você já deve saber agora como é que se roda o streamlit, run, a gente vai ser em sales app e home.

**[00:46]** Estou sempre dando o tab para fazer o autocomplete. Beleza, temos aqui o streamlit zerado. Vamos voltar aqui. A primeira coisa que a gente quer é, vamos adicionar esse título, bem-vindo ao analisador de vendas, tá? Como é que a gente faz isso em streamlit? Primeira coisa, obviamente, temos que importar o streamlit, né? Então, a gente importa sempre o streamlit, st. Beleza, vamos dar um st.markdown, em geral a gente costuma nos nossos cursos escrever sempre com o markdown, apesar de ter outras formas de escrever com o streamlit. Bem-vindo ao analisador de vendas.

**[01:31]** Perfeito. Vamos ver. Run. Aqui a gente tem um divider, já sabe como é que se coloca isso também, st.divider. Perfeito. E agora vou simplesmente copiar esse texto aqui, fica mais fácil. Mas a gente diz aqui que o projeto foi desenvolvido, com o projeto final do Python para o usuário de Excel, etc, etc, etc. Vamos só copiar esse texto. Também com o markdown, st.markdown. Para facilitar aqui, vou escrever tudo assim. Então, esse projeto foi desenvolvido com o projeto final. Vou colocar aqui mais linhas para ficar melhor.

**[02:17]** Sucurse, Python para o usuário de Excel. Aqui eu vou colocar em negrito, para colocar em negrito e markdown. 3 asterescos no início e no final. Aqui para dar uma estilizada, colocar como itens. Então, a gente coloca itens. Beleza. Vamos ver se a gente já está parecido. Legal. Aqui tem a estilização do próprio arquivo. Então, vamos colocar aqui. Então, aqui, né, eu vou colocar aqui. Olha só. Vamos ver se a gente já está parecido. Legal. Aqui tem mais a estilização dos nomes das bibliotecas. Panda, Plot, Distribute. Vamos colocar isso e vamos colocar os links aqui. Tanto para contato, Arroba Desenvolved Academy, quanto para a comunidade. Ah, não, na verdade o contato é automático, só o da comunidade.

**[03:04]** Vamos colocar. Vamos adicionar as marcações. Se faz assim, markdown. É a crase. E aqui, na comunidade, vou colocar um pontinho aqui, né, para adicionar um link. Em markdown, se faz assim, você coloca essas chaves. Sempre esqueço o nome. E depois a gente coloca o link. Vou colocar o link para a nossa comunidade. Caso vocês não conhecem a nossa comunidade ainda, então está aqui o link, já podem entrar lá e entrar na nossa comunidade. Mais de 3 mil visitantes. 2 mil, não sei. Esse número está sempre crescendo, né? Mas muita gente lá interessada por programação, também está se desenvolvendo os conteúdos.

**[03:50]** Então é uma comunidade para vocês aproveitarem os alunos da Asimov. Olha como é que ficou. Show de bola. Acho que é isso. Já conseguimos o mesmo resultado. E agora a gente tem que adicionar a nossa barra lateral. Primeiro vamos adicionar esse desenvolvido por Asimov Academy e tem o link, se vocês podem ver, ele abre outra guia, Asimov.academy. Então vamos fazer isto. A gente vai adicionar. Vamos fazer no início aqui a sidebar. st.sidebar para adicionar algo na sidebar. Você já deve saber. .markdown também. O mesmo elemento que a gente estava utilizando anteriormente. E agora eu vou colocar um desenvolvido por e o link eu já mostrei para vocês como é que se faz.

**[04:40]** Asimov e bom, não posso errar o nome da empresa. Academy. Vou pegar aqui já o código HTTP. Perfeito, gente. Vamos lá. Está aqui. Agora vocês podem ver que a gente já tem todas as páginas aqui no nosso webapp final. Então nessa primeira aula eu já vou adicionar essas páginas, só que essas páginas já zeradas. Então só a casca delas. Depois a gente vai preenchendo o conteúdo no decorrer das próximas aulas. Como é que a gente adiciona novas páginas no Streamlit? Caso vocês não saibam, vocês vão ver também como fácil é. Streamlit foi muito bem pensado durante o desenvolvimento dele de forma que fosse fácil para o usuário criar mais coisas, criar páginas e criar conteúdo para ele.

**[05:32]** Para criar novas páginas, a gente primeiro tem que ter a nossa home e ao lado da nossa home a gente cria uma nova pasta chamada Pages. Páginas em inglês. E depois a gente vai começar a adicionar as nossas páginas. Então eu vou criar um novo arquivo. VisãoGeral.py E olha aqui, só criei aqui. O que já acontece aqui no meu Streamlit? Já criou, já colocou a página home e já colocou a visão geral. Obviamente ela está sem nada. Então eu já vou criar todas as nossas páginas. Visualização São Dinâmica .py Novo arquivo Tabelas.py Novo arquivo Adição Não sei porque estou colocando alguns e outros eu não coloco.

**[06:34]** Remoção de acho que é linhas que está lá de vendas .py Colocar aqui visão geral com acento para ficar bonito. VisãoGeral Visualização Dinâmica Corrigimos. Visualização Dinâmica Perfeito. Está aqui já as nossas páginas. Como é que a gente faz para ordenar da forma que a gente tem no nosso dashboard objetivo?

**[07:20]** Começa com visão geral, depois visualização dinâmica, depois tabelas, depois adição e remoção de vendas. É muito fácil também fazer isso. Neste stream basta colocar uma numeração. Então, adição e remoção de vendas é o quarto, então a gente coloca 04 por exemplo. Primeiro a visão geral, então a gente coloca 01 como sendo visão geral. Depois é vamos ver, visualização dinâmica. Esse é o 02 Esse é o 03 Agora sim. E já podemos ver que já está ordenado e o streamer sabe que quando eu coloco 01, 02, 03, eu não quero mostrar aquilo, eu só quero utilizar aquilo para ordenar as minhas páginas na ordem que para mim faz sentido. Então pessoal, nessa aula é isso, a gente já criou a clássica agora só basta colocar o recheio nela. Claro que o recheio está mais importante, mas nas próximas aulas a gente vai fazer isso. Muito obrigado e nos vemos na próxima.

---

← [Apresentação do projeto – SalesApp](../m01-criando-a-estrutura/da33-m01-a01-apresentacao-do-projeto-salesapp.md) · [Importando tabelas em todas as páginas](../m01-criando-a-estrutura/da33-m01-a03-importando-tabelas-em-todas-as-paginas.md) →
