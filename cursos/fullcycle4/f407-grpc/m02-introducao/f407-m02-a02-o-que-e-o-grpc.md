---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "gRPC"
modulo: "Introdução"
aula: 2
titulo: "O que é o gRPC"
duracao: "07:16"
status: transcrita
conteudo_id: 15693
video_id: "1f519ea0-baf4-45bb-9a1a-f385c5bc6ab1"
temas: []
---

# O que é o gRPC

[Full Cycle 4.0](../../00-full-cycle-4.md) › [gRPC](../f407-grpc.md) › [Introdução](f407-m02-introducao.md)

← [Introdução](../m02-introducao/f407-m02-a01-introducao.md) · [Por que utilizar o gRPC?](../m02-introducao/f407-m02-a03-por-que-utilizar-o-grpc.md) →

## Transcrição

**[00:00]** Bom pessoal, acho que a melhor forma de nós começarmos o nosso estudo é primeiro falando sobre o significado do nome de RPC ou de RPC, de onde que vem esse nome de RPC. De RPC nada mais é do que a sigla para G, Remote Protocol Calls. Então beleza, nós temos o RPC, que é Remote Protocol Calls, mas nós temos aí também um G que parece que está perdido, que não está associado a nenhuma palavra. Daqui a pouco nós falaremos sobre ele. Mas primeiro, vamos entender o que é RPC, caso você nunca tenha ouvido falar sobre isso. RPC nada mais é do que um padrão de comunicação, e nesse padrão de comunicação nós temos um sistema executando uma aplicação que faz uma chamada a um procedimento, e esse procedimento é uma função, um método, porém ao invés daquele método ser executado localmente, naquela máquina, naquele processo, ele na verdade será executado em uma máquina diferente.

**[00:51]** A ideia aqui é que a complexidade de rede seja abstraída. Então ao invés de você explicitamente criar um HTTP client, ou abrir um socket, ou seja lá o que for, você vai simplesmente invocar uma função como se fosse uma função implementada ali na sua própria aplicação, no próprio client, tá? Mas, na verdade, o que acontece por trás dos panos é que quando você invoca aquela função, uma mensagem é criada, ela é enviada através da rede, ela é recebida por uma outra aplicação, por um outro processo, rodando em uma outra máquina. Essa mensagem é então processada e uma resposta é enviada de volta para a aplicação que fez a chamada. Então sempre que você ouvir RPC, lembre-se disso.

**[01:40]** A ideia é que a gente abstraia a complexidade de rede. Você vai ter a sua aplicação ali com várias chamadas a várias funções locais a vários métodos locais seja lá qual for a linguagem mas você pode ter uma dessa chamada sendo na verdade uma chamada remota sendo um arpc beleza e nós temos que a utilização desse desse padrão de comunicação é muito útil em sistemas distribuídos, porque nós queremos uma forma simples de nos comunicarmos. Então nós temos atualmente os micro serviços que têm se tornado cada vez mais populares, cada vez mais comuns. Então implementações de RPC nos auxiliam porque nós precisamos que os vários componentes, os vários microserviços que compõem toda a nossa aplicação se comuniquem de uma forma fácil, de uma forma simples e de uma forma eficiente.

**[02:34]** RPC não é algo novo, tá? RPC não é uma ideia nova, um conceito novo. Na verdade, já é antigo. Nós temos ferramentas antigas que implementavam o RPC, ferramentas bastante conhecidas na época, como por exemplo o WCF da Microsoft. Eu já trabalhei inclusive em empresas que utilizavam esse WCF, era bastante comum, porém a própria Microsoft agora recomenda que todo mundo utilize o GRPC quando for necessário utilizar, né, RPCs em geral, beleza? Então, vamos agora falar um pouquinho sobre história. O gRPC foi criado em 2015 pelo Google. E essa é uma informação interessante e importante, porque esse ano aqui não é um ano qualquer, tá? O ano de 2015 foi o ano em que o HTTP versão 2 foi lançado.

**[03:25]** Então, no ano em que foi disponibilizado o HTTP 2, o Google também criou esse projeto do GRPC. Porque eles tinham como objetivo substituir o Stub. O Stub era uma implementação de RPC interna ali do Google. Então, eles tinham essa infraestrutura, essa implementação para todas as suas chamadas remotas, para todas as suas necessidades de RPC, porém agora com o surgimento do HTTP2, que trazia muitas vantagens, principalmente quando nós falamos sobre eficiência, eles quiseram criar uma nova implementação de RPC para atendê-los e agora já utilizando somente o HTTP versão 2.

**[04:11]** E para isso, eles trabalharam em conjunto com o CNCF, que é o Cloud Native Computing Foundation, que faz parte do Linux Foundation e é uma fundação sem fins lucrativos, e eles promovem tecnologias nativas da nuvem. E esse CNCF estabeleceu alguns princípios que guiaram todo o projeto. E um desses princípios é que o gRPC deveria ser uma ferramenta gratuita e aberta. Então o código deveria ser aberto, deveria ser disponibilizado para toda a comunidade. Isso é importante nós dizermos, tá? Porque todas as pessoas, ou a maioria das pessoas, associam esse G do gRPC com o Google, porque foi criado pelo Google. E talvez a ideia de colocar esse G tenha sido inicialmente por causa do Google, mas eles já tinham desde o princípio a ideia de que esse projeto seria eventualmente open source e seria gratuito e estaria nas mãos da comunidade.

**[05:13]** Então eles não quiseram associar o G com o Google, apesar de provavelmente ter sido essa a ideia inicial. ter sido essa a ideia inicial. Se nós darmos uma olhada aqui no repositório da implementação do gRPC em C++, nós temos um documento que mostra todo o significado ou os significados que o G tiveram de acordo com as releases. Então em cada release eles dão um significado diferente para a letra G. Na release 1.0 nós temos que o G significa gRPC. Beleza. O significado diferente para a letra G. Na release 1.0, nós temos que o G significa GRPC. Beleza, o significado de G é de GRPC. Na release 1.1, G significa good ou bom, na versão 1.2 significa green e assim por diante.

**[05:59]** Então, nós temos aqui a lista de todos os significados de G. Acabou que esse G virou uma brincadeira. Então, não cometa esse engano, não diga que o G significa Google, porque na verdade não existe essa informação em lugar nenhum quando nós olhamos a documentação oficial. No código, na implementação, nós temos um significado para cada release e quando nós damos uma olhada aqui na seção de perguntas e respostas da documentação recente, tá? Da documentação oficial do GRPC nós temos uma pergunta aqui o que o GRPC significa? Qual o significado dessa sigla? E ele mostra aqui o G é de GRPC, o R é de Remote o P de Procedure e o C de Calls Claro, então acabou que virou uma brincadeira, não tem um significado único, é simplesmente Claro, então acabou que foi uma brincadeira Não tem um significado único É simplesmente GRPC, tá bom?

**[06:47]** E dessa forma nós concluímos aí essa aula Foi simplesmente para nós entendermos o que significa esse nome E também para nós já falarmos sobre RPC, tá? A ideia não é nós aprofundarmos nos conceitos de RPC Toda a ideia de RPC vai ficar mais clara À medida que nós evoluirmos aqui com o curso E que nós criarmos alguns exemplos. Então não se preocupe caso ainda tenha ficado um pouco abstrato para você, porque logo logo você já vai entender muito melhor.

---

← [Introdução](../m02-introducao/f407-m02-a01-introducao.md) · [Por que utilizar o gRPC?](../m02-introducao/f407-m02-a03-por-que-utilizar-o-grpc.md) →
