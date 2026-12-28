---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Apresentação e configuração de ambiente"
aula: 2
titulo: "Diagrama c4 do projeto"
duracao: "03:03"
status: transcrita
conteudo_id: 12828
video_id: "1bf8ea24-7ccd-4378-9feb-17fd39049d6c"
temas: []
---

# Diagrama c4 do projeto

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Apresentação e configuração de ambiente](f335-m01-apresentacao-e-configuracao-de-ambiente.md)

← [Boas vindas ao módulo](../m01-apresentacao-e-configuracao-de-ambiente/f335-m01-a01-boas-vindas-ao-modulo.md) · [O ambiente de desenvolvimento](../m01-apresentacao-e-configuracao-de-ambiente/f335-m01-a03-o-ambiente-de-desenvolvimento.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, esse aqui é o diagrama C4 do nossa arquitetura como um todo. Esse diagrama está com a visão de containers e ele dá um bom panorama geral da arquitetura que a gente tem. E vamos lá revisitar. Desde as pessoas, a gente tem o assinante da plataforma, o cara que vai assistir os vídeos, o administrador dos assinantes e o administrador do catálogo. O administrador dos assinantes utiliza o serviço de assinatura, Subscription Service, que é o que a gente vai construir agora.

**[00:49]** Esse Subscription Service gerencia os planos e as assinaturas dos assinantes e ele também tem a sua própria base de assinaturas. O Guilherme Aziz é justamente os assinantes, as informações de cobrança dos assinantes, é quem faz todo esse trâmite de assinatura e pagamento. O que a gente já fez até agora? A parte do administrador do catálogo, então é a pessoa que vai até o front-end do administrador e consegue manipular todos os recursos que são exibidos lá no catálogo. Então ele pode modificar o gênero, o Cast Member, o Casting, ele modifica os vídeos, ele modifica também as categorias.

**[01:39]** E cada um desses elementos que eu falei, desses agregados que eu falei, ele é refletido lá no catálogo através do Casca Connect, que fica escutando, um Debian fica escutando o banco do admin e toda vez que tem alterações, ele posta para o Apache Casca o nosso serviço do catálogo. Como a gente acabou simplificando, ele escuta desse tópico, faz um GET do recurso no admin e armazena no seu banco de dados, que no caso é o Elasticsearch, e disponibiliza esse conteúdo através de uma API GraphQL que por sua vez o assinante da plataforma utiliza. Todas essas pessoas se autenticam através do Kikuloki, os sistemas fazem a integração com o Kikuloki, e o admin também tem aquela particularidade de que ele consome e publica os vídeos que precisam ser encolhados para o encoder, e o encoder armazena os vídeos encolhados e devolve a resposta.

**[02:43]** Então, a gente já tem quase todos os componentes prontos, a gente está agora indo para a parte da criação do Subscription Service e, consequentemente, o banco de dados de assinaturas. Legal? Então, bora lá porque a gente tem bastante coisa para fazer.

---

← [Boas vindas ao módulo](../m01-apresentacao-e-configuracao-de-ambiente/f335-m01-a01-boas-vindas-ao-modulo.md) · [O ambiente de desenvolvimento](../m01-apresentacao-e-configuracao-de-ambiente/f335-m01-a03-o-ambiente-de-desenvolvimento.md) →
