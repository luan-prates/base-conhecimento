---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "gRPC"
modulo: "Introdução"
aula: 4
titulo: "HTTP 1.1 vs HTTP 2"
duracao: "09:20"
status: transcrita
conteudo_id: 15695
video_id: "323a786c-944b-4429-a646-894d59288deb"
temas: []
---

# HTTP 1.1 vs HTTP 2

[Full Cycle 4.0](../../00-full-cycle-4.md) › [gRPC](../f407-grpc.md) › [Introdução](f407-m02-introducao.md)

← [Por que utilizar o gRPC?](../m02-introducao/f407-m02-a03-por-que-utilizar-o-grpc.md) · [Benchmarking - HTTP 1.1 vs HTTP 2](../m02-introducao/f407-m02-a05-benchmarking-http-1-1-vs-http-2.md) →

## Transcrição

**[00:00]** Bom pessoal, já falei pra vocês que o HTTP versão 2 é um dos motivos pelos quais o GRPC é uma ferramenta tão poderosa e tão performática, tão eficiente. Mas nós ainda não entramos em detalhes e não entendemos ainda o que deixa o HTTP 2 melhor do que o HTTP 1. Então nós falaremos aqui nessa aula sobre algumas dessas diferenças. Começando aqui pelo formato binário. No HTTP 1 nós temos o formato de texto e agora no HTTP 2 nós trabalhamos somente com o formato binário, o que deixa as nossas mensagens muito mais compactas, muito menores e facilita também no momento de ler e escrever um data frame, por exemplo, que compõe as nossas mensagens HTTP. Além disso, nós temos aqui o fator da multiplexação.

**[00:46]** E para nós entendermos multiplexação, nós precisamos relembrar aqui alguns conceitos relacionados ao protocolo TCP, mas vai ser coisa simples e rápida. Nós precisamos nos lembrar que sempre que nós vamos começar aqui uma troca de mensagens entre cliente e servidor utilizando o protocolo TCP na camada de transporte, que é o que acontece sempre que nós falamos em HTTP. O HTTP é o protocolo da camada de aplicação no mais alto nível, o TCP está no nível inferior e trabalha ali na camada de transporte. Sempre que vai acontecer essa troca de mensagens, essa troca de informações, é preciso que seja estabelecido primeiro uma conexão. Então toda troca de mensagens utilizando o protocolo TCP acontece através de uma conexão, precisamos abrir uma conexão. E o processo de estabelecer uma conexão envolve três passos que nós conhecemos como handshake.

**[01:40]** O primeiro passo é o cliente envia um pacote de sincronização para o servidor dizendo que ele deseja estabelecer uma conexão. Caso o servidor receba e esteja apto a estabelecer aquela conexão, ele vai enviar um ACK, um ACK Knowledge, dizendo, beleza, podemos aqui estabelecer essa conexão sem nenhum problema. Logo depois, quando o cliente recebe essa confirmação, ele envia uma confirmação de que ele recebeu a confirmação, tá? Que é o último passo, ele vai enviar aqui esse pacote de acknowledge e a partir desse momento, de fato, começa ali a troca de informações. E esse handshake acontece para toda e qualquer conexão estabelecida entre duas máquinas. Sempre vai acontecer esse handshake.

**[02:27]** Bom, mas o problema que nós temos, ou que nós tínhamos anteriormente, é que sempre que nós precisávamos de enviar uma requisição HTTP, nós não conseguíamos enviar múltiplas requisições HTTP na versão 1, utilizando uma única conexão. Então, nós precisávamos abrir a conexão, enviar a mensagem, esperar receber a resposta, para então enviar uma outra requisição. Claro que isso não é nada performático. Para isso, nós poderíamos aqui ter uma melhoria de desempenho se nós utilizássemos várias conexões, que é o que o seu navegador faz. Então, quando você acessa uma página web, ele vai acessar vários recursos, mas ele vai abrir também várias conexões. É claro que existe um limite.

**[03:14]** Caso você tenha vários recursos que você esteja desejando acessar, ele vai abrir ali 8 ou 10 conexões, por exemplo, e se houver mais recursos, essas requisições HTTP precisarão esperar até que uma conexão seja liberada. Então nós temos aqui esse probleminha na versão 1 do HTTP. Porém, com a versão 2, agora nós já não temos mais esse problema, nós temos o que nós chamamos de multiplexação, que é a utilização de uma única conexão para várias chamadas paralelas. E o que possibilita isso é justamente a utilização do formato binário, que possibilita um controle sobre todas essas requisições paralelas utilizando a mesma conexão.

