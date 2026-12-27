---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Fundamentos de IA Generativa"
modulo: "Aprofundando na IA e LLM"
aula: 11
titulo: "LayerNorm"
duracao: "04:07"
status: transcrita
conteudo_id: 16382
video_id: "18ba3969-93d3-4fc6-a3b0-06a4925822ae"
temas: []
---

# LayerNorm

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Fundamentos de IA Generativa](../fc05-fundamentos-de-ia-generativa.md) › [Aprofundando na IA e LLM](fc05-m05-aprofundando-na-ia-e-llm.md)

← [Positional encoding](../m05-aprofundando-na-ia-e-llm/fc05-m05-a10-positional-encoding.md) · [Pré treinamento](../m05-aprofundando-na-ia-e-llm/fc05-m05-a12-pre-treinamento.md) →

## Resumo da plataforma

### Estabilidade em Transformers profundos
Transformers empilham muitas camadas de atenção e feedforward, e isso torna o treinamento mais sensível à explosão de gradientes e à degradação do fluxo de informação entre layers. Nesse contexto, duas estruturas simples aumentam a robustez da arquitetura: Residual Connections e LayerNorm. Aqui, o ponto central não é redefinir atenção ou feedforward, já vistos antes, mas entender como essas camadas mantêm o sinal utilizável ao longo da profundidade do modelo.

### Residual Connections
Residual Connection cria um caminho direto para a informação de entrada atravessar uma camada sem depender exclusivamente da transformação aplicada nela. A operação é expressa por `output = x + f(x)`, em que `x` é a entrada original e `f(x)` é o resultado do processamento da camada. Isso permite que a camada aprenda modificações sobre o sinal original, em vez de precisar reconstruí-lo do zero. O efeito prático é um fluxo de informação mais contínuo e menos sujeito a degradação ao atravessar muitas layers.

### Intuição da soma entre entrada e saída
Somar a entrada com a saída processada preserva uma versão estável do dado original enquanto a rede aprende ajustes úteis sobre ele. Se a transformação `f(x)` for benéfica, ela complementa `x`; se não for, o caminho residual ainda mantém o sinal principal disponível para as próximas camadas. Essa estrutura reduz variações excessivas no percurso da informação e evita que camadas profundas destruam características importantes que ainda precisam ser propagadas.

### Efeito no backpropagation
Retomando o problema de gradientes já mencionado em arquiteturas profundas, o caminho residual também facilita a passagem do gradiente durante o backpropagation. Como existe um atalho aditivo entre entrada e saída, a atualização dos pesos não depende apenas de cadeias longas de transformações sucessivas. Isso torna o fluxo de gradiente mais fluido, preserva melhor informações relevantes e acelera a convergência do treinamento.

### LayerNorm
LayerNorm atua estabilizando a distribuição dos dados entre as camadas do Transformer. Em vez de alterar a lógica funcional da atenção ou do feedforward, ela controla a escala e o comportamento estatístico das ativações para que o processamento permaneça mais previsível ao longo da rede. O ganho prático é maior estabilidade numérica e menos desorganização no sinal que circula entre as layers, o que contribui para um treinamento mais confiável.

### Papel conjunto de Residual Connections e LayerNorm
Residual Connections e LayerNorm atacam aspectos complementares do mesmo problema. A conexão residual preserva e transporta informação através da profundidade; a normalização estabiliza como essa informação chega à próxima etapa. Juntas, elas tornam a arquitetura mais treinável e criam a base estrutural que permite escalar Transformers para LLMs com muitas camadas.

## Transcrição

