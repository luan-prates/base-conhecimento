---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Implementação dos modelos de autorização"
aula: 5
titulo: "As duas formas de trabalhar com decorators"
duracao: "04:24"
status: transcrita
conteudo_id: 15790
video_id: "ba4882ac-d370-4500-ba7d-0f95a3f9ed39"
temas: []
---

# As duas formas de trabalhar com decorators

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Implementação dos modelos de autorização](f428-m08-implementacao-dos-modelos-de-autorizacao.md)

← [Autorização orientado a permissões](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a04-autorizacao-orientado-a-permissoes.md) · [Estrategias para lidar com autorização em cada request](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a06-estrategias-para-lidar-com-autorizacao-em-cada.md) →

## Transcrição

**[00:00]** Eu quero reservar essa aula para poder deixar essa questão sobre o decorator clara, porque nós estamos utilizando um framework aqui como o Express que o decorator não faz parte dele, apesar de a gente poder trabalhar dessa forma. Se eu fosse trabalhar no Express a princípio, seria um decorator que muda a influência. princípio seria um decorator que muda a influência, nós vimos que os decorators têm dois objetivos, documentar ou alterar a influência, na verdade pode fazer as duas coisas ao mesmo tempo se quiser. Alterar ou influenciar algo, influenciar a execução de algo.

**[00:50]** O que acontece com o Express se eu fosse utilizar decorator e midor, como eu tinha explicado anteriormente? como eu tinha explicado anteriormente. Quando eu faço a chamada aqui de next, a princípio eu não sei o que vem depois. Porque na verdade a própria rota do express já é um middle também. Isso aqui acaba sendo um middle. Ele é totalmente on your style. Então eu não sei. Se eu quisesse apenas trabalhar com o decorator como um documentador, então teria todo esse código aqui e essa parte toda iria para o midder, o ponto é que antes de fazer a execução, dá para poder fazer, mas eu vou ter que pegar aqui o requestRoute e etc.

**[01:47]** Tem um mapeamento das rotas com as funções. com as funções. Vamos supor que eu esteja acessando, eu sei que é um barra courses aqui, então eu sei nesse mapeamento que barra courses está na função registrada no JavaScript findCourse findAllCourse Então, eu pego a função e extraio as permissions ou os decorators, como eu quiser trabalhar, enfim, aqui não vou entrar mais nessa área que a gente discutiu na última aula, extraio as informações da autorização, depois faço a autorização.

**[03:09]** Com o Express teria que fazer isso. Em frameworks que são mais... que têm mais camadas, ele vai trazer muitas ferramentas envolvidas, esses frameworks bem robustos. Eu estou falando não é para depreciar o Express, porque o Express traz uma estrutura para você poder fazer as rotas. Esses frameworks mais estruturados, ele já traz isso para você no Midor. No Midor ali você consegue pegar o contexto da execução, extrair as infos dos decorators, e você já consegue então fazer a autorização. Então eu queria deixar claro, porque esse decorator que está aqui, é justamente para poder trabalhar ali com o próprio, seria bem mais fácil trabalhar no Express do que fazer algo desse tipo aqui.

**[04:01]** Provavelmente deve ter alguma biblioteca que a gente consegue, antes do next acontecer, eu já consigo extrair essas informações e decido se eu for chamar o next para poder bater lá na rota ou se não retorno o unauthorized error. Então, fique claro essas duas formas de trabalhar com decorators.

---

← [Autorização orientado a permissões](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a04-autorizacao-orientado-a-permissoes.md) · [Estrategias para lidar com autorização em cada request](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a06-estrategias-para-lidar-com-autorizacao-em-cada.md) →
