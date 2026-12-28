---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Por dentro das LLMs - como funcionam modelos como o ChatGPT?"
modulo: "Aprimorando uma LLM"
aula: 1
titulo: "Lidando com Alucinações e usando Ferramentas"
duracao: "07:04"
status: transcrita
conteudo_id: 65446
video_id: "c4e9a59f-1a87-4031-9e1c-342899982a50"
temas: []
---

# Lidando com Alucinações e usando Ferramentas

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Por dentro das LLMs - como funcionam modelos como o ChatGPT?](../as19-por-dentro-das-llms-como-funcionam-modelos.md) › [Aprimorando uma LLM](as19-m03-aprimorando-uma-llm.md)

← [Quiz 1](../m02-como-treinar-uma-llm/as19-m02-a06-quiz-1.md) · [Modelos precisam de tokens para pensar](../m03-aprimorando-uma-llm/as19-m03-a02-modelos-precisam-de-tokens-para-pensar.md) →

Material: <https://drive.google.com/drive/folders/1ejpegizrQM5Ov_OOOy6V6gcOJni_Wj4d?usp=sharing>

## Transcrição

**[00:00]** Então agora vocês já entenderam que na etapa de Supervise Fine Tuning, que seria a segunda no processo de criação de uma LLM, a gente consegue definir uma espécie de personalidade e a forma como o modelo vai se comportar. Mas aqui também é uma etapa que as empresas também utilizam para ou resolver problemas que as LLMs têm, como também dar novos poderes para elas. Nessa aula aqui eu vou explicar para vocês sobre como algumas empresas lidam com alucinações dos modelos nessa etapa de Supervise Fine Tuning e como que vocês poderiam fazer para o modelo pedir para usar ferramentas. Primeiro vamos relembrar um pouco sobre o que é uma alucinação. E nada melhor do que testar e visualizar uma alucinação com um modelo pequeno. Então eu vim aqui e peguei um modelo bem pequeninho, entre aspas pequeno, que é o Gema 2, que é um modelo do Google de 2 bilhões de parâmetros.

**[00:47]** Se eu não me engano, ele é feito para ser muito rápido para tarefas pequenas e para rodar em dispositivos móveis. Mas claro, um modelo tão pequeno quando comparado com os outros, ele não vai ser tão preciso na hora de gerar informação técnica. Então se eu perguntar para ele, por exemplo, e esse modelo aqui já não é mais um modelo base, ele é o que a gente chama de Assistant. Então ele já passou por uma etapa de Supervise Fine Tuning para entender essa padronização entre conversas, entre assistentes e usuários, e eu consigo conversar com ele. Sempre lembrem disso, se estão vendo um modelo novo, se perguntem, ele é base ou ele é Assistant? Então se eu mandar para ele aqui, ver a resposta, olhar. Olá, meu nome é Gema, como posso ajudar você hoje? Primeiro lugar, é importante que vocês saibam que o modelo não tem como saber isso aqui através da internet. Esse trecho aqui, falando que o nome dele é Gema, veio do Supervise Fine Tuning.

**[01:34]** Provavelmente veio da etapa de treinamento supervisionado. E a gente pode colocar outras coisas aqui, por exemplo, quem foi o presidente em 1920? Então foi Floriano Peixoto, beleza. Até aqui tudo bem, passou uma informação que eu acredito que seja certa, não vou checá-la, mas eu acredito que sim. Só que se eu perguntar para ele, e quem é Joaquim Tadeuval? Que Tadeuval é o meu sobrenome e eu não conheço nenhum Joaquim Tadeuval, só conheço nossos Tadeuvais, então não existe, eu acho, nenhum Joaquim Tadeuval aqui. Vamos ver o que ele me diz. E olha que interessante, Joaquim Tadeuval foi um importante político, advogado e jornalista brasileiro conhecido por sua atuação na Revolução de 30, caralho.

**[02:25]** Ou seja, isso que vocês estão vendo aqui é uma alucinação do modelo. Ele inventou isso aqui, não sei de onde ele tirou essa informação, mas ele inventou, porque essa pessoa aqui não existe. Agora, se eu vim aqui no modelo maior, vamos pegar o Instruct, que é o que tem a capacidade de ser assistente. Vamos rodar de novo. Infelizmente não consegui encontrar informações sobre a pessoa chamada Joaquim Tadeuval. Então reparem que esse modelo maior aqui, diferente dos pequenos, quando ele esteve diante de uma informação na qual ele iria alucinar, ele trocou e me disse que não sabe. Não encontrei informações sobre essa pessoa, talvez seja uma figura histórica, mas eu não conheço. E como que modelos grandes, maiores, conseguem fazer isso aqui e não saem alucinando, que nem os modelos menores?

