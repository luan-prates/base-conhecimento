---
tipo: aula
curso: "Analista de Dados"
disciplina: "Seu Primeiro Dashboard com IA"
modulo: "Criando seu dashboard com IA"
aula: 3
titulo: "Utilizando os seus próprios dados"
duracao: "04:50"
status: transcrita
conteudo_id: 87299
video_id: "93d074db-59a1-4a65-9420-5d2b1b57e4f3"
temas: []
---

# Utilizando os seus próprios dados

[Analista de Dados](../../00-analista-de-dados.md) › [Seu Primeiro Dashboard com IA](../da02-seu-primeiro-dashboard-com-ia.md) › [Criando seu dashboard com IA](da02-m01-criando-seu-dashboard-com-ia.md)

← [Customizando o seu próprio dashboard com qualquer IA](../m01-criando-seu-dashboard-com-ia/da02-m01-a02-customizando-o-seu-proprio-dashboard-com-qualquer.md) · [O que é um dashboard (e por que é menos técnico do que você pensa)?](../m02-como-um-dashboard-funciona/da02-m02-a01-o-que-e-um-dashboard-e-por-que-e-menos-tecnico-do.md) →

Material: <https://drive.google.com/file/d/1wnk87dE-Buvqg5vAD4QK8BfnCWcKrrEm/view?usp=sharing>

## Transcrição

**[00:00]** Beleza, galera, até aqui a gente conseguiu fazer alguns dashboards usando dados que eu já tinha ali configurado, já tinha como exemplo para mostrar para vocês. Mas talvez o que vocês estejam se perguntando agora é de onde tirar os dados para fazer as próprias análises de vocês. Em primeiro lugar, como eu comentei antes, vocês precisam de dados que estejam em tabelas, podem ser planilhas, podem ser arquivos CSV, pode ser algum outro tipo de estrutura, mas elas precisam estar em uma tabela. E quando eu falo em tabela, de preferência eu estou falando de tabelas organizadas, tá? Como essa aqui que a gente estava trabalhando antes, vocês podem ver que cada uma das linhas aqui representam alguma coisa, no caso é uma campanha específica, e cada coluna representa atributos daquela coisa. Então, qual o nome da campanha? Essa coluna aqui. Qual o objetivo da campanha? Essa coluna aqui.

**[00:46]** Qual o valor investido? Impressões, cliques, compras, e assim por diante. Por que eu estou falando isso? Porque eu sei que existe bastante gente que gosta de customizar a planilha, botando várias tabelas ali dentro, subtabelas, ou talvez botando várias abas com uma referenciando a outra. E sendo sincero, as IA's até conseguem lidar com isso, só que quanto mais os dados de vocês já estiverem previamente estruturados, melhor elas vão conseguir entender e lidar com todas essas questões. E isso é um conceito que a gente vai abordar um pouquinho mais para frente aqui nessa trilha de dashboards, onde eu vou explicar para vocês qual a importância de a gente ter esses dados bem padronizados e bem limpos, organizados, por assim dizer. Ah, mas eu não tenho uma planilha com esses dados, não tem ninguém que criou, eu preciso tirar do zero, nosso sistema é diferente. Bom, a primeira coisa que vocês têm que fazer é checar se o sistema que vocês estão trabalhando tem a opção de exportar ou para um arquivo Excel ou para um arquivo CSV, porque hoje em dia muitos sistemas já vêm com essa opção embutida.

