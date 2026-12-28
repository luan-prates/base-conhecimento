---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Engenharia de Prompts"
modulo: "Aplicações comuns de prompts"
aula: 2
titulo: "Inferência e Análise de Sentimento"
duracao: "07:04"
status: transcrita
conteudo_id: 794
video_id: "21cfb26d-eac3-4efc-89b3-cbb4ec5c9d64"
temas: []
---

# Inferência e Análise de Sentimento

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Engenharia de Prompts](../as23-engenharia-de-prompts.md) › [Aplicações comuns de prompts](as23-m04-aplicacoes-comuns-de-prompts.md)

← [Resumo e Extração](../m04-aplicacoes-comuns-de-prompts/as23-m04-a01-resumo-e-extracao.md) · [Transformando, traduzindo e modificando](../m04-aplicacoes-comuns-de-prompts/as23-m04-a03-transformando-traduzindo-e-modificando.md) →

Material: <https://drive.google.com/drive/folders/1X_Lhn_Cbojzc2J4zeHX6f4c_QyJZEzm9?usp=sharing>

## Transcrição

**[00:00]** Meus amigos, bem-vindos a mais uma aula aqui do nosso curso. Então, a gente está falando do tema de aplicações de bons prompts, né? Então, não é aplicação de qualquer prompt. Obviamente, é uma aplicação de bons prompts que seguem os nossos dois princípios. Mais uma aplicação muito interessante que mostra o tanto de inteligência desenvolvida dentro desses modelos de linguagem. Que é inferência e Análise de Sentimento. Agora, os nossos modelos vão começar a interpretar um pouco do que está ocorrendo no texto. A gente vai tentar inferir alguns sentimentos, algumas emoções que estão por trás de alguns textos que vão ser passados para o modelo. Vamos lá para os nossos exemplos. Então, o primeiro exemplo aqui, a gente vai tentar inferir sentimentos de uma pessoa que colocou um review em um site de e-commerce, tá?

**[00:47]** A gente está seguindo mesmo os exemplos da aula anterior, né? O site de e-commerce coloca um review e a gente está tentando entender o que está acontecendo por trás daquela mensagem que o cliente mandou. Então, eu mandei aqui para ele, qual é o sentimento da seguinte avaliação de produto, a nossa review, delimitada pelas quatro hashtags. E ele mandou assim, precisava de uma boa luminária para o meu quarto. E essa tinha armazenamento adicional e um preço não muito alto. Recebi rapidamente, a corda da nossa luminária quebrou durante o transporte e a empresa prontamente enviou uma nova. Chegou em poucos dias também. Foi fácil de montar. Tive uma peça faltando, então entrei em contato com o suporte deles e eles rapidamente me enviaram uma peça que faltava. A Lumina me parece ser uma ótima empresa que se preocupa com seus clientes e produtos. Legal. Qual o sentimento? Satisfação e gratidão.

**[01:32]** Muito legal. Ou seja, ele não só leu, entendeu o que estava acontecendo, mas conseguiu inferir o sentimento da pessoa que escreveu aquele texto. Isso aqui é algo, uma inteligência quase humana, né? É muito similar ao que um ser humano consegue inferir também, né? Dados seus conhecimentos históricos. Então, é muito interessante e muito poderoso isso, né? Não tem como dizer que não. Outra forma de a gente fazer uma análise do sentimento, né? Dos nossos... Para uma review, para uma mensagem de texto que a gente recebe. Então, qual o sentimento da seguinte avaliação do produto transmitada por quatro hashtags? Forneça uma resposta em uma única palavra, ou seja, positiva ou negativa. Então, a gente quer saber se a review foi positiva ou negativa. A partir disso, a gente consegue, digamos, analisar mil reviews diferentes, 10 mil reviews rapidamente, né?

**[02:22]** Porque vocês podem ver que esse modelo roda muito rápido. E saber, em média, como é que estão... Os nossos clientes estão falando de nós. Se estão positivamente, se estão negativamente, para a gente tentar melhorar a nossa empresa, um todo. E aqui, positiva, que realmente... Tanto que foi satisfação e gratidão, né? Então, foi positiva. Então, aqui a gente poderia passar esse mesmo prompt por diversas reviews, que a gente já comentado, e saber, em aspecto geral, como é que está performando a nossa empresa, né? Se, pelo menos subjetivamente, os nossos clientes estão gostando dos nossos produtos. Bem interessante para análise de dados, isso aqui, para satisfação de cliente, para uma pesquisa de satisfação de clientes, isso aqui é poderosíssimo. Vamos lá. Outra forma que a gente poderia analisar, utilizando os nossos prompts.

