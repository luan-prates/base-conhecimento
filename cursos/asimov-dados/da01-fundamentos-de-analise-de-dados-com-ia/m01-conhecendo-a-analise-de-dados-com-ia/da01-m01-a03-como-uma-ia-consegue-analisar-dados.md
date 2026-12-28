---
tipo: aula
curso: "Analista de Dados"
disciplina: "Fundamentos de análise de dados com IA"
modulo: "Conhecendo a análise de dados com IA"
aula: 3
titulo: "Como uma IA consegue analisar dados?"
duracao: "05:39"
status: transcrita
conteudo_id: 75599
video_id: "5738788e-c423-40d2-a0f7-c745067b4936"
temas: []
---

# Como uma IA consegue analisar dados?

[Analista de Dados](../../00-analista-de-dados.md) › [Fundamentos de análise de dados com IA](../da01-fundamentos-de-analise-de-dados-com-ia.md) › [Conhecendo a análise de dados com IA](da01-m01-conhecendo-a-analise-de-dados-com-ia.md)

← [O que é “analisar dados”?](../m01-conhecendo-a-analise-de-dados-com-ia/da01-m01-a02-o-que-e-analisar-dados.md) · [O novo analista de dados](../m01-conhecendo-a-analise-de-dados-com-ia/da01-m01-a04-o-novo-analista-de-dados.md) →

Material: <https://drive.google.com/drive/folders/1cn39FGOBQnSed0OshBeHrN6i_ro1xlrp?usp=drive_link>

## Transcrição

**[00:00]** Bom, galera, na aula de abertura, a gente conseguiu conversar com o ChatGPT, ele nos entregou um relatório PDF pronto, fazendo toda uma análise que eu pedi para ele. E para quem olha de fora, pode parecer que a Inteligência Artificial entendeu a matemática ou análise de dados que ela mesma executou. Só que ao mesmo tempo, sempre se fala por aí que um modelo como o ChatGPT só é capaz de gerar texto. Ele é uma LLM, Large Language Models, Modelos Grandes de Linguagem. Então, o que se espera de um modelo como esse é que quando eu der um olá para esse sistema, vai entrar lá para LLM, para o ChatGPT, por exemplo, e ele vai me responder também com uma mensagem de texto. Então, onde que surge a parte de análise de dados aqui? Como é que ele consegue processar aqueles dados que eu estou enviando? Bom, galera, o segredo está nessa imagem aqui de baixo que eu quero mostrar para vocês agora.

**[00:47]** Então, preste atenção no que acontece. Eu fui lá e digitei a mensagem, ou no caso, falei a mensagem, mandei um áudio, analise os dados de tal e tal forma, e eu anexei os dados aqui. A mensagem de texto foi para o ChatGPT, então ele conseguiu entender aquela mensagem, e ele em seguida gerou texto, que é a única coisa que ele é capaz de fazer. A grande sacada, o grande diferencial é que o texto que ele gerou não foi o texto direto da resposta. Ele gerou, na verdade, um código Python. E aí, dentro da aplicação, que é o ChatGPT, lá no site, no sistema do ChatGPT, por debaixo dos panos, esse código Python foi executado e isso rodou junto com os meus dados para analisá-lo. Então, o código Python rodando dentro da aplicação do ChatGPT não faz parte do modelo ChatGPT. Isso aqui é algo que a aplicação em si é capaz de fazer.

**[01:34]** Para quem não conhece, muito do que se diz hoje das IAs serem agentes, está muito relacionado com essa estrutura que se construiu ao redor das LLMs. Então, a aplicação roda o código nos meus dados, que chegaram lá através do arquivo que eu anexei, e o resultado dessa análise aqui, o ChatGPT, então o modelo de linguagem, vai pegar e vai gerar uma nova resposta. E aí, ele vai me dizer que os dados representam tal e tal coisa, está aqui o relatório, foi isso que eu encontrei. E no caso da resposta aqui, na verdade, ele me respondeu pouca coisa. O texto gerado foi esse daqui, mas toda análise que foi gerada e o arquivo PDF rodou no background. Não foi algo que a IA fez, ela não analisou esse dado, por assim dizer. Ela gerou o código Python necessário para rodar a análise, e essa análise rodou, então, no background.