**[01:41]** Por exemplo, aqui eu estou em uma tabela do Notion, um site onde a gente consegue organizar várias informações, e que a gente usa na Zmove para organizar, por exemplo, a informação dos cursos que a gente tem na plataforma. Isso daqui é uma tabela bem extensa, mas aqui assim no canto, eu posso vir nesse três pontinhos, tem a opção aqui de exportar, e quando eu exporto eu já consigo exportar isso como CSV, então eu consigo baixar isso como um arquivo CSV, esse arquivo no formato de tabela, para o meu computador. E provavelmente 80%, 90% dos sistemas web que vocês usam hoje em dia tem uma opção parecida com essa aqui. Pode ser o gerenciador de anúncios da meta, por exemplo, tem um botãozinho lá no canto para exportar os dados no formato CSV. O próprio Google Sheets que a gente estava trabalhando aqui antes, só arquivo, baixar, tem como baixar no formato CSV. Pagarme e Conta Azul, por exemplo, são dois outros sistemas que dá para exportar dessa forma.

**[02:31]** Quem é prestador de serviços no iFood, no Mercado Livre, também consegue exportar. Hoje em dia, mesmo em aplicativos do banco, a gente consegue também exportar o nosso extrato em formato CSV, enfim, tem muitas opções para fazer isso. E em último caso, caso vocês não consigam fazer isso, eu recomendo fazer isso aqui, vou fazer um print screen aqui da tela, então vou selecionar essa parte aqui, por exemplo, de dados, vou copiar, vou voltar aqui para alguma das IAs, por exemplo, o Cloud, colei aqui a imagem e vou falar para ele, consegue gerar um arquivo CSV a partir dos dados da imagem? Vocês vão ver como isso funciona muito bem na prática, inclusive já gerei CSVs de dados completamente aleatórios, até mesmo conversas de WhatsApp, às vezes para pegar alguns dados a gente consegue fazer dessa forma aqui. Olha só, em poucos segundos aqui já gerou, já está aqui os dados, eu posso copiar, eu posso baixar isso como arquivo CSV, então a gente consegue sempre extrair os dados que a gente precisa dessa forma.

**[03:24]** E um último ponto para comentar, caso vocês tenham dados de informação pessoal, nome, e-mail, isso é sempre uma coisa interessante de a gente tirar antes de passar os dados para as IAs. Então, aqui é só uma pequena simulação que eu botei de nome e-mail, mas o que a gente precisaria fazer é selecionar as duas colunas aqui, excluir elas, então agora excluir aquela informação aqui, e agora eu baixaria aqueles dados, vou baixar aquele CSV e aí eu vou mandar para a IA. Por que eu estou fazendo isso? Porque todos esses dados que estão aqui assim, eu vou enviar para a IA e ela vai ter acesso para ler isso. Então, esse é outro ponto importante para vocês ficarem cientes, que usando esse método aqui pelo arquivo CSV a gente está sim enviando os nossos dados para as IAs, pelos termos de uso e governança de dados de boa parte delas, se vocês forem olhar, eles não usam esses dados para treino, porém é bom sempre ficar ciente disso, caso seja uma limitação da empresa específica ou dos processos específicos que vocês estão tocando.

**[04:14]** Feita essa ressalva, vocês têm agora uma pequena tarefa de casa para fazer antes da próxima aula. Vocês vão montar o próprio dashboard de vocês lá no Dash Builder, no processo que eu mostrei aqui nas aulas, com os dados de vocês, extraindo do sistema que fizer sentido para vocês, seja do trabalho ou da vida pessoal de vocês, e postar prints dos sistemas que vocês geraram aqui nos comentários ou nas nossas comunidades. E assim, vocês vão ter concluído o primeiro dashboard com IA de vocês. E nas próximas aulas eu vou me aprofundar um pouquinho mais sobre como esse dashboard funciona, para que vocês entendam tecnicamente o que está acontecendo aqui e como a gente consegue ir além. Então, até lá!

---

← [Customizando o seu próprio dashboard com qualquer IA](../m01-criando-seu-dashboard-com-ia/da02-m01-a02-customizando-o-seu-proprio-dashboard-com-qualquer.md) · [O que é um dashboard (e por que é menos técnico do que você pensa)?](../m02-como-um-dashboard-funciona/da02-m02-a01-o-que-e-um-dashboard-e-por-que-e-menos-tecnico-do.md) →
