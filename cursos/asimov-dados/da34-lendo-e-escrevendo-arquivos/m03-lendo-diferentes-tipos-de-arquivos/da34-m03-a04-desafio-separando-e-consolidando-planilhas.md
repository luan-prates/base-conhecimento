---
tipo: aula
curso: "Analista de Dados"
disciplina: "Lendo e Escrevendo Arquivos"
modulo: "Lendo diferentes tipos de arquivos"
aula: 4
titulo: "DESAFIO – Separando e Consolidando Planilhas"
duracao: "10:43"
status: transcrita
conteudo_id: 1227
video_id: "d73040ff-29b8-4b38-95ab-e10a839e7d5b"
temas: []
---

# DESAFIO – Separando e Consolidando Planilhas

[Analista de Dados](../../00-analista-de-dados.md) › [Lendo e Escrevendo Arquivos](../da34-lendo-e-escrevendo-arquivos.md) › [Lendo diferentes tipos de arquivos](da34-m03-lendo-diferentes-tipos-de-arquivos.md)

← [Lendo e Escrevendo Planilhas](../m03-lendo-diferentes-tipos-de-arquivos/da34-m03-a03-lendo-e-escrevendo-planilhas.md) · [Lendo e Escrevendo Json](../m03-lendo-diferentes-tipos-de-arquivos/da34-m03-a05-lendo-e-escrevendo-json.md) →

Material: <https://drive.google.com/file/d/1QCGhG2lBlWlHTtpLn3w_qhp5nNmO6arc/view?usp=sharing>

## Transcrição

**[00:00]** Então pessoal, vamos a mais uma aula do nosso curso, essa aula será um desafio, um desafio bem rápido e fácil de solucionar, espero que vocês consigam. E eu vou mostrar aqui rapidinho o que a gente vai fazer nesse desafio. Vão ser duas funções que a gente vai criar nesse nosso desafio, uma função para separar planilhas. Então a gente viu que aquela nossa planilha de clientes, deixa eu abrir de novo aqui. Nossa planilha de clientes tem diversas abas diferentes, cada uma referente a um estado diferente. O que a gente quer fazer? A gente quer separar em diversas planilhas, a gente quer uma planilha para o Rio Grande do Sul, uma para Santa Catarina, uma para Paraná e uma para São Paulo.

**[00:48]** E a gente quer isso porque, digamos, a gente tem uma equipe de São Paulo e a gente não quer que a equipe de São Paulo tenha acesso aos clientes do Rio Grande do Sul, Santa Catarina e Paraná. Então a gente quer mandar para eles diretamente aquela planilha individual dos clientes de São Paulo. Por isso para nós é importante separar todas as abas das planilhas, mas para o gestor global ele quer ver todas as planilhas consolidadas, por isso que a gente tem essa planilha consolidada. Então como é que a gente separa em planilhas diferentes? Não vou mostrar a solução, mas é o que esta função faz. Então quando eu rodo esse separando planilhas, eu pedi para ele separar essas planilhas que estão no caminho planilha e ela vai colocar aqui planilhas separadas.

**[01:34]** E olha, ele gerou uma planilha para Paraná, uma para Rio Grande do Sul, uma para Santa Catarina e uma para São Paulo. Se a gente for ver, vou abrir a planilha de Rio Grande do Sul, por exemplo, está aqui, só os clientes do Rio Grande do Sul, só tem a parte do Rio Grande do Sul. E eu quero também que a gente crie uma função que consolida de novo esses arquivos. Então aqui, pegue essas planilhas que estão separadas, que estão aqui na pasta de separadas, e unifique eles de novo e coloque nessa planilha consolidada. Vejam que é outra planilha, não é mais um dos clientes, vou até apagar ela para vocês verem ela rodando. Então vou rodar, viu, gerou essa nova planilha, vamos entrar aqui para ver o resultado dessa planilha.

**[02:26]** Planilha consolidada, clientes, entrei, voltou a consolidar para Paraná, Rio Grande do Sul, Santa Catarina e São Paulo. Perfeito, é isso que a gente quer fazer nesse desafio, espero que vocês tentem esse desafio a realizar. E claro, se não conseguirem, agora, daqui a pouquinho, a gente já vai resolver esse desafio, então podem continuar ligados. Vamos resolver então o nosso desafio pessoal. Primeira coisa, já estou aqui com os nossos imports, testlib e pandas, pasta atual, ele sempre começa assim. Perfeito, estamos com a nossa pasta atual.

