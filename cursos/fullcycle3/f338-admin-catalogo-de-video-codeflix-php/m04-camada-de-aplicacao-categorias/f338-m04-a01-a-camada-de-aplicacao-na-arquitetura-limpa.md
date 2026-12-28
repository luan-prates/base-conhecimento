---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Camada de aplicação categorias"
aula: 1
titulo: "A camada de aplicação na arquitetura limpa"
duracao: "02:06"
status: transcrita
conteudo_id: 7517
video_id: "257da895-9acf-4dcb-9afc-3a0251029c20"
temas: []
---

# A camada de aplicação na arquitetura limpa

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Camada de aplicação categorias](f338-m04-camada-de-aplicacao-categorias.md)

← [Definir data de criação da entidade de categoria](../m03-entidade-categorias/f338-m03-a11-definir-data-de-criacao-da-entidade-de-categoria.md) · [Criar a camada de aplicação usecase](../m04-camada-de-aplicacao-categorias/f338-m04-a02-criar-a-camada-de-aplicacao-usecase.md) →

## Transcrição

**[00:00]** Agora, a gente vai trabalhar justamente na nossa camada de application, e eu vou mostrar exatamente aqui através do recurso visual, onde exatamente a gente está neste momento utilizando a arquitetura limpa, então vamos lá. Bom, a gente está exatamente agora nesse estágio aqui, que é o use case, onde tem o use case aqui, que é justamente a camada de aplicação. Aqui no caso, você pode chamar essa camada de application, de próprio use case, eu vou chamar de use case, para ficar mais didático aqui, mais coerente com a imagem, mas o nome não importa, é importante você entender essas regras. O que é importante a gente ter bem claro aqui, no nosso use case, eu posso ter acesso à nossa camada de entidades, que é o nosso domínio, sem problema algum. Em alguns momentos, por exemplo, a gente está com o use case, que ele vai justamente fazer nossas regras de negócio agora, ou seja, ele vai automatizar aqui o nosso processo da utilização das entidades.

**[00:55]** Por exemplo, em algum momento eu vou precisar de recuperar um sistema, por exemplo, a gente tem ali um controle de banco de dados, nem sempre um sistema de banco de dados, mas se você tiver, por exemplo, um banco de dados, que no caso a gente vai ter, então eu vou precisar recuperar, por exemplo, uma categoria pelo ID, é importante entender que neste caso aqui, eu não posso, por exemplo, simplesmente vir na camada de baixo, que seria a nossa camada de infra, e recuperar essa categoria pelo ID, então eu preciso criar uma registração, que é uma interface, e a partir dessa interface, a minha camada de infra, que é a minha camada aqui de baixo, vai utilizar, aí eu consigo ter acesso a isso. Então veja, eu não posso, de forma alguma, daqui, acessar algo de cá, então eu preciso daqui, daqui eu posso acessar de cá, veja, sempre seguindo essa regra aqui, aqui eu acesso de cá, mas jamais eu posso ter acesso aqui direto.

**[01:46]** A gente vai em alguns momentos precisar, sim, ter acesso à camada de infra, mas para isso a gente utiliza aqui os nossos abstrações, que é justamente uma interface para ter acesso a isso. Relaxa que na prática isso aqui vai fazer muito mais sentido, mas é importante a gente saber exatamente, nós estamos agora trabalhando neste ponto. Então é isso aí, e bora para a prática.

---

← [Definir data de criação da entidade de categoria](../m03-entidade-categorias/f338-m03-a11-definir-data-de-criacao-da-entidade-de-categoria.md) · [Criar a camada de aplicação usecase](../m04-camada-de-aplicacao-categorias/f338-m04-a02-criar-a-camada-de-aplicacao-usecase.md) →