**[00:00]** Fala galera, beleza? Dando sequência nessas camadas que eu incluo no meu Transformer pra conseguir fazer com que ele seja ainda melhor quando eu tô trabalhando a LLM. tem um último item que a gente tem aqui pra conversar antes da gente partir pra camada de pré-treinamento e pra camada de fine-tuning. Então, quando a gente tá falando dessas camadas pra deixar o Transformer mais robusto, tem duas coisinhas que a gente trabalha, que são mais simples, mas que é importante vocês saberem. A Layer Norm e a Residual Connections. Essas duas camadas, elas trazem uma segurança adicional pra gente por um problema que a arquitetura de Transformers possui. Quando a gente está falando do Transformer, ele vai trabalhar em várias camadas, beleza? Tem várias layers processando ali. A gente traz uma dificuldade de treinar por conta da explosão de gradientes, que a gente comentou lá atrás, e para a estabilidade no fluxo de informação que a gente tem entre as camadas, porque você tem várias informações trafegando entre as camadas.

**[01:01]** Para resolver isso, a gente usa o Residual Connections que vai fazer o que? Ele vai facilitar esse fluxo de informação e o Layer Normalization estabiliza a distribuição dos dados entre essas camadas e daí com isso você consegue diminuir um pouco essa entropia gerada. Então pense o seguinte, essa conexão residual que a gente está falando, o que ela está fazendo por trás? é como se ela tivesse uma informação e ela pulasse a camada para garantir a continuidade da informação. Então, a cada camada, imagina você ter uma camada de processamento ali, você coloca o dado de entrada, beleza? E soma ao dado de entrada a saída dessa camada. E daí a gente chama isso de intuição. É como se a gente estivesse falando o seguinte, ó, eu vou passar a informação original direto para a saída, mas também vou deixar essa camada modificar.

**[01:51]** Então, eu pego a informação de entrada e somo com a informação de saída. Com isso, eu tenho a informação de entrada ainda sendo perene, sendo propagada dentro dessa cadeia de processamento. Então, eu deixo a camada modificar, mas somo a entrada na saída. Com isso, eu tenho menos variação e vou começando a ter ainda a informação de entrada propagada para frente com mais com mais propriedades assim pode dizer então a fórmula disso é muito simples é a saída é igual a x que a entrada mais fx que é que foi processado e x que é a entrada entendeu então fx é a função processada com x então é tudo aquilo que você executou e x é a entrada então essa fórmula aqui é a fórmula que que garante que você vai continuar processando aquilo e guardando aquela informação então basicamente é isso tá gente o benefício que a gente traz dentro disso É porque a gente vai manter esse fluxo de gradiente mais fluido quando a gente tá fazendo backpropagation, porque pensa que a gente então processou, evoluiu, e eu tenho que passar essa informação tudo de volta. Eu preciso pegar toda a minha rede neural e levar isso embora de volta pra atualização.

**[03:10]** Então, isso ajuda muito no Sberg Propagation, ajuda a preservar, então, as informações, como eu falei, que são mais importantes e que não precisam ser transformadas, mas a gente dá espaço para que elas sejam. Então, você entendeu que a gente abre espaço, mas como eu coloco sempre na função esse dado, ele acaba sendo um dado forte que não fica toda hora mudando. Isso vai acelerar muito a convergência de treinamento, deixando mais fácil treinar uma LLM do que se você não tivesse esse tipo de estratégia. Agora, a gente vai entrar na parte de pré-treinamento e Fine Tuning, finalmente. Então, tudo isso que a gente falou foi só pra... Olha, como que eu deixo preparado a minha LLM, a minha arquitetura, a minha visão de software aqui, se a gente parar pra pensar, um software de ML. E... Agora a gente vai entrar na parte de como realmente preparar e treinar esse carinha que é pra ser o que a gente usa hoje pra virar um chat IPT ou assim por diante. Beleza? Vamos começar então a falar de pré-treinamento. Até já já!

---

← [Positional encoding](../m05-aprofundando-na-ia-e-llm/fc05-m05-a10-positional-encoding.md) · [Pré treinamento](../m05-aprofundando-na-ia-e-llm/fc05-m05-a12-pre-treinamento.md) →