**[03:14]** Agora eu quero retornar, receber todas as abas, agora eu quero ler todas as abas de uma planilha específica. A gente já tratou um pouco de como ler abas específicas, mas tem um truque aqui que eu não comentei para vocês, e é por isso também que isso é um desafio, a gente pode ler de uma só vez todas as abas de uma planilha da seguinte forma. Onde está a nossa planilha? Ela está em planilhas-clientes.xadsx E olha o que acontece quando eu leio dessa forma, talvez vocês nem consigam entender direito o resultado.

**[04:14]** Ah, claro, com o shipname igual a num, isso que é importante. Quando a gente coloca num ele já retorna automaticamente todas as abas, e esse foi o meu acerto que eu não tinha comentado com vocês. Então ele retorna um dicionário, aqui desse dicionário é o nome da aba, e dentro do dicionário tem a aba, ou os valores que estão naquela tabela. NRS, Santa Catarina, Paraná, São Paulo. Então esse é um truquezinho que eu não tinha falado para vocês, mas é importante para resolver o nosso desafio. Agora vamos escrever, eu estou trabalhando com o dicionário, então eu vou iterar nesse dicionário.

**[05:06]** Então, nome da aba, vírgula, tabela, num. Coloquei o dict aqui para nos lembrar que agora não é mais um dataframe, isso, e sim um dicionário. Então a gente pode iterar o dicionário com o .items, tabela, .to, excel. Passa atual, a gente vai salvar em planilhas, planilhas separadas, e o nome vai ser o nome da aba.

**[06:00]** Com um detalhe, é claro, a gente tem que colocar a extensão desse arquivo. A gente não colocou aqui, então a gente vai colocar a extensão do arquivo. A gente não quer aqueles index que ficam feios, então a gente coloca index="false". Vou apagar aqui essas planilhas que a gente tinha separado, e vamos ver se vai funcionar o nosso arquivo, nosso script.

**[06:52]** Vamos rodar, e está aqui, já criou. Bem fácil, bem simples, vamos ver se ele criou certinho. Estamos em planilhas separadas, Paraná, por exemplo, está aqui, Paraná. Certo? Então agora como é que a gente faz o serviço oposto, vamos criar essa consolidada. A gente vai pegar esses quatro e vamos transformar em uma planilha consolidada. Primeira coisa, você lembra que a gente tem que criar aquele objeto escrita, o Excel Writer, para conseguir escrever diversas abas utilizando o pandas.

**[07:43]** Então a gente vai ir no Excel Writer, vamos no pasto atual, barra planilhas, barra planilha consolidada. Vamos chamar de clientes.x.x, que é o nome original, s.x.x consolidada, por exemplo. Tem um erro aqui, é pasta atual ou não, pasta, e vamos lá. Agora a gente tem que saber quais planilhas tem aqui dentro, como é que a gente descobre isso.

**[08:33]** Isso aí foi nas aulas anteriores. Por arquivo em path, vamos pegar essa pasta atual, vamos pegar planilhas, vamos pegar planilhas separadas. .glob, vocês lembram disso né? E agora a gente vai criar só os arquivos, caso tivessem outros arquivos, a gente quer só os arquivos .xlsx. Beleza, agora já tem ele, então a gente vai ler um, tabela, glob pd.read, excel, e a gente vai ler esse arquivo.

**[09:28]** E depois a gente vai salvar esse arquivo, tabela.excel, vamos salvar no consolidada, que é o nosso objeto de escrita que está aberto. Qual é que é o nome do sheet name? Arquivo.steam, a gente aprendeu isso aqui também antes. E vamos colocar de novo o índex igual ao falso. Já está sendo um arquivo aqui. Vamos rodar. Está aqui, a linha consolidada. Vamos ver se ficou certinho. A linha consolidada.

**[10:18]** Vamos abrir. Está aqui, Paraná, Jansu, Santa Catarina, Recife. E é isso pessoal. Bem simples o nosso desafio de hoje. Espero que vocês tenham gostado. Espero que estejam conseguindo ver a utilidade do que a gente está aprendendo aqui. Caso contrário, também podem deixar os nossos comentários, sugestões, feedbacks, melhorias, se estão gostando, por favor, vão nos avisando. Muito obrigado.

---

← [Lendo e Escrevendo Planilhas](../m03-lendo-diferentes-tipos-de-arquivos/da34-m03-a03-lendo-e-escrevendo-planilhas.md) · [Lendo e Escrevendo Json](../m03-lendo-diferentes-tipos-de-arquivos/da34-m03-a05-lendo-e-escrevendo-json.md) →
