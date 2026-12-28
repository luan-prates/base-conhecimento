---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Agente de Curadoria de Noticias (projeto)"
modulo: "Projeto completo"
aula: 2
titulo: "Visão do projeto"
duracao: "07:37"
status: transcrita
conteudo_id: 72085
video_id: "bf941ac9-6451-4177-85fb-e93be39534a8"
temas: []
---

# Visão do projeto

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Agente de Curadoria de Noticias (projeto)](../as25-agente-de-curadoria-de-noticias-projeto.md) › [Projeto completo](as25-m01-projeto-completo.md)

← [Introdução – Agente de Curadoria de Noticias](../m01-projeto-completo/as25-m01-a01-introducao-agente-de-curadoria-de-noticias.md) · [Monolito com prompt embutido](../m01-projeto-completo/as25-m01-a03-monolito-com-prompt-embutido.md) →

Material: <https://drive.google.com/file/d/1hp9W71BYzLT-HUf2a_56aBMPBvVGP6Mg/view?usp=sharing>

## Transcrição

**[00:00]** Então, agora eu quero mostrar para vocês como vai funcionar o nosso sistema, qual é a lógica de funcionamento até chegar no nosso output final. Então, ele vai ter uma camada de input, tem uma série de etapas que ele deve percorrer, até ele gerar um input final que seria um arquivo .md nesse determinado diretório. Então, vamos olhar passo a passo aqui. A entrada, tema de notícia, o que a gente tem utilizado e a ideia inicial aqui é eu vou pegar uma headline de uma fonte específica e eu quero gerar uma notícia com o meu próprio sistema a partir dessa headline. Então, aqui eu entrei no site do valor, eu vou pegar essa notícia aqui, novas tarifas dos Estados Unidos entram em vigor com taxa de 10%. E essa headline seria a minha entrada para o sistema.

**[00:49]** Então, quando eu começar a conversar com o chat, eu passar meu input, esse aqui vai ser meu input, uma headline. Então, vamos botar aqui headline de notícias. E aí, na etapa 1, eu vou fazer uma pesquisa de notícias. Talvez possa confundir, porque eu já digitei aqui a headline da notícia que eu quero, mas nem sempre a headline traz todas as informações necessárias para uma boa pesquisa, uma boa classificação de palavras-chaves. Então, essa minha primeira etapa vai ser responsável por identificar exatamente sobre o que se trata essa headline. Ela vai criar um sistema de palavras-chaves para melhorar ainda mais o input do próximo passo. Então, o primeiro passo é fazer a pesquisa de notícias, identificar se tem outras palavras-chaves aqui, talvez novas tarifas dos Estados Unidos possam ter alguma palavra-chave com o nome do presidente, se está falando de tarifas para o mundo inteiro, ou se está falando de tarifas só para determinados países.

**[01:50]** Isso aqui é a responsabilidade de entender bem sobre o que se trata essa headline. E para essa primeira etapa acontecer, ela precisa ter, para pesquisar o tema, o acesso à internet. Então, eu estaria passando aqui, atribuindo para ela, para o agente que incorporar essa etapa 1, uma ferramenta de Web Search Tools do Agno. Toda a construção dessas ferramentas e os prompts, nós vamos ver quando começarmos a codificar. Então, a princípio, tentem abstrair sobre essa nomenclatura, tools, Web Search Tools, e tentem entender o intuito de por que cada etapa existe e o que cada etapa é responsável. Para que depois a gente consiga construir o código ou modificar, modularizar, tudo isso vai ficar mais claro quando a gente for para a parte de código.

**[02:39]** Então, uma vez que eu tenho uma série de outras notícias com aquela mesma headline, eu tenho diversas palavras-chave que dão mais embasamento a essa headline, eu vou passar para a etapa 2, que receberia o output da etapa 1, e vai fazer a apuração das fontes. Aí sim, ele vai de novo buscar na internet, utilizando essas palavras-chave, vai criar diversas metodologias de busca para encontrar o maior número de notícias possível. Então, o objetivo dele é fazer a busca de múltiplas fontes que estão falando sobre esse assunto, ele vai criar um dossiê dessas notícias, então ele vai destrinchar o conteúdo bruto dessas notícias e vai exigir que no mínimo três fontes sejam encontradas. Esse valor aqui de três, a gente poderia deixar cinco ou dez fontes diferentes, mas a fim de exemplo aqui deixamos três.

