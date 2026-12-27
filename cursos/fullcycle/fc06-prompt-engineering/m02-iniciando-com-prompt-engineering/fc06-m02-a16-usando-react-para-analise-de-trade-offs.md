---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Iniciando com Prompt Engineering"
aula: 16
titulo: "Usando ReAct para análise de trade-offs"
duracao: "07:33"
status: transcrita
conteudo_id: 16582
video_id: "56880b8a-7712-47d8-bc52-d1644f850ad3"
temas: []
---

# Usando ReAct para análise de trade-offs

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Iniciando com Prompt Engineering](fc06-m02-iniciando-com-prompt-engineering.md)

← [Identificando bugs na prática com ReAct](../m02-iniciando-com-prompt-engineering/fc06-m02-a15-identificando-bugs-na-pratica-com-react.md) · [Prompt Channing na prática com LangChain](../m02-iniciando-com-prompt-engineering/fc06-m02-a17-prompt-channing-na-pratica-com-langchain.md) →

## Resumo da plataforma

### ReAct aplicado a decisão com restrições
Retomando o ReAct já estabelecido, a novidade aqui é usar o mesmo ciclo para comparar alternativas em um problema de decisão, não para depurar código. O prompt transforma uma escolha ambígua em uma sequência auditável de verificações: custo, duração, conveniência e impacto no descanso da família. Isso importa porque a melhor opção não é simplesmente a mais barata; ela precisa satisfazer restrições simultâneas de orçamento, horário e fadiga.

### Estrutura do prompt para planejamento de viagem
O prompt funciona melhor quando separa claramente papel, contexto, opções e critério de saída. Neste caso, o papel é “planejador de viagens”, o contexto inclui composição da família, limite de mil dólares e necessidade de chegada até a noite do dia 10, e as opções já trazem custos e condições. A instrução para alternar pensamento, action e observation força o modelo a inspecionar cada alternativa antes de recomendar uma, em vez de responder por intuição.

### Restrições familiares como variáveis de decisão
A presença de duas crianças pequenas muda o peso de conveniência e cansaço na análise. O fim das aulas no dia 9 ao meio-dia e o casamento na manhã do dia 11 criam uma janela curta, na qual chegar no horário não basta; é preciso chegar com energia suficiente. Em cenários assim, restrições humanas e logísticas entram no prompt como critérios explícitos, porque o modelo tende a ignorá-las se elas aparecerem apenas como detalhe narrativo.

### Avaliação da opção de voo
O voo atende ao limite financeiro por pouco: 220 dólares por pessoa para quatro pessoas somam 880, e a bagagem adicional leva o total a 960 dólares. Mesmo não sendo a alternativa mais barata, ele reduz drasticamente o tempo de deslocamento, ficando em cerca de 5 a 6 horas quando se considera aeroporto e procedimentos. Essa combinação de custo aceitável com menor fadiga faz o voo dominar o trade-off quando o evento principal ocorre na manhã seguinte.

### Avaliação da opção de trem
O trem é financeiramente viável tanto sem quanto com camas, chegando a 600 ou 800 dólares no total. O problema não está no orçamento, mas na duração de 20 horas, que compromete descanso e conveniência para uma família com crianças. Esse é um bom exemplo de trade-off em que uma opção “cabe no budget” e ainda assim perde, porque falha no critério operacional mais sensível do cenário.

### Avaliação da opção de aluguel de carro
O aluguel de carro parece muito competitivo em custo, já que 60 dólares por dia mais gasolina e pedágio mantêm o total abaixo do teto. Ainda assim, dois dias dirigindo aumentam o desgaste dos pais e a chance de cansaço das crianças, o que piora a condição de chegada para o compromisso do dia 11. Em decisões com agenda apertada, custo baixo não compensa quando o deslocamento consome energia demais da família.

### Síntese da recomendação final
A recomendação final escolhe o voo porque ele oferece o melhor equilíbrio entre custo e conveniência, não porque seja o menor preço absoluto. O valor total permanece dentro do orçamento e a duração curta preserva descanso antes do casamento. Essa é a camada nova do uso de ReAct: comparar opções por trade-off explícito e justificar a decisão com base nas restrições do problema.

### Custo, verbosidade e auditabilidade
Esse formato produz respostas mais longas e consome mais tokens porque cada alternativa precisa ser inspecionada separadamente. Em troca, a decisão fica auditável: é possível verificar se o modelo calculou corretamente, se respeitou as restrições e se a recomendação final realmente decorre das observações. Para agentes e sistemas de apoio à decisão, essa transparência costuma valer o overhead quando o erro custa mais do que os tokens extras.

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior a gente fez esse exemplo na nossa bolha de desenvolvimento, né? Conseguir identificar bugs e coisas desse tipo. Mas agora tem um outro exemplo que é um exemplo que pode rodar num agente, pode rodar num sistema da empresa ou qualquer coisa desse tipo, que é o seguinte, tá? Você é um planejador de viagens e você ajuda famílias da melhor forma para sair de Orlando para Nova York no próximo mês. Use o estilo do React entre alternar, entre pensamento, action, e o step do action é verificando. tempo de voo, custos ou conveniência. Depois de cada ação, faça uma observação que você encontrou e, no final, conclua a resposta final como recomendação. Então, aqui tem o contexto. É uma família com dois adultos e duas crianças de cinco e oito anos. O budget, ou seja, o orçamento que eu tenho, no máximo, mil dólares para transporte, sem incluir o hotel. As datas devem chegar no dia 10 de julho.

