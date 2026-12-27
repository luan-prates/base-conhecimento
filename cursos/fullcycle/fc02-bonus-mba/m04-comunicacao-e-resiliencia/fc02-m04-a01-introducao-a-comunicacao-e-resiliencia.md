---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Bônus MBA"
modulo: "Comunicação e resiliência"
aula: 1
titulo: "Introdução a comunicação e resiliência"
duracao: "03:47"
status: transcrita
conteudo_id: 15392
video_id: "276a07c6-6aea-428e-8937-faebf2382c5d"
temas: []
---

# Introdução a comunicação e resiliência

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Bônus MBA](../fc02-bonus-mba.md) › [Comunicação e resiliência](fc02-m04-comunicacao-e-resiliencia.md)

← [Agora é sua vez](../m03-estudo-de-caso-uber/fc02-m03-a02-agora-e-sua-vez.md) · [Comunicação síncrona VS Comunicação assíncrona](../m04-comunicacao-e-resiliencia/fc02-m04-a02-comunicacao-sincrona-vs-comunicacao-assincrona.md) →

## Resumo da plataforma

## Comunicação entre sistemas e resiliência

Comunicação entre sistemas é uma decisão arquitetural que define como aplicações trocam dados, em que momento isso acontece e com quais garantias. Em sistemas grandes, essa escolha não é detalhe de implementação, porque perda, atraso ou processamento fora do tempo esperado mudam o resultado do negócio. Retomando o cenário do Uber, há fluxos em que perder um dado é inaceitável e outros em que algum atraso ou até alguma perda pode ser tolerado. A arquitetura precisa refletir essa diferença em vez de tratar toda integração da mesma forma.

### Resiliência orientada por requisitos de negócio

Resiliência é a capacidade de o sistema continuar funcionando dentro dos atributos de qualidade esperados, mesmo quando há falhas, lentidão ou indisponibilidade parcial. Ela depende diretamente da forma de comunicação adotada, porque protocolo, formato e mecanismo de entrega influenciam se uma informação pode ser perdida, duplicada, atrasada ou processada fora da janela necessária. Em vez de perguntar apenas “como integrar”, a pergunta correta é “quais falhas o negócio tolera e quais não tolera”. Esse raciocínio evita decisões técnicas desconectadas do impacto real no produto.

### Garantias de entrega e tempo de processamento

Garantia de entrega define o quanto a arquitetura consegue assegurar que uma mensagem ou requisição chegará ao destino e será tratada. Essa garantia nunca deve ser analisada isoladamente, porque o negócio também impõe restrições de tempo: algumas informações precisam ser processadas até um momento específico, enquanto outras podem esperar minutos, horas ou até dias. No cenário citado, isso significa distinguir eventos críticos, que não podem se perder, de informações cujo atraso é aceitável. Escolher comunicação sem considerar esse prazo produz sistemas tecnicamente funcionais, mas operacionalmente inadequados.

### Protocolo, formato de dados e ferramenta são decisões diferentes

Protocolo, formato de dados e ferramenta de comunicação resolvem problemas relacionados, mas não são a mesma coisa. O protocolo define como a troca acontece; o formato define como os dados são representados; a ferramenta implementa ou viabiliza esse fluxo em produção. Separar essas camadas é importante porque uma decisão correta em uma delas não compensa automaticamente uma decisão ruim nas outras. Resiliência surge da combinação adequada entre essas escolhas e o contexto em que serão usadas.

### O viés de escolher REST e HTTP por padrão

Muitos desenvolvedores associam API imediatamente a REST e comunicação imediatamente a HTTP, como se essa fosse a resposta natural para qualquer integração. Esse atalho mental simplifica a decisão, mas também esconde trade-offs de latência, acoplamento temporal, garantia de entrega e comportamento sob falha. REST/HTTP pode ser a melhor opção em vários casos, mas não deve ser tratado como padrão universal. A escolha correta depende do tipo de dado, da urgência do processamento e do risco aceitável para o negócio.

### Mensageria não garante resiliência sozinha

Usar mensageria não torna um sistema resiliente por definição. A ferramenta pode oferecer recursos importantes, mas o resultado depende de como filas, tópicos, persistência, retries e demais configurações foram ajustados para o problema real. Uma configuração inadequada pode transmitir falsa sensação de segurança, porque a equipe acredita ter resolvido a entrega apenas por ter adotado uma plataforma de mensagens. Resiliência exige verificar se a forma concreta de uso da ferramenta atende ao desafio específico.

