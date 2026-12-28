---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Apresentação do curso"
aula: 2
titulo: "Revisando o diagrama c4 da solução"
duracao: "03:15"
status: transcrita
conteudo_id: 11385
video_id: "013490a9-b104-4497-b6db-6b1e1234ba05"
temas: []
---

# Revisando o diagrama c4 da solução

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Apresentação do curso](f337-m02-apresentacao-do-curso.md)

← [Introdução](../m02-apresentacao-do-curso/f337-m02-a01-introducao.md) · [Sobre o ambiente do desenvolvimento](../m02-apresentacao-do-curso/f337-m02-a03-sobre-o-ambiente-do-desenvolvimento.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso, e na aula de hoje nós iremos revisar o diagrama C4 de toda a nossa solução, para que fique bem claro o que nós iremos desenvolver no decorrer deste curso, beleza? Bom, eu vou dar um zoom aqui na parte esquerda do nosso diagrama, e nós temos aqui uma das pessoas, uma das personas, né, no nosso diagrama, é o assinante da plataforma. E esse assinante da plataforma, ele interage via HTTPS com o Key Cloak, então vocês podem visualizar essa seta aqui do lado esquerdo, de interação dessa pessoa com o Key Cloak, portanto, nós já entendemos aqui que precisa haver um mecanismo de autenticação e autorização na nossa API, para não permitir aí nenhum acesso não autorizado, nós iremos fazer bastante semelhante com o que nós fizemos, com o que nós desenvolvemos no microserviço do administrador.

**[00:50]** Nós temos também a interação deste mesmo usuário com o front-end do catálogo de vídeos, e esse front-end, pessoal, ele faz chamadas HTTP para a API do catálogo de vídeos, que é onde nós estaremos trabalhando. Esse catálogo de vídeos, ele acessa as informações salvas em um banco de dados no Elasticsearch. Agora nós não estaremos mais trabalhando com o MySQL diretamente, nós iremos consultar as informações através desse banco de dados aqui no Elasticsearch. Nós falamos muito brevemente sobre o Elasticsearch no nosso último curso, ali no módulo de observabilidade, porém agora nós iremos entender de fato como o Elasticsearch funciona, todos os benefícios que ele nos proporciona, toda a parte de indexação, tokenização e assim por diante, então temos um conteúdo aí bastante interessante para ser tratado no decorrer deste curso.

**[01:43]** E algo muito importante é que vocês podem visualizar essa setinha aqui pontilhada, ligando ao Kafka Connect. Bom, com certeza vocês podem estar se perguntando, mas nós já criamos o microserviço que faz o cadastro de categorias, de gêneros, de vídeos e assim por diante, todas as informações estão salvas ali no MySQL, como essas informações irão ser transmitidas para esse banco no Elasticsearch? E é aí que entra o Kafka Connect, então para que a gente mantenha os bancos de dados sincronizados, nós iremos utilizar o Kafka Connect, e através do Kafka Connect nós podemos nos inscrever, nós podemos ouvir a todos os eventos de atualização no banco de dados e replicar essas atualizações da forma como nós quisermos, da forma como nós estruturarmos aqui dentro do Elasticsearch.

**[02:31]** Então é isso pessoal, a ideia no decorrer deste curso é que nós criemos essa API que forneça essas informações para o front-end do catálogo de vídeos, para que o assinante da plataforma consiga escolher ali o melhor vídeo, faça uma busca pelos filmes da plataforma e assim por diante. E muito importante, tem um detalhe aqui interessante que é, nós não iremos disponibilizar essas informações somente através de API REST, nós iremos disponibilizar também uma API GraphQL, então temos aí um desafio bem grande para nós trabalharmos no decorrer deste curso. Espero que vocês estejam animados, nós nos vemos na nossa próxima aula.

---

← [Introdução](../m02-apresentacao-do-curso/f337-m02-a01-introducao.md) · [Sobre o ambiente do desenvolvimento](../m02-apresentacao-do-curso/f337-m02-a03-sobre-o-ambiente-do-desenvolvimento.md) →
