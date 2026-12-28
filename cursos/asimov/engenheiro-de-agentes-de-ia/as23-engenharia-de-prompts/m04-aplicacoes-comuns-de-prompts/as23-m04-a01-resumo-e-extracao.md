---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Engenharia de Prompts"
modulo: "Aplicações comuns de prompts"
aula: 1
titulo: "Resumo e Extração"
duracao: "07:53"
status: transcrita
conteudo_id: 795
video_id: "f013666b-43bf-4da3-a3cc-3c8bc1706f08"
temas: []
---

# Resumo e Extração

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Engenharia de Prompts](../as23-engenharia-de-prompts.md) › [Aplicações comuns de prompts](as23-m04-aplicacoes-comuns-de-prompts.md)

← [Encadeamento (Chaining)](../m03-dando-tempo-para-o-modelo-pensar/as23-m03-a03-encadeamento-chaining.md) · [Inferência e Análise de Sentimento](../m04-aplicacoes-comuns-de-prompts/as23-m04-a02-inferencia-e-analise-de-sentimento.md) →

Material: <https://drive.google.com/drive/folders/1X_Lhn_Cbojzc2J4zeHX6f4c_QyJZEzm9?usp=sharing>

## Transcrição

**[00:00]** Bem-vindos a mais uma aula aqui do nosso curso de Prompting. Agora você já tem o ferramental básico necessário para escrever um bom prompt. Você sabe os dois princípios, clareza e especificidade, e mais dar o tempo a pensar para o modelo. Isso é o que vocês precisam, tá? Vocês precisam conhecer essas técnicas, mas principalmente saber que esses princípios estão por trás de qualquer técnica que a gente ensinar e que a gente vai ensinar no futuro aqui nesse curso. Agora que você sabe então essas técnicas, a gente vai fazer umas pequenas aplicações. Essas aplicações podem parecer até um pouco óbvias, um pouco já conhecidas para vocês, caso você já tenha utilizado modelos de linguagem. Mas caso vocês não tenham utilizado ainda, talvez vocês não saibam o que eles são capazes de fazer. Por isso a gente vai tratar de algumas aplicações básicas, simples, mas também que de alguma forma abram um pouco a mente vocês quanto ao que e como utilizar esses modelos, tá bom?

**[00:54]** Então vamos lá para a primeira aplicação, que é de resumo e extração de informações. Talvez uma das principais aplicações desses modelos, e principalmente onde eles se saem muito bem, é extraindo informações de dados no formato de texto. Às vezes os modelos podem não performar tão bem quando a gente tem que criar um texto novo, quando a gente pede para escrever um poema, pede para escrever um artigo de blog, pede para escrever algo tirado do seu dado de treinamento apenas. Mas quando a gente passa um texto grande e pede para ele analisar aquele texto, extrair alguma informação, resumir as informações, ele é muito bom. Os modelos de linguagem costumam não falhar nesse tipo de tarefa. Por isso é que é a primeira que a gente coloca. Que pode ser uma tarefa que pode não ser uma grande tarefa, uma tarefa espetacular, uma tarefa que realmente modifica o seu ambiente de trabalho, mas é uma qualidade muito grande dos modelos de linguagem e por isso a gente tem que tratar neste curso.

**[01:52]** Então, estou aqui no meu Playground. Primeira coisa que eu vou dar para o meu modelo. Vamos aumentar um pouquinho o Max Length. E vou dar este prompt aqui para ele resumir informações. Então, coloquei aqui para ele. Sua tarefa é gerar um breve resumo de uma análise de um produto de um site e-commerce. Então, pensa que isso aqui são reviews que estão chegando de um produto que eu tenho no meu e-commerce. Resuma a review abaixo delimitada por, estou usando delimitadores, e estou delimitando também o tamanho do resumo que ele deve criar em até 50 palavras. Lembra, eu deve ter comentado que os modelos de linguagem em geral não são muito bons em seguir este tipo de instruções, que é 50 palavras, mas a gente já consegue entender que é mais ou menos o tamanho do resumo que ele tem que criar. Não vai fugir muito de 50 palavras, mas muitas vezes vai ir até 55, 60, às vezes.

**[02:40]** Mas com certeza não vai ir para 200. Então, vai dar uma ideia mais ou menos do tamanho que ele tem que escrever. E aqui eu passei o Review. Desde presente de aniversário, esse panda de pelúcia da minha filha, que adora e leva para todo lugar. É macio e super fofo, seu rosto tem uma aparência amigável. É um pouco pequeno para o que paguei. Acho que pode haver outras opções maiores pelo preço. Chegou um dia desesperado, então eu mesmo pude brincar com ele antes de entregá-lo a ela. Legal. Vamos ver o resumo que ele acaba fazendo. Panda de pelúcia fofo e macio, porém um pouco pequeno para o preço. Bem legal. Chegou mais cedo do que esperado. Recomendado para presentear crianças. Muito bom o resumo que ele fez do nosso Review. Pense que esse é um Review já relativamente grande, mas poderia ser um Review de páginas. E no momento que eu tenho uma empresa e quero entender o que meus clientes estão falando sobre os meus produtos, é muito importante que eu consiga extrair essas informações.