**[04:01]** Também não sei muitos detalhes sobre essa implementação, é algo mais técnico, não vou entrar aqui muito a fundo nisso, mas saiba que o HTTP2 oferece essa possibilidade, com uma única conexão, sem precisar fazer vários handshakes, criar várias conexões, você consegue enviar vários requests em paralelo. Beleza? Esse daqui é um fator muito importante que contribui para uma maior eficiência do protocolo HTTP. Nós temos em seguida a compressão de cabeçalhos utilizando esse HPEC. Bom, vamos dar uma olhada aqui em um cabeçalho de exemplo, tá? Peguei aqui uma mensagem HTTP e retirei a parte do payload, a parte de data, deixei aqui somente a parte de metadata, somente os cabeçalhos.

**[04:51]** Bom, nós estamos aqui fazendo uma requisição post, utilizando o método post no path API resource 1, utilizando o HTTPS, temos o authority aqui que é example.com accept, temos o nosso token bear, nosso token JWT e temos alguns cookies, content type e assim por diante mas observe que todos ou muitos desses headers aqui, desses cabeçalhos eles não vão se alterar, o esquema não vai se alterar nas próximas requisições quando eu precisar por exemplo do recurso 2 o esquema vai continuar sendo HTTPS. Authority vai ser o mesmo. Estou trabalhando aqui com uma API REST, portanto, a Application JSON permanecerá como sendo aqui o formato aceito.

**[05:37]** Autorização, o token vai ser o mesmo, pelo menos por várias requisições, até que ele expire. Cook vai permanecer também o mesmo. Então, nós temos muita informação, muitos dados que não vão se alterar de uma requisição para outra. Então, enquanto nós estamos navegando ali no nosso site, por exemplo, muitos desses cabeçalhos permanecerão sempre os mesmos. Inclusive, a parte de cookies aqui que pode conter várias informações. A mesma coisa para o token. sempre os mesmos inclusive a parte de cookies aqui que pode conter várias informações a mesma coisa para o toque né você pode ter ali um toque em JWT relativamente grande e isso você está enviando sempre através da rede aumentando a sua latência o que torna a navegação da sua aplicação muito menos eficiente bom esse nós então quando enviássemos a próxima requisição, nós enviássemos somente aqueles cabeçalhos que se alterem?

**[06:29]** Então agora eu estou solicitando ainda um recurso 2, eu estou realizando um método de post, então na verdade eu não estou solicitando, eu estou criando, eu estou adicionando um novo recurso. Aqui em esquema, não mudou nada, aut, autores não mudou, não mudou nada, mudou somente o content length e é claro, o conteúdo da mensagem de fato. E é isso o que acontece no protocolo HTTP2, todas essas informações, esses cabeçalhos que se repetem, eles não são enviados, não são enviados dessa forma, porque é mantido aqui na conexão uma tabela com todos os cabeçalhos enviados dessa forma, porque é mantido aqui na conexão uma tabela com todos os cabeçalhos enviados anteriormente, todas as informações enviadas anteriormente nessa parte de headers e quando um cabeçalho se repete, é enviado somente o índice dessa tabela, o que deixa o nosso payload, o que deixa aqui a nossa mensagem muito menor, muito mais compacta.

**[07:25]** Isso vai acontecer durante todo o ciclo de vida da conexão. Certo? Então agora nós já entendemos como a compressão de cabeçalhos pode nos ajudar. Então temos essa parte de não enviar novamente os mesmos cabeçalhos, mas além disso há também uma compressão de fato das informações que são enviadas. Além disso, além da utilização desse algoritmo, desse HP, nós temos por fim o server push. Nada mais é do que uma forma de o servidor enviar para o cliente mais coisas além do que ele pediu. Vou dar um exemplo. Imagina que você esteja navegando em um site web e o servidor vai retornar uma página HTML. Dentro dessa página HTML existem referências a arquivos CSS e arquivos JavaScript, o que é normal.

**[08:16]** Mas primeiro o browser precisa receber aquele arquivo HTML, ler o arquivo HTML, fazer o parse, identificar que existem aqueles imports, que existem aqueles arquivos CSS e arquivos JavaScript, então fazer a solicitação desses arquivos. O que acontece no protocolo HTTP2 utilizando o server push é que quando o navegador solicita aquela página web, aquela página HTML, o servidor, se ele quiser, já pode mandar, já pode retornar os arquivos CSS e os arquivos JavaScript. Dessa forma, o navegador não precisa ficar fazendo o parse primeiro para depois enviar uma requisição de cada um dos arquivos, ele já recebe tudo de uma única vez através de server push, certo?

**[09:02]** Então nós temos aqui todas essas quatro características, existem mais como eu já mencionei, mas nós vamos parar por aqui, porque já deu pra entender eu acho, ou já deu pra te convencer que o HTTP2 realmente é melhor do que o HTTP1 quando nós falamos em eficiência em performance.

---

← [Por que utilizar o gRPC?](../m02-introducao/f407-m02-a03-por-que-utilizar-o-grpc.md) · [Benchmarking - HTTP 1.1 vs HTTP 2](../m02-introducao/f407-m02-a05-benchmarking-http-1-1-vs-http-2.md) →
