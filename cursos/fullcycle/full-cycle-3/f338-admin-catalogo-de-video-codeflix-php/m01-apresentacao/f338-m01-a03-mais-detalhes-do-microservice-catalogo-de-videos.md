---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Apresentação"
aula: 3
titulo: "Mais detalhes do microservice catalogo de vídeos"
duracao: "03:01"
status: transcrita
conteudo_id: 7500
video_id: "b2a35ba2-d027-4e4d-8e07-60e1de40a1e6"
temas: []
---

# Mais detalhes do microservice catalogo de vídeos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Apresentação](f338-m01-apresentacao.md)

← [Diagrama c4 do projeto](../m01-apresentacao/f338-m01-a02-diagrama-c4-do-projeto.md) · [Ambiente docker para PHP 8](../m01-apresentacao/f338-m01-a04-ambiente-docker-para-php-8.md) →

## Transcrição

**[00:00]** Quando a gente dá um zoom nos projetos, a gente tem aqui o cenário mais específico que é justamente do módulo que a gente vai trabalhar aqui agora, que é justamente o nosso back-end do catálogo de vídeos. Nosso back-end aqui, quem vai acessar ele? Vai ser o front-end de admin de catálogo de vídeos, que é um front-end de React, que é um SPA. Ali o pessoal vai fazer upload de vídeos, gerenciar categoria, gêneros. Tudo isso vai ficar neste carinha daqui, que vai ter acesso ao back-end que a gente vai trabalhar, neste módulo aqui. E vai explicar como vai funcionar de forma geral este projeto aqui, ou seja, este módulo, esta parte aqui do nosso projeto, do Codeflip de forma resumida aqui, neste ponto. Então basicamente, a gente vai salvar os dados no banco de dados, vai utilizar o MySQL. Então toda vez, por exemplo, salvou uma categoria, salvo no banco de dados MySQL.

**[00:47]** Salvou um novo vídeo, aí eu pego o pref do vídeo, salvo no banco de dados MySQL. E onde eu armazeno este vídeo? A gente armazena este vídeo lá no Google Cloud Storage, vai ficar bem legal. Então a gente vai armazenar este vídeo de forma bruta lá, ou seja, sempre que fizer o upload de um MP4. A gente pega este MP4, coloca lá no gerenciamento de vídeos e storage do Google, pode ser qualquer outro, mas a gente vai utilizar o Google. Uma vez que fez isso, quando a gente recebe este vídeo bruto, a gente pega este vídeo e vai mandá-lo para um outro microserviço, que é justamente um micro de encoder de vídeo, feito em Google Lens. E mandando este vídeo para lá, o que ele faz? Ele vai processar este vídeo, ele pega este vídeo de MP4, vai fatiar ele em vários pedacinhos, converter para um formato específico. E devolver justamente qualquer URL encoder, ou seja, qualquer URL final, armazenado também lá no Google Storage.

**[01:37]** Então ele vai fazer este processamento, devolve isto para a gente processar. Lembrando também que este processo de comunicação entre o nosso microserviço e este microserviço de encoder, é justamente com o ReptMQ, porque é uma tarefa síncrona. Então, ou seja, assim que eu fiz o upload do vídeo aqui, eu não preciso paralisar todo o meu processo para esperar a comunicação com o outro. Então a gente pode fazer isto de forma síncrona. Então por isso, a gente vai utilizar o ReptMQ para fazer esta comunicação. Então, recebi o vídeo aqui, fiz o upload, salvei o meu banco de dados, o PF dele, mandei lá para o encoder de vídeo, ele fez o processamento, me devolveu, eu salvo no meu banco de dados de forma atualizada os dados deste vídeo. Temos aqui também o Kafka Connect, que é justamente para a replicação de dados. Ele vai utilizar justamente o Debizinho MySQL para fazer esta cópia dos dados aqui.

**[02:24]** E de forma geral, este aqui é o resumo do nosso projeto, a gente vai trabalhar neste processo aqui. Então veja bem, basicamente a gente tem aqui alguns codes, como por exemplo, codes de categorias, de gêneros. Vamos ter aqui a gestão de vídeos, onde a gente vai fazer este upload de vídeos. A gente vai mandar este vídeo para o encoder de vídeos que é em Golang. Vai pegar este retorno, que é justamente do ReptMQ. Então veja, a gente tem aqui um producer para mandar esta carinha para lá. Vamos ter aqui um consumer também para receber este dado depois que ele for processado. Então tudo isso a gente vai trabalhar neste curso aqui, neste módulo. Vai ficar bem legal também.

---

← [Diagrama c4 do projeto](../m01-apresentacao/f338-m01-a02-diagrama-c4-do-projeto.md) · [Ambiente docker para PHP 8](../m01-apresentacao/f338-m01-a04-ambiente-docker-para-php-8.md) →
