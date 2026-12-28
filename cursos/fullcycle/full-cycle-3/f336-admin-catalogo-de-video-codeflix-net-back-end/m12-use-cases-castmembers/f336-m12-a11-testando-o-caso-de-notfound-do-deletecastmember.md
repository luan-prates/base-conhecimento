---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases CastMembers"
aula: 11
titulo: "Testando o caso de NotFound do DeleteCastMember"
duracao: "03:58"
status: transcrita
conteudo_id: 8864
video_id: "0ce99fb3-5295-4b52-bd9d-55e6bf1335e3"
temas: []
---

# Testando o caso de NotFound do DeleteCastMember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases CastMembers](f336-m12-use-cases-castmembers.md)

← [Implementando o DeleteCastMember](../m12-use-cases-castmembers/f336-m12-a10-implementando-o-deletecastmember.md) · [Teste do UpdateCastMember](../m12-use-cases-castmembers/f336-m12-a12-teste-do-updatecastmember.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Bom, na última aula a gente fez a implementação do nosso DeleteCachedMember, o teste está passando bonitinho. E agora a gente vai fazer um segundo teste, que é o teste de quando dar o Accept, que a gente havia comentado também. Então, eu venho aqui, coloco aqui, é um Fetch mesmo, ok, deixa eu apagar essa linha aqui, ok, só que aqui vai ter um CloseWhenNotFound, né, quero que ele jogue um Exception, né, para não encontrar, só que ele repasse a Exception ali do nosso repositório, né. Então, o repositório de fato eu vou mocar, UnitOfWorks, também vou precisar mandar, né, mocado, mas eu nem vou precisar do meu UnitOfWorks, porque eu não vou passar nele, eu nem vou querer verificar se passou ou se não passou, então eu já posso colocar ele direto aqui, cadê o nosso UseCase? Aqui, ok, somente o repositório, também não vou precisar do exemplo, o repositório eu vou fazer que sempre que ele executar, ele vem aqui e dá um Close, é isso mesmo.

**[01:08]** E vai ter um New, né, NotFoundException, opa, na verdade esse aqui é o NotFoundException, e esse NotFoundException vai ser só um NotFoundException. Vamos trazer ele da Application, ok, aquela hora eu acho que eu devo ter colocado aqui sem querer um, não, não estou ok, porque apareceu um OuterException, né. Ah, cadê, então aqui NotFoundException, esse cara vai dar, né, aqui então pode ser um Git qualquer, que eu já não preciso me importar com qual Git vai ser, NewGit. Bom, o UseCase está aqui, tá, é que eu preciso dar o Logit, né, não é somente esse cara, ah, mas aqui eu posso acabar usando o mock.off, acho que assim ele já vai dar certinho o que eu preciso.

**[02:03]** Ah, ok, vamos perfeitar aqui, vou executar a Action, e esse cara ele vai dar um Exception no repositório, vai dar um NotFoundException, então essa Action agora eu espero que ela jogue um Exception sim dessa vez, né. Should, ShouldThrowActions, e aí eu só coloco aqui o tipo da Exception, que é NotFoundException, e eu não preciso nem mensagem, etc, porque a gente já testou lá na nossa agregação, né, a gente só precisa testar se ele está repassando o Exception para fora mesmo, se eu venho aqui, cadê o nosso novo teste, eu pus o nome certo aqui e coloquei, DirectCastMember, aqui, esse teste aqui, vamos ver se ele roda, perdão, em tese, né, já é para estar rodando, porque a nossa agregação, ela já solta esse Exception para cima e a gente não fez nada que barraria esse Exception.

**[03:01]** Opa, boa, então ele chegou até o final sim, né, a gente deu aqui o await, ele tem que soltar esse Exception, foi o que realmente chegou, vamos rodar todos os testes orientados novamente. Bom, belezinha, então o DeleteCastMember também, o UseCase puxado, testamos ali o caminho feliz e também os FormerCase, né, que é só quando não encontrar, o restante é para dar certinho, a gente já está verificando que o Exception está chegando aqui, né, está chegando aqui para fora, então, em tese, era isso, né, esse cara aí, era isso que a gente precisava verificar e testar e dar certinho, então, beleza, e bom, na próxima aula a gente parte para o nosso próximo UseCase aí, que vai ser o UpdateCastMember, e aí, fechando ele, a gente vai para a questão da listagem ali, do Search, e aí a gente fecha os UseCase também, beleza, muito obrigado por estar comigo e até a próxima aula, hein, valeu, abração.

---

← [Implementando o DeleteCastMember](../m12-use-cases-castmembers/f336-m12-a10-implementando-o-deletecastmember.md) · [Teste do UpdateCastMember](../m12-use-cases-castmembers/f336-m12-a12-teste-do-updatecastmember.md) →