**[03:32]** Se eu for ter que ler Review por Review, às vezes muita informação acaba sendo perdida ou esquecida no momento que eu vou lendo. E também é um trabalho muito cansativo, muito maçante. Então os modelos de linguagem podem facilitar muito esse tipo de informação. Outra coisa que a gente pode fazer, a gente pode... Digamos que eu sou de uma área da empresa específica. Eu coloquei aqui como exemplo, eu sou da área de logística e da entrega, tempo de entrega. Então eu quero analisar todos os Reviews e extrair elementos que façam eu melhorar no meu ambiente de trabalho. Então eu quero saber coisas sobre a entrega, tempo de entrega, se a entrega foi boa, se houve alguma quebra no produto enquanto a entrega, etc, etc. E a gente pode fazer então resumos focados em algum aspecto.

**[04:18]** Então eu vou colocar um outro Prompt aqui para o mesmo Review. Sua tarefa é gerar um breve resumo de um Review de produto de um site e-commerce. Você quer dar um feedback para o setor de logística, portanto foque nos aspectos de tempo e qualidade de entrega. Resuma a Review abaixo deletada por 4 asteriscos em até 15 palavras. E vamos ver o que ele vai fazer. Entrega antes do prazo, panda de pelúcia é fofo e macio, porém um pouco pequeno. Muito legal, ele fez um resumo, ele colocou como principal ênfase o tempo de entrega, por isso colocou no início, mas ele continuou e fez toda a Review que a gente solicitou. Muito legal, pode ver que fica muito mais claro, caso eu trabalhasse naquele setor específico da empresa, de entender o que está acontecendo relativo ao meu setor.

**[05:10]** Muito interessante. Outra coisa que esses modelos são muito, muito fortes é na extração de informações de um texto. Então aqui a gente está pedindo para fazer um resumo, ou seja, ele está fazendo uma transformação do texto, ele não está simplesmente extraindo dados de um texto. Agora quando a gente pede simplesmente para extrair, extraia o nome, se extraia endereços, se extraia CPFs, extraia alguma expressão específica, ele vai ser muito bom, em geral eles não vão errar. Então aqui outro prompt, para extrair informações dessa Review. Sua tarefa é extrair de Reviews de produtos as informações relevantes ao departamento logístico. De novo, eu estou trabalhando no departamento logístico.

**[05:57]** Entregas de um e-commerce. Da Review abaixo, delimitada por quatro hashtags, extrai apenas informações referentes ao envio e entrega. Limite em 30 palavras. Vamos ver o que ele vai me mostrar. Chegou um dia antes desesperado. Perfeito, acredito que foi isso que ela só falou. Isso, chegou um dia antes desesperado, é a única informação relevante para o setor de logística e entregas. De resto, o setor de logística e entregas não tem informação para eles, para melhorar seu dia a dia, seu trabalho, etc. Então, perfeito, olha isso, imagina. Agora eu tinha mil Reviews com um monte de inscritos. Eu passo esse script, esse mesmo prompt, por essas mil Reviews, e aí a gente entra com o Python, porque como é que eu vou fazer isso para passar por mil Reviews manualmente?

**[06:44]** Também já vai dar um trabalho enorme. Mas agora se eu monto um script que busca automaticamente no meu banco de dados, ou busca direto do meu site as informações de todos os Reviews, depois já uso o API para passar esse prompt aqui para cada Review, eu já consigo extrair todas as informações que o meu setor de entrega precisa para conseguir melhorar, para conseguir qualificar o seu serviço, como um todo. Muito interessante, isso aqui é bem poderoso, principalmente quando a gente está analisando um volume muito grande de dados. E lembre-se, quando a gente vai utilizar para analisar um volume grande de dados, a gente vai ter que combinar prompt com Python, prompt com APIs, tanto para buscar os dados, quanto para depois processar isso de uma forma que seja veloz, que seja eficiente, que faça sentido.

**[07:32]** Perfeito, pessoal? Então, resumo extração é uma atividade que os modelos são muito bons, tente utilizar para elas, por mais que seja uma atividade simples, vocês podem ter uma grande certeza que o modelo não vai errar quanto a isso, por isso eles dão um grande poder, uma grande confiabilidade nesse tipo de tarefas. Espero que vocês tenham gostado, na próxima aula a gente vai ver mais aplicações.

---

← [Encadeamento (Chaining)](../m03-dando-tempo-para-o-modelo-pensar/as23-m03-a03-encadeamento-chaining.md) · [Inferência e Análise de Sentimento](../m04-aplicacoes-comuns-de-prompts/as23-m04-a02-inferencia-e-analise-de-sentimento.md) →
