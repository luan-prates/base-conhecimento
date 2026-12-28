---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Infra de Planos"
aula: 2
titulo: "Implementando a interface do repositório"
duracao: "05:32"
status: transcrita
conteudo_id: 13087
video_id: "2b391473-e44b-4c2d-8ca7-ef657ce44e17"
temas: []
---

# Implementando a interface do repositório

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Infra de Planos](f340-m09-camada-de-infra-de-planos.md)

← [Boas vindas](../m09-camada-de-infra-de-planos/f340-m09-a01-boas-vindas.md) · [Começando os testes de integração do repositório](../m09-camada-de-infra-de-planos/f340-m09-a03-comecando-os-testes-de-integracao-do-repositorio.md) →

## Transcrição

**[00:00]** Então agora na primeira aula prática mesmo sobre essa nossa integração agora entre o Larva e o Core da nossa aplicação, um ponto importante quando a gente pensa em Domain Drive Design. É muito comum o pessoal vem aqui, olha, vem no EndSource, vem no EndCore e a gente tem aqui o nosso módulo de plano e eu vim aqui e criei uma pastinha chamada InVariable então o pessoal vem muito por conta de pastinhas, então não tem que ter pastinha pra isso, pra aquilo não necessariamente a pastinha quer dizer alguma coisa, o que realmente importa é a integração entre as classes, ou seja, como que um objeto lida com o outro, é isso que realmente importa. Ok, hoje eu tenho que subdividir do nosso Domain, do meu application, vai ficar aqui, tá ótimo é assim que tem que ficar, nosso Core tá aqui, eu poderia sim criar aqui uma nova pastinha chamada Infra e jogar toda a nossa questão dos repositórios pra cá, mas como a gente tá utilizando o Larva que é um framework extremamente robusto, entrega muito recurso, eu até poderia jogar o InVariable pra cá só que eu teria um trabalhinho a mais, então a gente pode entender que o próprio Larva já é a Infra ou seja, ele que vai fazer a conexão com o banco, é ele que vai fazer a integração das camadas então faz muito mais sentido eu lidar com o próprio framework sendo a Infra e não tem nada de errado quanto a isso, se você quiser jogar pra cá, criar uma pastinha Infra, criar o seu repositório aqui tá ok, mas eu estaria levando coisas do Larva pra dentro do Core da minha aplicação, então o que faz mais sentido é você vir aqui ó, criar a tua pastinha Infra, no caso não precisa de Infra, a gente já tem a Infra e o próprio Larva então, repositórios, e aqui a gente vai criar o nosso repositório, então vou criar aqui um plano, repositório

**[01:40]** mas se eu tivesse vários repositórios aqui, eu poderia criar uma subdivisão também Plans, aí eu crio um plano, repositório aí eu vou deixar bem claro, em vez de ser Plans, eu poderia até deixar específico como do Eloquent se eu quisesse utilizar o Doctrine, poderia, porque a ideia é justamente em trabalhar com a inversão de dependência depois então o Eloquent, eu vou chamar aqui de plano, repositório beleza, então aqui a gente define um namespace qual que é o namespace? Namespace que é dentro de App, no caso repositórios, que é o direto que a gente criou e Eloquent, deixar bem claro que a gente está usando, amarrando esse cara com esse Eloquent o nosso carinha aqui vai se chamar Plans, repositório e o que ele precisa fazer? Ele vai implementar, ou implementa, aquele nosso Plans, repositório, interface vou importar ele aqui, ele está lá dentro de Core, Plans, repositório, interface aí está dando uma série de erros aqui, porque a gente ainda não implementou os métodos que tem nesse cara então vamos copiar aqui a gente copia aqui todos esses métodos que a gente precisa implementar logo pra cá, e vamos trabalhar neles, então eu vou pegar onde tem um ponto e vírgula, comand D, ou ctrl D e aqui a gente faz a implementação, por enquanto, vou fazer um troll

**[03:26]** exception not implement beleza? por ora eu simplesmente faço um troll exception e é isso, agora vamos fazer um pulão aqui então esse cara aqui precisa se tornar um plano, deixa eu importar o nosso plano importou ali o nosso índice de plano, agora com bastante cuidado, porque a gente vai ter depois um model de plano face exception, defined exception importar aqui o meu exception faltou um nil, troll nil exception, agora sim como eu não vou utilizar ele assim, vou deixar assim, aí onde estão os outros troll exception aqui, eu simplesmente coloco um nil, que faltou troll nil exception, beleza? só pra parar de dar o erro aqui tem outro que eu tenho que importar também, expagination interface deixa eu ver se a expagination interface está no lugar certo veja que a expagination interface está no lugar errado, a gente já pode corrigir isso também beleza, já implementou o nosso carinha, aí depois a gente vai corrigir esse cara aqui, vou deixar ele pra fazer isso depois o importante é que o repositório já está implementado e agora a gente começa a trabalhar um a um, especialmente, a gente fez simplesmente a classe e depois agora a gente vai fazer o nosso teste interno e no teste de integração sim eu posso bater no banco de dados, SQLite ou Postgres pra validar se as nossas camadas, ou seja, a comunicação entre elas está ok

**[05:10]** o repositório vai retornar os dados direitinho que eu realmente preciso se o nosso use case ali está lidando certinho com a nossa camada de infra e é isso que a gente precisa fazer a partir de agora e bora começar o nosso teste de integração e agora a gente vai fazer o nosso teste de integração

---

← [Boas vindas](../m09-camada-de-infra-de-planos/f340-m09-a01-boas-vindas.md) · [Começando os testes de integração do repositório](../m09-camada-de-infra-de-planos/f340-m09-a03-comecando-os-testes-de-integracao-do-repositorio.md) →
