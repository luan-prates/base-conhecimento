---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Bônus MBA"
modulo: "Comunicação e resiliência"
aula: 7
titulo: "Protobuf VS Flatbuffers"
duracao: "10:45"
status: transcrita
conteudo_id: 15398
video_id: "54ad6517-36fe-4e01-8213-1df527ae25d6"
temas: []
---

# Protobuf VS Flatbuffers

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Bônus MBA](../fc02-bonus-mba.md) › [Comunicação e resiliência](fc02-m04-comunicacao-e-resiliencia.md)

← [Websockets vs SSE](../m04-comunicacao-e-resiliencia/fc02-m04-a06-websockets-vs-sse.md) · [Próximo passo](../m04-comunicacao-e-resiliencia/fc02-m04-a08-proximo-passo.md) →

## Resumo da plataforma

### Protocol Buffers e o arquivo `.proto`
Protocol Buffers usa um esquema explícito para definir a estrutura do payload binário. Esse esquema fica em um arquivo `.proto`, que descreve campos, tipos e organização da mensagem antes de qualquer dado trafegar. A vantagem central é transformar o contrato em algo forte e verificável, reduzindo ambiguidades comuns em integrações que aceitam variações informais de tipo. Retomando o fluxo interno entre sistemas já discutido, os dados deixam de ser JSON legível e passam a obedecer a uma definição formal de mensagem.

### Serialização binária e ganho de eficiência
Quando uma mensagem segue um `.proto`, o sistema serializa os dados em formato binário antes do envio. Esse binário tende a ser menor que JSON, o que reduz bandwidth e também o custo de transferência entre serviços. Além disso, a serialização costuma exigir menos CPU e contribui para menor latência em chamadas frequentes. Em comunicação interna, esse ganho aparece especialmente quando o volume de chamadas é alto e o payload circula o tempo todo entre backends.

### Debug e custo operacional do formato binário
O principal trade-off do binário é a perda de legibilidade direta. Não dá para abrir o payload no editor e inspecionar visualmente como se faz com JSON, então o debugging depende mais de tooling, objetos gerados e bibliotecas de suporte. Isso não torna o uso inviável, mas muda a ergonomia do desenvolvimento. O custo deixa de estar no tráfego e vai para a necessidade de ferramentas e disciplina de contrato.

### Evolução de esquema
O esquema do Protocol Buffers pode evoluir ao longo do tempo sem quebrar toda a comunicação, desde que essa evolução siga estratégias compatíveis com o contrato. Isso importa porque formatos de dados mudam: campos novos surgem, tipos podem precisar de ajuste e integrações amadurecem. O arquivo `.proto` vira o ponto de governança dessa mudança, em vez de deixar a compatibilidade implícita no código de cada serviço. Em ambientes distribuídos, essa capacidade reduz o risco de mudanças locais virarem falhas sistêmicas.

### Contrato forte entre quem envia e quem recebe
JSON frequentemente permite desvios práticos, como enviar um inteiro como string e ainda tentar “fazer funcionar” no consumidor. Em Protocol Buffers, essa flexibilidade informal diminui porque a mensagem precisa seguir o contrato definido. O efeito é menos divergência entre produtor e consumidor e menos erro de interpretação de payload. Retomando o cenário de processamento interno, o dado agora não é apenas transportado: ele é validado pela própria estrutura do esquema.

### Uso conjunto com gRPC
gRPC já foi apresentado como interface síncrona eficiente entre backends; aqui o ponto novo é a combinação entre transporte e payload. Quando gRPC usa mensagens binárias definidas por Protocol Buffers, o ganho não vem só do HTTP/2, mas também da compactação e da serialização estruturada do conteúdo. Essa combinação reduz overhead de rede e de CPU ao mesmo tempo. Por isso, ela aparece com frequência em comunicação interna de alta escala.