### Trade-offs e adequação ao contexto

Toda escolha de comunicação envolve trade-offs entre simplicidade, garantia, tempo de resposta, tolerância a falhas e custo operacional. Não existe protocolo, formato ou ferramenta universalmente superior; existe adequação ao contexto. Em níveis mais altos de maturidade técnica, o valor está menos em decorar cada detalhe e mais em reconhecer quais opções existem e quando investigá-las. Esse repertório permite tomar decisões melhores diante de novos desafios arquiteturais.

## Transcrição

**[00:00]** Bom, pessoal, nesse vídeo aqui, né, nesse capítulo, a gente vai começar a falar sobre um assunto que é um dos assuntos, na minha opinião, mais importantes quando a gente tá falando em trabalhar com grandes sistemas, que é a parte de comunicação entre sistemas e resiliência. Nos dias de hoje, é impossível, tá, com que você crie grandes sistemas sem trabalhar com formatos de comunicação corretos, tá? No momento correto. O que a gente mais tem hoje é ferramenta, protocolo e tipos de informação que a gente quer mandar para as aplicações, né? No nosso caso, no estudo de caso do Uber, provavelmente, em diversos momentos ali, você tem que garantir que você não vai perder dado.

**[00:50]** Existe um momento que eventualmente você possa perder um dado ou outro. Eventualmente, você quer garantir que tal informação seja processada até um momento. Dependendo da situação, essas informações podem demorar para ser processadas, dependendo da situação, por dias. Agora, tudo isso só é possível se nós entendermos as possibilidades que a gente tem nos dias de hoje para trabalhar com tipo de dados de protocolos e formas e ferramentas de comunicação. E o porquê que tudo isso está muito ligado com a parte de resiliência? Porque dependendo do protocolo do dado e o contexto que você vai utilizar, você consegue garantir que essa informação não vai ser perdida e que a sua aplicação deva funcionar aceitando os atributos de qualidade e objetivos do negócio.

**[01:52]** Então, o grande ponto é que nós, hoje em dia, muitos desenvolvedores, quando a gente pensa em uma API, nós pensamos imediatamente em REST. Quando a gente pensa em comunicação, a gente acaba pensando no protocolo HTTP. Ou, quando a gente pensa em mensageria, às vezes a gente pensa em ferramentas, mas não necessariamente nós temos certeza que com a forma como a gente configurou as coisas, com a fer como a gente configurou as coisas, com a ferramenta naquele momento, se isso está realmente adequado para aquele desafio. Então, nesse capítulo aqui, eu quero passar para você um overview sobre formas de comunicação, sobre protocolos de comunicação e ferramentas que normalmente são utilizadas.

**[02:45]** Então, eu quero aqui abrir um leque de possibilidades, provavelmente muitas dessas ferramentas e protocolos você conheça, né? Alguns talvez não sejam tão conhecidos ou talvez você nunca tenha trabalhado, mas uma das coisas que eu acho é que quando a gente chega num certo nível na nossa carreira, a questão não é entender a especificidade de cada detalhe, né? De cada detalhe, não, de cada coisa. Mas sim saber que aquilo existe pra aquele contexto, pra que se chegar em algum desafio pra você, você pelo menos sabe, você pelo menos vai saber que existe aquela possibilidade. E aí você consegue parar, sentar, pesquisar e ver se faz sentido o projeto que você está trabalhando. Então vamos nessa, porque a gente tem bastante coisa para cobrir nesse capítulo, vai ser uma passada geral, mas é importante você se ligar que isso vai afetar diretamente na sua carreira, no dia a dia.

**[03:41]** Talvez, inclusive, ainda hoje, quando você esteja assistindo esse vídeo. Então, vamos nessa.

---

← [Agora é sua vez](../m03-estudo-de-caso-uber/fc02-m03-a02-agora-e-sua-vez.md) · [Comunicação síncrona VS Comunicação assíncrona](../m04-comunicacao-e-resiliencia/fc02-m04-a02-comunicacao-sincrona-vs-comunicacao-assincrona.md) →
