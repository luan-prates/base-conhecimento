---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura do projeto prático - Codeflix"
modulo: "Visão geral"
aula: 10
titulo: "Microsserviços do sistema"
duracao: "04:39"
status: transcrita
conteudo_id: 7614
video_id: "b71f66fc-a51b-4ff4-b337-cd8969148b47"
temas: []
---

# Microsserviços do sistema

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura do projeto prático - Codeflix](../f329-arquitetura-do-projeto-pratico-codeflix.md) › [Visão geral](f329-m01-visao-geral.md)

← [Autenticação](../m01-visao-geral/f329-m01-a09-autenticacao.md) · [Dinâmica dos microsserviços](../m01-visao-geral/f329-m01-a11-dinamica-dos-microsservicos.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora chegou a hora de a gente falar quais são os microserviços que nós teremos, que a gente vai desenvolver, os sistemas que vão nos auxiliar durante todo o nosso processo de comunicação, legal? Então vamos lá. Primeiro microserviço que nós vamos ter aqui, que é o seguinte, é o nosso back-end do admin do catálogo de vídeos, ou seja, a gente vai ter que ter no final das contas um back-end que vai falar com o banco de dados, que vai administrar, que vai salvar os dados dos vídeos, dos gêneros, das categorias, dos cast members e tudo mais. Então esse nosso back-end, ele é feito como um microserviço, legal?

**[00:52]** Agora, ao mesmo tempo, a gente vai ter o front-end desse administrador do nosso catálogo de vídeos, ou seja, nós vamos ter uma aplicação que vai falar com a API desse back-end para que a gente consiga fazer ação, então a gente cadastra, trabalha tudo no front-end e esse front-end, através ali de API, vai conseguir falar com esse back-end. Depois disso, a gente vai ter o encoder de vídeo, tá? O que esse nosso encoder de vídeo faz? Ele pega os vídeos que são enviados via o nosso back-end de administração de vídeos, vai fazer o encoding e vai salvar esses dados num bucket, basicamente é isso que esse cara vai fazer.

**[01:38]** Uma outra coisa que a gente vai ter também aqui é o nosso back-end da API do catálogo de vídeos, ou seja, uma coisa é a administração do catálogo, outra coisa é o catálogo de vídeos. Esse back-end, essa API inclusive, ela poderia ser até considerada como um back-end for front-end. Por quê? Porque eu posso criar diversos back-ends dessa forma, trazendo dados específicos de acordo com o tipo de front-end que vai se conectar nela. Mas de qualquer forma, a gente vai ter esse back-end onde vai disponibilizar uma série de APIs para que a gente consiga realizar todas as consultas e pegar os dados necessários para a gente fazer o playback do vídeo.

**[02:24]** Então esse back-end, ele utiliza inclusive um banco de dados diferente do nosso banco de dados do back-end de admin do vídeo. O back-end do admin do vídeo é o MySQL, bonitão, e o back-end do catálogo é o Elasticsearch onde a gente vai conseguir pegar todas essas informações e conseguir ter full-text search, a gente vai conseguir trazer os dados de uma forma mais agradável para a gente. Bacana? Outra coisa que a gente vai ter, obviamente, é o front-end do catálogo, ou seja, a pessoa que vai navegar no nosso catálogo de vídeo, vai clicar, vai assistir o vídeo. Então a gente tem o front-end admin, que administra o catálogo, e o front-end do catálogo que a gente acaba trabalhando. Fora isso, a gente vai ter o microserviço de assinatura do nosso cliente, ou seja, quando o cliente vai querer assinar, vai se cadastrar, vai contratar um plano, e na hora que ele contratar ele vai poder acessar o nosso front-end do catálogo, legal?

**[03:27]** Além disso, a gente vai ter ali o nosso Key Cloak, onde todos esses microserviços vão fazer autenticação nele, e também toda a nossa comunicação assíncrona entre esses microserviços, a gente vai trabalhar com o RabbitMQ em relação às filas, mandou para o encoder de vídeo e coisas desse tipo. Porém, para a gente fazer a replicação de dados que estão no back-end do admin do catálogo para o Elasticsearch, a gente vai utilizar o Apache Kafka com o Kafka Connect para realizar toda essa tarefa. Então galera, olha o nosso desafio. Tem coisa pra caramba aí pra gente fazer, tá? Somente sistemas que a gente vai ter que desenvolver, vai ser 2, 4, 6 sistemas, fora toda a configuração e setar o Key Cloak, mais RabbitMQ, mais Apache Kafka, então é bastante coisa, é um projeto bem desafiador, mas vai ser um projeto muito divertido, você pode ter certeza aí pra você.

**[04:32]** Maravilha? Então, vamos nessa aí pra tentar entender um pouco melhor a dinâmica de todos esses microserviços.

---

← [Autenticação](../m01-visao-geral/f329-m01-a09-autenticacao.md) · [Dinâmica dos microsserviços](../m01-visao-geral/f329-m01-a11-dinamica-dos-microsservicos.md) →