**[02:20]** E o mais interessante, galera, é que a gente pode clicar aqui, tem um pequeno botãozinho aqui, Ver Análise, e a gente consegue ver exatamente o código Python que foi utilizado. Aqui, por algum motivo, fica uma caixinha um pouquinho espremida, ele não deu um espaçamento tão bom assim, mas vocês podem ver que é toda uma sequência de código Python, esse sim foi gerado pela IA, e executado, então, pelo sistema, pelo site da OpenAI do ChatGPT. E aí, mesmo que vocês nunca tenham olhado para o código Python, dá para ver que ele seguiu um passo a passo. Tem algumas coisas aqui, que são comentários que estão descrevendo o que está acontecendo, e vão ter algumas palavras em inglês aqui que vão nos ajudar a entender o que está acontecendo aqui nessa análise. Então, aqui são as partes onde os dados são carregados, então, ele lê os dados para dentro do Python, aqui no caso. Essa parte é uma importação, é só para ele conseguir carregar algumas funcionalidades que ele vai precisar.

**[03:11]** Aqui, uma parte que ele está mapeando regiões, então, ele está dizendo quais são as regiões que estão no norte, nordeste, e assim por diante. Então, isso aqui ele teve que dizer de forma explícita, porque provavelmente não estavam nos dados originais. Então, toda essa parte aqui está relacionada com isso, a mapear cada uma das regiões. Aí, depois, aqui embaixo, a gente vê que tem faturamento por região, que ele gerou aqui um outro código para fazer isso. Aqui, a gente tem análise de tempo de entrega pela nota da avaliação, em que, assim, ele está calculando, tem uma correlação. Aqui, a gente tem as métricas que ele está gerando, então, pedidos totais, faturamento total, tudo calculando aqui usando o código Python, que mesmo que a gente não entenda, a gente já consegue entender do contexto aqui o que significa. E, por final, tem bastante código para gerar as figuras bem customizadas. E, depois, aqui embaixo, a Generate PDF, isso tudo está relacionado com a parte de gerar o PDF bem do jeito certinho.

**[03:58]** Então, olha só, para escrever esse código aqui na mão seria bastante chato, só que, ao mesmo tempo, ele é um código que não é tão relevante para análise, porque ele é só para gerar o arquivo PDF mesmo. E, depois, o ChatGPT nos manda esse arquivo. E, assim, mesmo que vocês nunca tenham visto o código Python antes, vocês conseguem entender que teve um passo a passo que o ChatGPT foi criando ao rodar esse código Python. Ele, primeiro, leu os dados, depois estruturou as análises que ele precisava fazer, rodou as análises e, depois, escreveu tudo dentro de um relatório. E eu estou chamando a atenção disso aqui, galera, porque, senão, vocês vão ver esse arquivo PDF que ele gerou e, aí, vocês não vão ter noção de como foram calculadas exatamente as coisas. Será que os números estão certos? Será que esse gráfico aqui está fazendo sentido? Cara, se eu não tenho acesso à forma que foram feitos esses cálculos, eu não tenho como verificar isso depois. E, quando você não sabe que existe código Python rodando por debaixo de uma análise dessas, a nossa tendência, então, é simplesmente aceitar qualquer coisa que a IA lançar para a gente.

**[04:52]** E isso aqui, galera, é o grande segredo, o grande motivo pelo qual eu defendo que a gente aprenda um pouco de Python para trabalhar junto com as IAs para analisar dados. Porque, mesmo que a gente não acabe estudando anos para se tornar um programador profissional, entender um mínimo de Python suficiente para entender o que está acontecendo nessa análise faz com que a gente não fique refém do que as IAs forem nos dizer. E isso é o que a gente vai aprender aqui na formação. O mínimo de Python para conseguir entender o que está acontecendo aqui, e, se for o caso, copiar o código, tem um pequeno botão aqui em cima para fazer isso, e rodar o código nós mesmos com os nossos dados para verificar que realmente está correto. E tudo isso que eu estou falando encaixa muito bem em algo que eu quero apresentar na próxima aula, que é o que sobra exatamente para o analista de dados quando existe uma realidade em que as IAs conseguem fazer toda essa parte operacional.

**[05:38]** Então, bora lá!

---

← [O que é “analisar dados”?](../m01-conhecendo-a-analise-de-dados-com-ia/da01-m01-a02-o-que-e-analisar-dados.md) · [O novo analista de dados](../m01-conhecendo-a-analise-de-dados-com-ia/da01-m01-a04-o-novo-analista-de-dados.md) →