### FlatBuffers e leitura sem desserialização completa
FlatBuffers também trafega dados binários, mas muda o mecanismo de leitura. Em vez de desserializar o conteúdo inteiro para montar um objeto em memória, ele organiza o buffer com offsets que permitem acessar partes específicas diretamente. O consumidor consulta o buffer sob demanda e lê apenas o trecho necessário. Isso elimina a desserialização completa e reduz tanto uso de memória quanto trabalho de CPU.

### Acesso por offsets e leitura on demand
Offsets funcionam como referências de posição dentro do buffer. Se o consumidor precisa apenas do campo `nome`, ele consulta a posição correspondente e lê só aquele trecho, sem materializar todos os demais campos. Esse modelo é valioso quando a mensagem contém muitos dados, mas cada operação usa apenas uma fração deles. O benefício prático é evitar carregar e converter informação que não será usada.

### Menor uso de memória e latência extrema
Em JSON e também em Protocol Buffers, a leitura normalmente envolve carregar o conteúdo e desserializar para alguma estrutura de objeto. FlatBuffers reduz esse caminho porque o dado permanece no buffer e é acessado diretamente. Isso favorece cenários em que a latência precisa ser mínima e o consumo de recursos precisa ser muito controlado. O ganho aparece mais em sistemas sensíveis a tempo de resposta do que em integrações comuns de negócio.

### Complexidade maior e casos de uso específicos
A eficiência do FlatBuffers vem com uma complexidade de uso maior do que a do Protocol Buffers. A navegação por offsets, a organização hierárquica do buffer e a dependência de bibliotecas tornam o modelo menos conveniente para o dia a dia de integrações comuns. Por isso, sua adoção tende a se concentrar em casos específicos, especialmente engines de jogo e comunicação interna de games, onde estado, pontuação e eventos precisam circular com latência baixíssima. Nesses contextos, o custo extra de implementação se justifica pelo desempenho extremo.

## Transcrição

**[00:00]** e agora pessoal a gente tem que falar de protocolo em si mas quando a gente está falando vamos dizer assim de payload em si e aqui eu quero discutir deixa eu colocar aqui protocolos payload aqui nesse caso e aqui eu quero discutir um cara que novamente poucas pessoas acabam conhecendo e normalmente ele é utilizado junto ao gRPC, mas ele não precisa ser utilizado necessariamente junto com o gRPC, que é o famoso protocol buffers, tá? Ou o proto buff. Legal? O protocol buffers,ers foi criado na Google e basicamente você define o esquema desse cara num arquivo .proto.

**[00:55]** Ou seja, esse tipo de arquivo ele meio que vai definir como que é o estilo do dado que você vai trafegar. E o que acontece no meio dessa história? Quando o seu sistema vai trabalhar com protocol buffer, ele lê esse esquema, nesse arquivo .proto, e ele pega baseado nesse esquema e serializa esse dado num formato binário. Ok? E daí quando você vai mandar essa informação de um sistema para o outro, esse binário é muito menor do que um JSON, a serialização é muito mais rápida, né? E a transferência de dados acaba sendo menos custosa. Você gasta menos bandwidth, você consegue mandar os dados com uma latência menor e você usa menos poder computacional para a parte de serialização.

**[01:48]** Então, quando a gente está falando em performance aqui de forma geral, quando você está trabalhando com protocol buffers, é uma solução muito, mas muito mais rápida do que você trafegar dados como um JSON. Tem desvantagem? Você não vai conseguir abrir um arquivo binário no seu VS Code e ver o que tem dentro. Então você, nas suas ferramentas, na forma como você trabalha, você tem um jeito ali um pouco mais específico de debugar. É mais difícil de debugar? Na prática, eu não acredito que seja tão mais difícil. É que no JSON a gente faz muita coisa no olhômetro, no protocol que seja tão mais difícil. É que no JSON a gente faz muita coisa no olhômetro, né? No protocol buffers, não. Você faz isso baseado num objeto, que daí ele gera um arquivo. É basicamente isso que acontece. Mas é muito mais rápido e normalmente é utilizado em conjunto com o gRPC, tá?