**[03:31]** A próxima etapa, que é a 3, vai acontecer uma verificação factual, ou seja, eu vou utilizar o dossiê gerado na etapa 2 e eu vou fazer uma checagem de tudo o que está sendo dito. Então, se eu tenho uma fonte que fala que as novas tarifas vão ser aplicadas para três países e outra fonte que fala que as tarifas vão ser aplicadas somente para a União Europeia, é o objetivo aqui da etapa 3 eu entender que existem duas fontes trazendo dados diferentes, eu vou fazer a checagem em fontes oficiais para entender quais as fontes têm a informação considerada oficial, e caso não exista uma fonte oficial, ou seja, algum relatório do governo, alguma transcrição de entrevista de um presidente falando, ele vai indicar que aquele fato não conseguiu ser verificado por fontes oficiais e vai destacar isso no relatório para que a gente saiba que talvez esse dado não seja tão confiável.

**[04:31]** E por último, na etapa 4, que é a parte de redação, ele vai utilizar a checagem factual feita na etapa 3, e aí sim vai gerar a matéria sobre essa headline aqui de novas tarifas dos Estados Unidos, só que ao invés de uma notícia genérica, ele vai trazer todos os pontos e as ponderações de todos os veículos de notícias que estão falando sobre aquele assunto. E aí, diferente de todas as outras etapas que utilizavam o Web Search Tools, essa etapa não vai utilizar e ela vai utilizar somente a File Tools para gerar esse arquivo .md no diretório que a gente determinar. Então, esse aqui é o overview de como o nosso sistema deve funcionar. A arquitetura que eu vou desenvolver isso aqui, vocês vão ver que pode ser um agente único, pode ser um time, pode ser um workflow...

**[05:20]** O que interessa é que eu sei exatamente qual é o fluxo e quais são as etapas necessárias para gerar o melhor output. E aí, eu quero mostrar para vocês um roadmap de como a gente vai seguir as nossas aulas. Vamos ter quatro aulas, sendo que eu classifiquei elas com níveis, então, sendo o nível zero o mais básico e indo até o nível três, sendo o nível um pouco mais avançado. E aí, no nível zero, nós vamos começar com o agente monolítico. Eu me refiro ao agente monolítico, seria aqui um agente único, tá? Por que agente único? Porque eu poderia ter ele em um time ou eu poderia ter ele em um workflow, trabalhando com outros agentes. Isso aqui seria a possibilidade de eu utilizar a minha arquitetura.

**[06:08]** Então, a arquitetura monolítica de um agente monolítico é um único agente que usa, obviamente, um único prompt. Na sequência do nível um, nós vamos continuar com esse agente monolítico, só que aí a gente vai começar a abordar o Agent Skills, que está nativo na documentação do Agno. Não se preocupem se vocês não sabem o que é o Agent Skills agora, eu vou explicar na aula quando a gente for fazer a codificação, mas ele tem uma diferença aqui quando a gente usa um prompt único para um Agent Skills. No nível dois, nós vamos começar a implementar a ideia de multiagents, vamos construir um workflow e vamos continuar utilizando o Agent Skills. Então, a partir do nível um aqui, todos os outros níveis, nós vamos utilizar o Agent Skills. E por fim, no nível três, além de utilizar o Agent Skills e o Workflow, nós vamos implementar uma lógica de steps e implementação de loop.

**[07:02]** E essa ideia de criar steps e criar um loop é justamente para a gente fazer a verificação se o mínimo de notícias que a gente definiu aqui vai estar sendo atingido ou não. E aí, caso ele não esteja sendo atingido, ele vai entrar num loop e vai repetir os steps necessários até que esse loop seja satisfeito. Com esse overview em mente, eu quero deixar vocês tranquilos, porque tudo o que a gente falou aqui, nós vamos ver a aplicação delas passo a passo conforme a gente for avançando nas aulas. Então, espero vocês na próxima aula.

---

← [Introdução – Agente de Curadoria de Noticias](../m01-projeto-completo/as25-m01-a01-introducao-agente-de-curadoria-de-noticias.md) · [Monolito com prompt embutido](../m01-projeto-completo/as25-m01-a03-monolito-com-prompt-embutido.md) →
