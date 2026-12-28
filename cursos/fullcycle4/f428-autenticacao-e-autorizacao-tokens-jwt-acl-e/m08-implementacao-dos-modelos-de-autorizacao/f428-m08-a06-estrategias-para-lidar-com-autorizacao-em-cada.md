---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Implementação dos modelos de autorização"
aula: 6
titulo: "Estrategias para lidar com autorização em cada request"
duracao: "07:13"
status: transcrita
conteudo_id: 15791
video_id: "693b58e5-594d-4732-92f0-be14494ea350"
temas: []
---

# Estrategias para lidar com autorização em cada request

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Implementação dos modelos de autorização](f428-m08-implementacao-dos-modelos-de-autorizacao.md)

← [As duas formas de trabalhar com decorators](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a05-as-duas-formas-de-trabalhar-com-decorators.md) · [Primeiro exemplo com CASL](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a07-primeiro-exemplo-com-casl.md) →

## Transcrição

**[00:00]** Nós vamos montar a nossa estrutura de autorização para que a gente possa implementar os três modelos que nós vamos ver aqui no curso. E a questão é a estratégia de como que a gente vai montar esse ambiente para poder autorizar o usuário. Então, num primeiro cenário, eu poderia fazer o login na aplicação. fazer o login na aplicação, e uma vez que eu tenho o JWT e o JWT tem informações dentro dele, na hora token for retornado aqui para a aplicação novamente então eu tenho já o VLTWT com as informações de autorização no payload e a aplicação pode confiar nessas informações. Essa aqui seria uma estratégia. Então, no login, eu teria que montar a estrutura de autorização. E aí nós podemos pensar num modelo parecido conforme nós fizemos nas últimas aulas.

**[01:33]** Eu acabei mostrando aqui uma espécie de mapa das permissões. Eu tenho as roles e as permissões, então vou colocando aqui, tenho o student também, aí o student poderia ver o curso, e claro que aqui no caso ele tem que só ver o curso que é relativo a ele, não precisaria de uma permissão para ver vários cursos, porque eu já consigo fazer a consulta facilmente com o banco de dados somente utilizando o ID dele, um mapa desse, mas claro que no ambiente mais complexo, somente esse mapa não vai satisfazer porque quando eu estou trabalhando com essas permissões nós podemos ter a permissão ou eu posso não ter também para enfatizar, porque quando você vai criando ali a tabela papéis de usuário com as permissões, a gente fala muito brincando que às vezes você pode ter, mas você não tem na verdade.

**[02:57]** Então, tem que se tomar muito cuidado na hora de estabelecer as permissões de cada papel para que, de fato, a gente não tenha brechas de segurança. Então, muitas vezes, não é só listar as permissões que a Role tem, mas criar aqui alguma forma, a gente colocar que uma permissão é negada em todos os sentidos. Porque, às vezes, a gente pode não estar trabalhando de forma tão linear, assim ah, create course, posso ter permissões que abrangem mais funcionalidades ao mesmo tempo mas então eu tenho essa estrutura e aí essa estrutura, ela pode estar no código como ela pode vir do banco de dados.

**[03:53]** Porque às vezes eu tenho algo dinâmico, então, fez ali o login, eu poderia fazer a consulta, fez ali o login, eu poderia fazer a consulta, montar, jogar no JWT, e a partir do JWT eu reusaria toda a requisição que está chegando, eu já uso aquela instrução que está no payload para poder autorizar o usuário ou não. Eu posso confiar no JWT justamente por tudo que a gente já viu aqui até o momento. Mas dependendo da complexidade das regras, o JWT pode ficar muito grande, isso também é algo que a gente já tem que entender que é muito possível e colocar talvez regras demais pode tornar ele inviável, porque a gente transita ele o tempo inteiro na chamada HTTP.

**[04:46]** E acredite, isso pode causar problemas de latência na comunicação, porque você está aumentando os dados trafegados da requisição e também de resposta. Então, muitas vezes eu posso, em toda chamada também, eu vou lá e me recorro ao banco de dados para poder pegar todas as informações, ou às vezes não só pegar todas, eu posso pegar algumas informações parciais, a gente vai olhar depois isso com a CL, mas aí eu monto a minha estrutura, parte que está no código, parte que está no banco de dados, e usaria ali para poder fazer o ALF do usuário. E também essa consulta em toda requisição no banco de dados, ela pode onerar o sistema que a gente está fazendo aqui, input e output. Eu poderia trabalhar com cache. Aí tem várias abordagens que eu poderia trabalhar.

**[05:42]** abordagens que eu poderia trabalhar. Poderia usar um Redis, poderia usar cache em memória, mas aí eu tenho que tomar cuidado, porque se eu vou criando cache da autorização do usuário para cada usuário que está autenticado no momento, se eu tiver uma base enorme de usuários, poxa, eu teria que ter um cache muito grande. Aí tem abordagens de cache, a gente poderia usar um LRU, que é os mais ativos recentes, vamos supor que a gente crie ali já algo limitado, isso aqui não pode ser limitado, mas se eu chego naquele limite ali, os últimos acessados que vão continuar e os mais antigos, determinando o tempo que a gente quiser, eles vão sendo apagados e outros vão sendo colocados no lugar, então esses próximos aí que foram apagados, ah, o usuário fez um novo acesso, ele remonta, coloca no cache, os antigos são, enfim a gente poderia usar algumas estratégias de cache para que não onerem a nossa chamada HTTP, que nós temos que ter uma resposta rápida, então nós temos que ficar ligado nessas estratégias, nós vamos utilizar na próxima aula uma biblioteca que vai nos ajudar a fazer toda essa montagem e a gente vai conversando sobre toda essa abordagem.

---

← [As duas formas de trabalhar com decorators](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a05-as-duas-formas-de-trabalhar-com-decorators.md) · [Primeiro exemplo com CASL](../m08-implementacao-dos-modelos-de-autorizacao/f428-m08-a07-primeiro-exemplo-com-casl.md) →