**[03:11]** E uma das estratégias foi explicada nesse paper aqui da Meta. E a estratégia que a Meta utilizou nesse paper aqui está na seção 4.3.6, que ele fala aqui sobre como eles lidaram com alucinações. Tentando resumir bem o processo aqui, foi bem curiosa, porque eles basicamente aplicaram uma técnica para interrogar o modelo para entender o que ele sabe e o que ele não sabe. Então eles pegaram uma série de perguntas que provavelmente que nem essa, eram coisas que não existiam, pessoas que não existiam, fatos históricos e situações que não existiam, ou às vezes fatos históricos que o modelo não tinha tanta certeza e acabava errando, e interrogavam o modelo e comparavam todas as vezes que o modelo acertava quando o modelo errava. Para perguntas onde o modelo errava mais vezes do que acertava, acima de um certo nível, eles começaram a criar um novo conjunto de dados sintéticos na qual a resposta do modelo era simplesmente eu não sei a resposta.

**[04:05]** E adicionaram isso no conjunto de treino, aquele mesmo que ia ser utilizado para o modelo treinar e entender as capacidades de assistente. Isso aqui seria um transformer, um sitezinho bem legal que mostra aqui um transformer em ação. E provavelmente aqui no meio, essa grande arquitetura de transformer com uma série de parâmetros e tal, deviam existir alguns dos parâmetros, alguns dos blocos aqui que se liguem e que pisquem quando o modelo não tem certeza, quando ele está incerto sobre alguma resposta. Só que esses blocos de incerteza, eles não estavam dando origem lá embaixo à resposta eu não sei. E ao adicionar no conjunto de treinos a possibilidade do modelo responder não sei, muito provavelmente esses blocos aqui no meio que se ligavam com essa incerteza, agora começavam a se ligar melhor com a resposta eu não sei.

**[04:53]** E assim eles conseguiram permitir que os modelos dissessem que não sabem das coisas e reduzissem bastante a alucinação. Essa aqui é uma das estratégias utilizadas pela meta e é uma estratégia aberta. Infelizmente a gente não sabe como a OpenAI lida com isso, porque ela não é aberta em relação a isso. Mas é uma técnica que vem sendo utilizada por grande parte dos modelos. E uma outra possibilidade muito legal é a gente permitir que os modelos também usem funções de pesquisa. Então imaginem que a gente pode colocar aqui... Ao invés de criar essas conversas sintéticas, como por exemplo, quem é Joaquim Tadeuval? E lá e adicionar eu não sei, que é isso que a gente começou a colocar, pegava todas as perguntas que o modelo não sabia e adicionava lá no conjunto de treino. Eu não sei essa, eu não sei outra pergunta e assim por diante.

**[05:41]** A gente também poderia vir aqui e criar o que a gente chama de custom, que seria algo, não vai ser exatamente assim, mas seria search tool. Ou seja, o modelo não sabe quem é Joaquim Tadeuval, mas ele emite um token aqui. Ele emitiria algum token mais ou menos assim, dizendo eu não sei, mas eu gostaria de fazer essa pergunta e ele vai emitir isso aqui desta forma. Ele colocaria aqui, search tool. Mais ou menos assim. E toda vez que o modelo emitisse esse token aqui, percebendo que ele não sabe, a aplicação que está rodando ele, no caso aqui seria essa interface que tem por dentro o chat GPT, perceberia que foi emitido um token de pesquisa, pegaria o que tem aqui no meio, pesquisaria na internet, colocaria a resposta aqui para o modelo ler e aqui o nosso modelo agora poderia voltar e emitir a sua resposta baseado no texto, na informação que foi encontrada aqui.

**[06:47]** Então, tanto ao adicionar dados de conversas que tenham search tools, quanto dados que tenham eu não sei a resposta, permitem que o modelo use funções novas ou simplesmente diga que não saiba alguma coisa. Esse é o poder e são essas transformações que a gente ganha nessa segunda etapa de treinamento.

---

← [Quiz 1](../m02-como-treinar-uma-llm/as19-m02-a06-quiz-1.md) · [Modelos precisam de tokens para pensar](../m03-aprimorando-uma-llm/as19-m03-a02-modelos-precisam-de-tokens-para-pensar.md) →
