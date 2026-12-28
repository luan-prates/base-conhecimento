---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Infra de Planos"
aula: 24
titulo: "Refatorar mover a interface de paginação"
duracao: "07:31"
status: transcrita
conteudo_id: 13209
video_id: "b6e7d4fc-600f-4c6b-9151-6a29e4738d63"
temas: []
---

# Refatorar mover a interface de paginação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Infra de Planos](f340-m09-camada-de-infra-de-planos.md)

← [Refatorar o stub de paginação](../m09-camada-de-infra-de-planos/f340-m09-a23-refatorar-o-stub-de-paginacao.md) · [Testando o caso de uso de criar um novo plano](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a01-testando-o-caso-de-uso-de-criar-um-novo-plano.md) →

## Transcrição

**[00:00]** O que que a gente vai fazer agora? Uma refatoração bem importante que é justamente nessa interface daqui ó. Vou fazer aqui, acabei estragando o código. Enfim, essa interface, pagination interface, a gente deixou ela dentro do módulo, ou seja, dentro do nosso módulo de planos. Porém esse aqui é mais genérico. Por quê? Porque eu vou utilizar essa mesma interface em todos os lugares. Então, eu até poderia ter uma pagination interface aqui, aí eu poderia ter uma implementação, uma implementada a outra, mas a gente estaria, talvez, requebrando os princípios do SOLID, onde eu estaria obrigando uma interface a utilizar a outra. Então, vou trabalhar de forma mais genérica que vai atender muito bem. Então, vou pegar esse carinha aqui e vou mover lá para o nosso seed work. A gente tem aqui domain, trade, value object, então a gente tem, não temos direto ainda para repositórios, então vou criar aqui ó, vou criar aqui dentro de domain, já que é o específico do domínio, um new folder, nova pastinha, chamada repositórios. Beleza? Eu vou pegar esse cara daqui e arrastar para cá. Uma vez que eu arrastei, como eu estou no VS Code, o VS Code não me ajuda a fazer esse autocomplete. Se eu tivesse uma IDE, ele faria esse autocomplete para mim.

**[01:23]** Opa, acabei arrastando errado, vou dar um CTRL Z aqui. É isso daqui ó, pagination interface, para a gente apostar. Como disse, se eu tivesse tendo uma IDE, ele ia renomear os namespaces aqui para mim. Então, agora o namespace é for, vou até pegar de algum outro aqui ó, o mesmo namespace, aqui. Ele vai quebrar muitas coisas a partir de agora. Domain, repositórios. Beleza. Pronto? Vamos rodar o nosso teste, vamos ver as coisas todas bagunçadas aqui e a gente vai resolver. Já deu uns erros aqui, porque a gente está importando esse carinha em alguns lugares. O primeiro lugar que a gente lembra de cabeça é o stub e o adapter. Então, a gente tem esse adapter aqui ó, tem que renomear isso. Ok. E deixe ele importado no lugar certo agora. E já está ok. E eu vou lá no nosso stub, nosso pagination stub, e ele também está importando no lugar errado. E importa novamente. Vamos ver só esses dois lugares? Vou dar um pinch aqui de novo. Ó, ainda tem erro ainda. E agora onde? Lá no nosso teste, teste aqui também. Importar essa interface lá. E importar

**[03:09]** essa interface. Eu importei a interface e ela está no namespace errado. Vou remover aqui e importar ela novamente. Vamos ver. Deixa eu rodar todos os testes. Não tem um quebrando ainda. Tem o nosso adapter. Por que? Tá certo. Por que doer? Mas agora a quantidade de erros já diminuiu. Não diminuiu nada. Tem bastante erro aqui ainda. Então todos que envolvem a paginação, veja que deu um problema. Mock aqui. Aqui ó, nesses testes. E a gente também utiliza, carinha, a gente poderia até dar um ctrl shift r para procurar em todos os arquivos. Removo aqui e trago de novo. Ainda vai ter mais lugares ainda. Então a gente manda um teste por teste para verificar. Ainda tem coisa quebrando ainda. Ainda diminuiu. Próximo é nesse aqui. Todos os arquivos ali né. Ainda está errado.

**[05:03]** Certo. Aqui tá certo. Negócio. Perfeito. Repositor interface. Repositor interface tá certo. Namespace tá ok. Deixa eu ver porque tá dando esse erro. Ah tá. O erro agora tá aqui. Porque não tá no mesmo namespace mais. Sempre fez sentido. Mandar aqui de novo. Os use keys na realidade estavam certos.

**[06:04]** Ainda tem um erro ainda. Como foi um erro do test, deixa eu ver aqui de novo. Agora talvez eu só vou precisar fazer um bind. É o plan repositório. Tá implementando este cara. Se eu fizer um bind ali já vai dar certo. Autoload. Erro pagination aqui também. Tem um erro ali também. Bastante erro. O bind a gente pode fazer depois. Quando injeta a interface, ele troca pela instância da implementação.

**[07:03]** Finalmente. Todos passaram com sucesso. A gente removeu ali, moveu o executor correto e corrigiu todos os lugares que utilizava um namespace errado.

---

← [Refatorar o stub de paginação](../m09-camada-de-infra-de-planos/f340-m09-a23-refatorar-o-stub-de-paginacao.md) · [Testando o caso de uso de criar um novo plano](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a01-testando-o-caso-de-uso-de-criar-um-novo-plano.md) →
