---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Testando repositório"
aula: 6
titulo: "Finalizando implementação de PropertyRepository"
duracao: "05:27"
status: transcrita
conteudo_id: 15081
video_id: "42f4ff4e-7ba6-4df8-9e61-42327cee83b8"
temas: []
---

# Finalizando implementação de PropertyRepository

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Testando repositório](f410-m05-testando-repositorio.md)

← [Implementando PropertyRepository](../m05-testando-repositorio/f410-m05-a05-implementando-propertyrepository.md) · [Criando testes de BookingRepository](../m05-testando-repositorio/f410-m05-a07-criando-testes-de-bookingrepository.md) →

## Transcrição

**[00:00]** agora que a gente já tem toda essa configuração pra gente fazer os outros testes aqui no caso do property a repository na parte do teste agora a coisa ficou um pouco mais fácil porque a gente já consegue salvar uma propriedade e eu vou então deixa eu só ajustar aqui deve salvar então eu vou nesse caso aqui, copiar esse cara. E aqui eu vou colocar deve retornar uma propriedade com id válido. Legal? Então, eu tenho a minha propriedade normal aqui que eu vou criar vou dar um save na minha propriedade e agora eu tenho que buscar a minha propriedade aqui então eu vou colocar aqui na hora de buscar eu tenho a minha save de property mas agora ao invés de usar o find one eu tenho que usar o meu repositório para ele retornar para mim no formato de entidade essa que está a grande proposta aqui.

**[01:07]** Property repository.findbyId. E o ID desse cara é 1 aqui para mim. Nesse caso não pode ser nulo. E eu tenho que retornar aqui o saved property aqui tem que ser get id tem que ser 1 e eu vou botar um nome aqui pra ele também expect saved property get name, tem que ser casa na praia, aqui pra mim beleza? então esse cara aqui deve funcionar quando eu rodar vai dar pau porque eu não tenho implementação do find tá aqui ó, método não implementado então vamos implementar esse cara agora aqui, pra gente garantir que tudo isso aqui tá funcionando então vamos lá, o property repository e esse cara é super simples de implementar também então vamos lá const property entity é igual a this.repository find one e nesse find one eu tenho que colocar aqui where id igual id e eu vou retornar a minha property aqui pra mim né, to domain property entity e em tese esse cara tá certo só não tá funcionando porque tá faltando o async aqui pra mim e esse property entity ele tá dando problema aqui pra mim e eu queria entender o porquê que ele está dando problema aqui para mim e eu queria entender o porquê que ele está dando problema

**[02:47]** vamos ver está falando que está missing um parâmetro, então vamos olhar ele retorna aqui uma promise, que é o find by id onde ele recebe um id aí eu tenho o property entity que faz uma busca Ele retorna aqui uma promise, que é o findById, onde ele recebe um id. Aí eu tenho o property entity, que faz uma busca, que aqui é um await. Aqui para mim. Era isso. Estava faltando um assim que é o await. Ali para mim. Agora, o que eu vou fazer, eu vou rodar esse cara pra mim e vamos ver se vai funcionar. Funcionou. Eu vou fazer aquela história de voltar NULL também ali pra mim.

**[03:40]** Que nem a gente fez no cara comum deve retornar nu quando uma propriedade é inexistente então vamos fazer aqui colocar deve retornar nu ao buscar uma propriedade inexistente. Então aqui eu nem preciso da minha propriedade, eu vou colocar property, na realidade é assim, const property é igual a await property repository find by de igual a 999 só pra gente colocar e eu espero que esse cara seja em branco aqui pra mim e esse meu teste rodou perceba que eu tô dando sempre um passinho maior que a perna, aqui nesse caso, para ele retornar nu ou não.

**[04:47]** Eu já implementei isso direto antes mesmo de criar o teste. Então perceba, galera, quando o teste é muito óbvio, e nesse caso para mim era, eu já dei um passo a mais. Se eu quisesse, eu não precisava fazer isso. Eu implementava para ele retornar bem estrito, e depois implementava pra ele retornar bem estrito e depois implementava novamente pra ele retornar nu, na minha opinião eu não precisava fazer isso, eu ia gastar tempo e o TDD fala que uma das regras é não faça teste óbvio pra mim isso aqui era óbvio se pra você não fosse, você poderia implementar passo a passo isso aqui, fechou? então, vamos nessa, porque a gente tem mais coisa vindo por

---

← [Implementando PropertyRepository](../m05-testando-repositorio/f410-m05-a05-implementando-propertyrepository.md) · [Criando testes de BookingRepository](../m05-testando-repositorio/f410-m05-a07-criando-testes-de-bookingrepository.md) →