**[03:10]** Identifique uma lista de emoções que o autor da seguinte análise está expressando. Inclua não mais que cinco itens na lista. Fui bem específico. Formate sua resposta como uma lista de palavras em minúsculos, separado por vírgulas. Impediu uma formatação específica na saída, né? Porque ele dá feliz, satisfeito, grato, impressionado, confiante. Muito legal, né? Então, aqui a gente poderia também rodar isso aqui diversas vezes, e ter um aspecto geral dos sentimentos que as pessoas estão tendo em relação ao nosso produto, ao nosso atendimento, etc. E agora, vamos fazer um exemplo mais completo, tá? Isso aqui já é quase um chain of thought, né? Eu estou pensando, dando passo a passo exatamente a forma que eu quero que meu modelo pense e a forma que eu quero que ele formate a sua resposta.

**[03:59]** Então, coloca aqui, ó. Identifique os seguintes itens a partir do texto de avaliação. Sentimento, positivo ou negativo. O avaliador está expressando raiva, verdadeira ou falsa. Item comprado pelo avaliador. Empresa que fabricou o item. A avaliação está delimitada pelos quatro hashtags. Formate sua resposta num objeto JSON com sentimento, raiva, item e marca, né? Sentimento, raiva, item e marca, como as chaves. Se a informação não estiver presente, use unknown para dar um valor desconhecido nesse JSON, né? Faça sua resposta o mais curto possível. Formate o valor de anger como booleano. E vamos ver o que ele vai me dar. Sentimento, positivo. Raiva, falso.

**[04:44]** Item, luminária, armazenamento adicional. Marca, lúmina, perfeito. E aí vocês podem ver que também a gente poderia processar isso em larga escala e já ter um formato de saída ótimo, perfeito para ser pós-analisado por nossos outros softwares, pela nossa equipe de análise de dados, etc. Então, já dá uma resposta formatada, né? Porque é aquilo que a gente falou, né? Depois, se a gente quiser pós-processar essa informação, se a gente não pedir um formato que faça sentido, um formato que é fácil de ser processado por um programa, por um script, isso vai dar um problemazo. Então, nós como engenheiros de prompt, a gente já tem que pensar. Isso aqui tem que sair num formato que seja fácil depois a minha equipe de análise de dados utilizar ou fácil para mim mesmo, no caso que eu escreva um script de análise e depois utilizar.

**[05:34]** Então, a gente tem que pensar não só a qualidade da informação que está sendo retirada, mas a forma que essa informação vai ser passada adiante para que ela seja o mais útil possível. Outra coisa que na parte de inferência que a gente pode fazer, que é bem legal, e a gente até utiliza para geração de tags automáticas nos nossos conteúdos de blog, é pedir para ele dizer alguns tópicos que estão dentro de algum texto específico. Então, eu vou passar aqui um exemplo para vocês. Determine cinco tópicos que estão sendo discutidos no texto a seguir, que é denotado por quatro hashtags. Faça cada item ter uma a duas palavras. Formate sua resposta com uma lista de itens separados por vírgulas. A ideia aqui é um texto sobre a NASA, uma pesquisa recente conduzida pelo governo, os funcionários do setor público foram solicitados a avaliar seu nível de satisfação com o departamento que trabalham.

**[06:22]** Os resultados revelaram que a NASA foi o departamento mais popular, etc, etc. Vamos ver quais tópicos ele dá. Pesquisa, satisfação, departamento, NASA, funcionários. Bem interessante, né? E é basicamente um script similar a esse que a gente utiliza para gerar as nossas tags nos nossos artigos de blog de forma automática. Não tem por que um ser humano fazer isso, em geral o modelo de linguagem acaba sendo melhor ainda do que um ser humano numa tarefa como essa, quando está inferindo algo desse texto como um todo, né? Inferindo sentimentos, inferindo tópicos, inferindo pontos principais, etc, etc. Por essa aula é isso, espero que vocês tenham gostado e na próxima a gente vai ver mais algumas aplicações.

---

← [Resumo e Extração](../m04-aplicacoes-comuns-de-prompts/as23-m04-a01-resumo-e-extracao.md) · [Transformando, traduzindo e modificando](../m04-aplicacoes-comuns-de-prompts/as23-m04-a03-transformando-traduzindo-e-modificando.md) →