**[02:37]** Então, o gRPC, ele transporta os dados via HTTP2, que é bem mais rápido do que a HTTP1, mas o payload ainda que é enviado, ele é um arquivo binário, e daí a coisa fica cada vez muito mais rápida. A grande sacada aqui é que esse esquema, ele pode ser evolutivo. Então, eu consigo ir mudando ao longo do tempo esse esquema aqui, sem gerar um prejuízo muito grande, porque eventualmente a gente quer mudar o formato do dado, o tipo da informação, então tem diversas estratégias que você consegue trabalhar nesse arquivo ponto-pronto. É legal, o que eu gosto bastante dessas abordagens, é que às vezes quando a gente está trabalhando com o JSON, a gente, ah, vou mandar e daí você manda um inteiro com uma string e coisas desse tipo e r gente, ah, vou mandar, e daí você manda um inteiro com uma string e coisas desse tipo, e raramente a gente tem um contrato muito forte, né? Quando você tá trabalhando com esses protocolos, não tem muito o que fazer. Você tem que seguir exatamente o que tá definido naquele contrato.

**[03:38]** É bom porque todo mundo tá falando sempre da mesma forma. Você vai ter menos problema com quem envia e com quem recebe, como muitas vezes acontecem com o formato JSON. Mas, novamente, não é algo que você bate no olho. Se você precisa fazer comunicação interna entre sistemas, principalmente internas, onde não vai ter usuário final ali, usuário mexendo ali nessas comunicações, um sistema manda uma solicitação pra processar um relatório, que manda o relatório pra um lado e que faz um processamento pro outro. Cara, trabalhar com protocol buffers nesse tipo de coisa vale muito, muito menos a pena, tá? Então, né, tem uma curvinha aí de aprendizagem pra você conseguir aprender a trabalhar com ele, mas aquela história, às vezes a gente acha que é difícil porque a gente tá acostumado já com HTTP e JSON e REST e etc.

**[04:28]** Talvez se você tivesse começado na sua carreira já com protocol buffers, eventualmente você ia achar o REST às vezes até mais complicado. Então a gente tem que tomar um pouco de cuidado com esses tipos de coisa, tá? E aqui por último, eu quero trazer uma outra opção que ela não é tão popular, mas ela é muito eficiente e ela é muito rápida, mas tem coisas, mas normalmente são usados para cases mais específicos. Um desses caras aqui é chamado de Flat Buffers, tá? O que é um Flat Buffer no final das contas? O Flat Buffer é uma forma de você conseguir também trafegar dados binários, tá? Também foi feito lá na Google, tá? Mas a diferença é que não há serialização na...

**[05:20]** Não há deserialização, deserialização deserialização na leitura o que que isso significa? toda vez que eu mando um JSON o meu programa que vai ler e vai dar um pra pegar o nosso JSON e transformar ele num objeto, a gente usa CPU porque a gente tá deserializando a gente tá pegando um texto e convertendo esse cara em objeto. E isso gasta CPU. Quando eu estou trabalhando com protocol buffer, mesma coisa, apesar de ser um arquivo binário e a deserialização ser mais rápida, ainda assim há deserialização. Por quê? Porque eu estou pegando um dado, carregando esse dado na memória e deserializando.

**[06:07]** O JSON, mesma coisa. Eu pego o JSON inteiro, se for gigante, carrego na minha memória, ou seja, ocupo a minha memória e daí deserializo. O FlatBuffers é diferente. Por quê? Ele manda um buffer de dado e dentro desse buffer ele tem o quê? Ali no final das contas, ele tem offsets e os dados. Então o que isso significa? Significa que quem vai ler esse cara, não precisa carregar tudo na memória de uma vez e disserializar. O que ele faz é, eu recebo essa informação, eu coloco o buffer na biblioteca que eu vou trabalhar e eu falo, eu quero pegar o nome. Aí ele sabe, opa, o nome está na posição 20.