**[01:09]** Evening, né? E options aqui pra gente. Quais são as opções que eu tenho agora, que eu quero que ele faça? Primeira opção é avião, voo. 220 dólares por pessoa, na round trip, ou seja, em volta, com tempo de voo de 3 horas, mais 80 dólares de bagagens adicionais. Trem. 150 dólares por pessoa, 20 horas de jornada, né? E com Wi-Fi e camas disponíveis por 50 dólares por pessoa. Ou aluguel de carro, 60 dólares por dia, dois dias de dirigindo, mais gasolina, mais pedágio, que vai dar mais 250 dólares no total e as crianças vão ficar cansadas em viagens longas.

**[01:55]** Outros detalhes, as crianças, a escola das crianças termina no dia 9, meio-dia, tá? Os pais preferem não viajar muito cansados desde que a família, o casamento que vai acontecer no dia 11, seja de manhã. Comece o pensamento. Então perceba, cara, O nível de coisa, olha, a criança fica cansada, as aulas acabam no dia 9, mas a ideia é para a viagem no dia 10, mas tem um caso que eles vão viajar, que eles têm que chegar na noite do dia 10, então que horas que eles têm que chegar? Entende o nível de raciocínio que essas coisas acabam acontecendo aqui? Então, esse tipo de coisa é muito louco porque você consegue ver essa linha de pensamento para gerar esses tipos de decisão. Perceba que com o prompt, você consegue fazer ela resolver esses problemas. Agora, se você não é intencional, por exemplo, num prompt de React, raramente você conseguiria uma resposta bem bacana perguntando de uma forma bem simples num GPT ou num agente com um modelo fraco que você esteja trabalhando. Então, eu coloquei, comece a fazer o seu reasoning aqui.

**[03:06]** E agora eu vou pegar, comentar minha mensagem 1, descomentar 2, pegar a resposta da 2, eu não tenho 3, então vou até apagar 3 aqui para a gente não ficar. Maravilha! E vamos executar para ver como é que fica agora esse cara e se ele vai delirar ou se ele não vai delirar e etc. Mas é interessante pelo menos a gente ver a linha de raciocínio e o que ele vai achar melhor a gente tomar de decisão. Então vamos lá, por isso que é bastante verboso. Pensamento, a família quer viajar no dia 10, no evening, na tardezinha, sem exceder um orçamento de mil dólares para transporte. Eles também consideram conforto e descanso durante a viagem para que a família Chegue de manhã, num casamento, dia 11 de julho, ali. Então, vamos analisar cada opção de viagem com seus fatores. Ação. Verificar o custo e o tempo de viagem de voos para quatro pessoas, considerando o orçamento dele e a necessidade de chegada.

**[04:20]** Daí ele tem a observação, o voo custa 220 dólares por pessoa, totalizando 880 dólares, adicionando 80 dólares de bagagem, traz no total de 960 dólares, e o voo entre si demora 3 horas, mais o tempo adicional do aeroporto e procedimentos, totalizando aproximadamente 5 a 6 horas, essa opção cabe no bolso do cliente e a família chega mais descansada. Pensamento. Próximo, vamos considerar a opção de trem agora, para ver se isso realmente, em relação a custo, cabe nessa situação, especialmente em relação a um tempo muito longo de viagem. Então, primeiro ponto, calcular o custo total de tempo para isso.

**[05:07]** e a parte opcional de camas para conforto. Observação, o trem custa 150 dólares por pessoa, totalizando 600 dólares, adicionando as camas das 50 dólares por pessoa, incluindo o total para 800. A jornada demora 20 horas, dando Wi-Fi e entretenimento, mas resulta em cansaço por conta da viagem e essa opção também não dá no budget aqui para eles e etc. Aqui, na realidade, a arrival time, essa opção, ela cabe no budget, ou seja, ela cabe no orçamento, mas ela não alinha com a parte do cansaço. Pensamento final, vamos revisar a verificação em relação ao aluguel de carro. Então, eu preciso determinar o total e o custo para a duração usando o car rental, aluguel de carro. Alugar um carro por 4 dias custa 240 dólares, mais 250 dólares de gasolina, totalizando 490 dólares, porém, a viagem requer 2 dias.

**[06:09]** Dividindo o que dá mais que o travel time dá mais tempo com risco das crianças ficarem cansadas e risco significante de fadiga. Essa opção cabe no orçamento, mas não é o ideal para montar energia levels before wedding, né? Aqui. A resposta final é, opção de voar é a melhor escolha. Custa 960 dólares, cabendo no orçamento, oferece três horas de voo, garantindo que a família chegue na data com um mínimo de fadiga antes do casamento chegar no dia 11. Galera, eu sei que eu tive que ler pra caramba aqui, mas a questão que eu quero trazer é... Cara, olha como é que é incrível essa linha de pensamento que ela toma. Simplesmente pelo fato de você falar, pra ela pensar, agir e observar.

**[07:00]** Então, isso que é o React na prática, tá? E você tem agentes que trabalham já nesse formato, você tem os modelos de A, dependendo de como que você trabalha, naturalmente eles já fazem assim, ou você pode pegar o modelo e fazer exatamente o prompt como eu coloquei para você ter esses tipos de resposta. O grande ponto é que é token pra caramba, mas você consegue entender muito melhor ainda a linha de raciocínio que ele utilizou para você ver se ele tomou realmente uma decisão certa aí nesse caso. Fechou? Então, espero que você tenha curtido essa parte aqui de React.

---

← [Identificando bugs na prática com ReAct](../m02-iniciando-com-prompt-engineering/fc06-m02-a15-identificando-bugs-na-pratica-com-react.md) · [Prompt Channing na prática com LangChain](../m02-iniciando-com-prompt-engineering/fc06-m02-a17-prompt-channing-na-pratica-com-langchain.md) →
