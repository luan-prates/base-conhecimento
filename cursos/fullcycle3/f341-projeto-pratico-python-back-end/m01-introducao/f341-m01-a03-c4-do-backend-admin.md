---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Projeto prático - Python ( Back-end )."
modulo: "Introdução"
aula: 3
titulo: "C4 do backend admin"
duracao: "04:53"
status: transcrita
conteudo_id: 12293
video_id: "f12880b2-817d-401d-9a03-0190855648a3"
temas: []
---

# C4 do backend admin

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Projeto prático - Python ( Back-end ).](../f341-projeto-pratico-python-back-end.md) › [Introdução](f341-m01-introducao.md)

← [Contexto codeflix](../m01-introducao/f341-m01-a02-contexto-codeflix.md) · [Apresentando nossa API](../m01-introducao/f341-m01-a04-apresentando-nossa-api.md) →

## Transcrição

**[00:00]** Então, pessoal, agora a gente vai entender um pouco, com mais detalhes, sobre esse nosso back-end admin. Então, a gente pode olhar aqui, esse é o nosso C4, o diagrama C4 de todo o nosso sistema, e o C4 tem essa característica, que você pode dar um zoom em componentes específicos e ver mais detalhes. Então, é como se a gente estivesse agora, vindo aqui, e dando um zoom no nosso back-end admin do catálogo de vídeos, tá bom? E eu tenho um outro diagrama aqui dele, com mais detalhes, então você percebe aqui, que a gente tem o CodeFlix, o nosso sistema, o grande sistema, digamos assim, e dentro dele a gente tem aqui, olha só, o back-end, o admin catálogo de vídeos, que a gente vai implementar, e todos os detalhes também, todos os componentes que interagem com ele de certa forma.

**[00:46]** Então, aqui a gente tem o nosso front-end, que é a aplicação que o nosso administrador, por exemplo, estaria utilizando, a gente vai ter também o nosso encoder de vídeos, que vai ser responsável justamente por receber um novo vídeo, um arquivo cru de vídeo, por exemplo, mp4, e codificar esse arquivo para mpeg-, que é um formato específico para streaming. Esse formato quebra o seu vídeo em vários segmentos, então esse seu vídeo, ao invés de ser um grande arquivo, ele vira vários e vários pequenos arquivos, o que facilita com que você possa fazer um streaming daquele, por exemplo, para o seu cliente, através do navegador, tá bom? Então, a ideia é que esse nosso front-end vai fazer uma requisição HTTP, por exemplo, aqui para a nossa aplicação, beleza? E a grande maioria das operações são operações crudes mesmo, pensa em criar uma nova categoria, ou criar um novo cast member, um novo ator, atriz, o elenco de um certo vídeo, criar o próprio novo vídeo, e aí coisas como editar, buscar, ler, filtrar, tudo isso também são operações que a gente vai poder fazer através dessa API.

**[01:49]** Então, ela vai ser uma API REST, tá bom? Utilizando esses padrões, e uma funcionalidade específica dela é justamente que quando um novo vídeo é cadastrado, a gente vai gerar um novo evento, que vai ser enviado para essa fila que tá aqui, o Videos Converted, desculpa, o Videos New, perfeito? Então eu vou dizer, olha, o novo vídeo foi criado, esse evento é enviado para essa fila e é consumida pelo nosso encoder de vídeos. Então ele recebendo esse novo evento, sabendo que, olha, o novo vídeo foi criado, ele vai começar a fazer a codificação desse vídeo de maneira assíncrona, e quando essa codificação é terminada, esse mesmo sistema, o encoder de vídeos, que a gente não tá implementando aqui, beleza? Esse sistema é como se já existisse, é um serviço que já existe, ele vai mais uma vez enviar para a nossa fila, só que agora o evento de Video Converted, ou seja, eu terminei de converter esse vídeo.

**[02:38]** E aí sim a nossa aplicação pode então, por exemplo, dizer que aquele vídeo está disponível para ser assistido através de um streaming. E aí a gente tem outros componentes aqui, a gente vê, por exemplo, que o nosso sistema principal, ele vai interagir via SQL, claro, com o banco de dados MySQL, que vai ser justamente o banco que vai armazenar os dados do nosso catálogo. Ou seja, os títulos do vídeo, quem é o elenco do vídeo, quais são as categorias que a gente tem, quais são os gêneros que a gente tem, ou seja, todos esses dados que fazem parte da nossa aplicação, do nosso domínio, vão estar sendo armazenados nesse banco de dados MySQL. E a gente também tem aqui um outro componente, que é o nosso bucket de vídeos, que nesse caso a gente vai utilizar o Google Cloud Storage, mas eu quero ressaltar um ponto que eu falei lá na introdução, que o Google Cloud Storage, ele é um detalhe, a gente poderia estar utilizando qualquer outro serviço de bucket de armazenamento online, nesse caso, no curso aqui, a gente vai utilizar o Google Cloud, mas você vai ver que quando a gente chegar nessa etapa, a gente vai construir o nosso sistema de uma maneira que não faça tanta diferença se eu estou utilizando o Google Cloud, ou se eu quero só colocar um novo componente aqui e utilizar, na verdade, a AWS, porque a gente vai criar interfaces bem definidas para interagir com esse provedor, e isso faz com que a nossa aplicação seja, não escalável, mas que ela possa ser facilmente alterada, que ela fique desacoplada a esses detalhes, como, por exemplo, apenas um provider.

**[04:01]** Então esse bucket que está aqui, ele vai servir para armazenar os nossos vídeos no formato bruto, então quando o nosso cliente enviar um vídeo para fazer o upload de um vídeo para o nosso sistema, ao invés de armazenar esse vídeo bruto no nosso banco de dados, a gente vai armazenar no nosso Cloud Storage. E futuramente, um outro componente que vai ser adicionado aqui, vai ser o Kafka Connect, ele vai basicamente replicar esse nosso banco de dados, vai fazer uma busca nele, basicamente vai copiar todos os dados dele e enviar para um outro sistema, que é o Elasticsearch, que a gente viu lá no início, lá no nosso outro diagrama, tá bom? Então esse aqui é um diagrama um pouco mais detalhado do nosso sistema, e agora que a gente já entendeu um pouco melhor as peças e os componentes que fazem parte dele, não só do CodeFlix, mas como do nosso back-end de admin do catálogo de vídeos, a gente está pronto para começar a dar uma olhada nas nossas APIs, ou seja, vamos ver quais são as operações que a gente vai realmente poder fazer com o nosso back-end aqui.

---

← [Contexto codeflix](../m01-introducao/f341-m01-a02-contexto-codeflix.md) · [Apresentando nossa API](../m01-introducao/f341-m01-a04-apresentando-nossa-api.md) →