**[06:54]** Então eu sei que da 20 até ali é uma string, então eu retorno aquilo. Ou seja, eu não precisei carregar os dados na memória. Eu simplesmente fui naquele local onde aquele buffer está me apontando e lendo só aquele pedaço que eu preciso. Ou seja, não existe deserialização. Eu vou, pego o dado on demand dentro de um buffer. Isso é muito bom por quê? Porque muitas vezes a gente quer ler um campo e a gente recebeu 10 campos. Mesmo que seja com protocol buffer, você vai ter que carregar o objeto inteiro na memória, deserializar, gerar seu objeto pra conseguir pegar apenas um campo. No caso do flat buffers, tá tudo lá, mas se eu quero aquele campo, eu vou direto naquele offset, pego só aquele dado daquele campo e não precisei carregar o resto na minha memória. Ou seja, é binário, é super leve, eu não preciso deserializar e eu tenho acesso ao buffer da informação diretamente sem precisar fazer essa deserialização, todo esse processo que a gente acaba trabalhando.

**[08:02]** Normalmente, a extensão do esquema desse cara é chamado de FBS. todo esse processo que a gente acaba trabalhando, tá? Normalmente, a extensão, né, do esquema desse cara é chamado de FBS. Agora, por que que esse cara não é tão conhecido, ele não é tão utilizado no dia a dia como muita gente acaba falando? E na realidade não é tão utilizado quanto o Protocol Buffer também. Mas por quê? Esse cara, ele acaba sendo, de forma geral, um pouco mais complexo, já que o protocol buffer, que é binário, a gente lê o arquivo inteiro de serializa, acaba sendo um pouquinho mais chato do que o Leon Jason, o flat buffers acaba sendo, entre aspas, um pouquinho ainda pior. Não estou dizendo que é difícil, eu já trabalhei com flat buffers, não acho difícil, mas ele tem uma peculiaridade, ele é um pouquinho mais chatinho, porque você tem que ter uma hierarquia, uma árvore conforme você vai achando esses offsets. Não é difícil, tem um monte de biblioteca pronta pra isso, mas é o que é. Agora, normalmente isso é muito recomendado quando você precisa fazer uma comunicação com um tempo real muito grande, né?

**[09:07]** Ou seja, a sua latência tem que ser mínima, né? Tem que usar pouco recurso computacional pra você trabalhar. E aonde que muita gente acaba utilizando aí o Flat Buffers? Games, galera. Hoje em dia, né? Sabe, pessoas têm que mandar mensagem, têm que contabilizar ponto, têm que conseguir pegar informação daquele cara, do outro, e tem toda essa comunicação interna pros games funcionarem e tudo isso, cara, normalmente o Flat Buffers é muito utilizado pra esse tipo de coisa, tá? Então, a grande sacada é, ele trabalha com buffers, você acessa esse cara diretamente, sem precisar ler inteiro, e quando você precisa realmente baixíssima latência, né?

**[09:57]** Engine de jogo, cara, é um exemplo assim muito clássico, tá? Para você conseguir trabalhar. Então, se você quer fazer processamento de dado, de estado, de como está tal situação naquele momento, você lê aquele buffer, pega só aquela informação que você precisa e acaba carregando. Então, aqui a gente tem algumas formas de a gente trabalhar com maneiras de comunicação síncrona, assíncrona, com todas as variedades que a gente pode ter. Tem outros protocolos, tem outras formas de trabalhar e etc., com certeza. Mas nos dias de hoje, isso que eu acabei de passar é o mínimo que você precisa saber, pelo menos que existe, para você conseguir sentar em qualquer mesa e começar a discutir possibilidade de comunicação entre sistemas. Então, eu acho que esse aí é o grande ponto.

---

← [Websockets vs SSE](../m04-comunicacao-e-resiliencia/fc02-m04-a06-websockets-vs-sse.md) · [Próximo passo](../m04-comunicacao-e-resiliencia/fc02-m04-a08-proximo-passo.md) →
