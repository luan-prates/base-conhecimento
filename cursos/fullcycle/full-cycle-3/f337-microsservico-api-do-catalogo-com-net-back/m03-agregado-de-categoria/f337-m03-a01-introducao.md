---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Agregado de Categoria"
aula: 1
titulo: "Introdução"
duracao: "03:33"
status: transcrita
conteudo_id: 11387
video_id: "47db01ac-2a48-45cf-85f8-daa24b1191b4"
temas: []
---

# Introdução

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Agregado de Categoria](f337-m03-agregado-de-categoria.md)

← [Sobre o ambiente do desenvolvimento](../m02-apresentacao-do-curso/f337-m02-a03-sobre-o-ambiente-do-desenvolvimento.md) · [Criando as classes de Domain Validation](../m03-agregado-de-categoria/f337-m03-a02-criando-as-classes-de-domain-validation.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais um módulo aqui do nosso curso, e neste módulo nós iremos falar sobre o agregado de categoria. Nós iremos trabalhar tanto na camada de domínio quanto na camada de aplicação. E bom, quando eu falo em agregado de categoria, eu me refiro exatamente ao mesmo agregado que nós já construímos lá no administrador do catálogo de vídeos, tá bom? E aqui eu acho que cabe alguns esclarecimentos para que vocês tenham ideia do que nós iremos construir e dos requisitos desse microserviço. Geralmente quando nós trabalhamos com DDD e com microserviços, é bastante comum, então nas experiências que eu já tive, as empresas por onde eu passei, é extremamente comum nós termos uma relação de um para um entre um bounded context e um microserviço. Então nós trabalhamos primeiro ali na modelagem dos nossos subdomínios, e geralmente quando nós partimos para a implementação, nós mapeamos um subdomínio para dentro de um microserviço.

**[00:55]** Então isso aqui é uma regra, tá? Existem muitas exceções, vai depender de cada caso, então vocês podem trabalhar em aplicações onde vocês terão um único microserviço trabalhando com mais de um bounded context, isso não é um problema, vai depender do cenário novamente, e vocês também podem ter cenários onde mais de um microserviço, mais de um serviço, estará trabalhando em cima de um mesmo bounded context, isso também pode não ser um problema. No nosso caso, pessoal, nós estamos trabalhando com o mesmo bounded context, então todos os agregados que nós construímos lá no administrador do catálogo de vídeos, nós teremos aqui dentro também da API de listagem do catálogo de vídeos. Bom, para que a gente não confunda, vocês vão ver muitas vezes eu falando em API de listagem.

**[01:41]** API de listagem refere-se a esse microserviço que nós vamos construir, tá bom? Porque o principal objetivo dele mesmo é oferecer aí mecanismos de busca e de listagem dos vídeos para os assinantes da plataforma da CodeFlix, porém, voltando ao assunto, nós vamos estar trabalhando com os mesmos agregados. Aquilo que nós construímos lá no administrador do catálogo de vídeos, nós iremos replicar para dentro da API de listagem, porém nós não iremos replicar todas as regras de negócio, todas as validações, até porque não faz sentido, nós devemos receber essas informações validadas através do Kafka Connect e vamos salvá-las diretamente no nosso banco de dados. Então, não há motivo para essas validações adicionais e todas essas validações complexas que nós construímos no modelo do administrador do catálogo de vídeos, tá bom?

**[02:30]** Então, fiquem cientes dessa diferença, vocês irão copiando muitas classes, muitos componentes inteiros, simplesmente removendo algumas coisas aqui e ali e aplicando para o nosso novo microserviço. As diferenças que nós teremos aqui são mais relacionadas a requisitos não funcionais. Então, nós temos um banco de dados mais performático, um banco de dados que nos oferece um full-text search, que é um requisito muito importante para este microserviço. Nós também precisamos que esse microserviço esteja desacoplado ao administrador do catálogo de vídeos, uma vez que nós, com certeza, vamos precisar escalar esse serviço muito mais. É um serviço que vai ser acessado por todos os assinantes da plataforma. Então, nós temos todos esses requisitos que fazem muito mais sentido se eles forem implementados em soluções diferentes e serviços diferentes, ainda que estejam compartilhando o mesmo balde de context.

**[03:27]** Agora, com todas essas considerações feitas, nós já podemos partir direto para a implementação. Vejo vocês na próxima aula.

---

← [Sobre o ambiente do desenvolvimento](../m02-apresentacao-do-curso/f337-m02-a03-sobre-o-ambiente-do-desenvolvimento.md) · [Criando as classes de Domain Validation](../m03-agregado-de-categoria/f337-m03-a02-criando-as-classes-de-domain-validation.md) →
