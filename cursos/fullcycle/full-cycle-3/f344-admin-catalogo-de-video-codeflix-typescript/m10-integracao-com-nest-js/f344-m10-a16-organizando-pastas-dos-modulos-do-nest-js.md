---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Integração com Nest.js"
aula: 16
titulo: "Organizando pastas dos modulos do Nest.js"
duracao: "08:12"
status: transcrita
conteudo_id: 11627
video_id: "553f9e03-7c85-4cc4-a9ef-04d4e02e324a"
temas: []
---

# Organizando pastas dos modulos do Nest.js

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Integração com Nest.js](f344-m10-integracao-com-nest-js.md)

← [Testes do DatabaseModule](../m10-integracao-com-nest-js/f344-m10-a15-testes-do-databasemodule.md) · [Melhorando registros de providers](../m11-api-rest-de-categoria/f344-m11-a01-melhorando-registros-de-providers.md) →

## Transcrição

**[00:00]** Bom, beleza? Continuando essa saga aqui no nosso CodeSuite, nossa admin do catálogo, para a gente poder fechar o capítulo, nós vamos organizar melhor as pastas ali do core junto com os módulos do nest, porque no momento está tudo dentro da source, e vai se tornando confuso para a gente poder trabalhar. É sempre bom a gente fazer essas organizações e não deixar para depois, porque acaba gerando ali um certo mal-estar na hora de você mexer com o projeto. Então, já vamos aqui para o VS Code. Como eu tinha falado para vocês, com o Node, a gente conseguiria muito bem ter um package JSON separado, criando essa aplicação core, poderia ser reusada e tudo mais, mas a gente pode fazer isso no módulo extra, não estou preocupado com isso, isso não vai ter interferência aqui no nosso projeto.

**[00:55]** Então, esse core, eu quero que ele permaneça dessa forma. Mas aí, eu vou criar uma pastinha que eu vou chamar de nest-mods, aí a gente vai colocar todos os módulos aqui, então, não vai ter esse tipo de confusão. Então, vamos fazer o seguinte aqui, eu vou mover, aí que a gente vai usar os testes para poder validar se está tudo ok. Eu vou mover o config para cá, aí vocês viram que o VS Code fala, você quer que atualize os importes? Sim, mas aí é acilada. Aí, eu vou mover o database também para cá e categoria.

**[01:45]** Então, nós temos os três aqui. Certo? Já vamos fazer a primeira execução. Segundo o Jest aqui, os importes foram feitos de forma errada, está vendo? Então, a gente tem aqui, vamos fazer uma avaliação. Parece que o controller já quebrou. Também tem como a gente fazer um alias, mas isso vai com a configuração posterior. Vamos colocar aqui. Os outros, está dando erro porque a gente não está usando as variáveis, beleza. O VS Code é uma peça, ele deveria nos ajudar aqui com esses importes.

**[02:34]** Onde mais que ele quebrou? Ele quebrou no teste também da categoria. A gente vai refazer esse teste ainda. Na verdade, opa, não. Tenho que ter cuidado, que é o nosso configmod, né? Por que ele está dando zika? Na verdade, acho que é porque eu não tinha rodado na última aula todos os testes. Ah não, agora ele deu erro aqui, foi no outro, né? O... O que é que ele está fazendo? Ele está fazendo o mesmo erro que eu fiz na última aula. O erro aqui foi no outro, né? No... DatabaseMod, aqui. Então, vamos...

**[03:23]** Desimportar esses dois. Aqui eu vou importar novamente. Aí, onde mais que ele está cheando? CategoriaMod, parece que ele afetou tudo, né? O VS Code, antes não era assim. Então, aqui tem o CategoriaMod, o nosso repositório. Vou salvar de novo. E agora, qual o arquivo que ele deu? Dentro do teste do database. A gente já não tinha importado aqui, hein? Ou eu estou enganado? Agora sim. Tem que tirar os console.log também, mas isso é detalhe.

**[04:11]** Beleza, então já temos aqui uma melhoria, né? Porque... Agora, quando eu fecho esse projeto, esse controller aqui não precisa, depois a gente pode remover e tal. Vamos até fazer aqui já a remoção disso. Inclusive, vou até aproveitar aqui nesse teste. Não, o teste eu não vou remover agora, porque a gente reaproveita ele depois. Mas vamos tirar esse cara, esse cara e esse cara. E aqui no AppMod, então vou tirar aqui e aqui. E até mesmo... Ah lá, ele não mudou os importes, né? Então, aqui eu tiro esses dois.

**[04:58]** E já vamos aproveitar... Já fazer a importação, beleza. A gente pode avaliar também, isso aqui é fácil, com o npx teste-fe, menos menos, no emit. Ele vai dar, ó, tem umas dicas, beleza. Então, fizemos aqui uma boa refatoração, mas aqui ainda eu não estou satisfeito, porque às vezes a gente pode ter alguma coisa aqui, categório, com esse categório e esse aqui. Eu quero fazer uma mudança de colocar sempre um módulo no final. Então, eu vou fazer aqui, uma mudança de colocar sempre um módulo no final. Então, tá vendo? Ele está fazendo aqui a atualização de novo. Lá vem o VS Code não cumprindo o trabalho dele. E aqui módulo também.

**[05:48]** Tá, atualizou tudo, né? Vamos dar uma olhada aqui com o teste-fe menos. Aí já deu as dicas. Então, eu prefiro reimportar tudo do que mexer ali em cima, correr o risco de ter erro. Então, pronto. Então, agora sempre vai ser nestmods, com o módulo ali como prefixo. Aí vamos rodar aqui novamente. Tem mais coisa no controller? Então, tem esse aqui. Tem coisa esquisita aqui, peraí.

**[06:38]** Sabe o que ele jogou? Olha que estranho. O teste continua aqui, mas ele criou uma pasta... maluca aqui. Então, não tem nenhum erro. E agora é justamente o teste, o teste que vai garantir que está tudo ok. Então, passou tudo. Vamos executar todos os testes. Agora ele vai executar tudo desde lá do core. Nossos testes estão executando até rápido. E aqui a gente já tem um teste ali executando com uma SQL. A gente pode até dar uma olhada aqui A gente tem os tempos aqui, mas daria para poder ver.

**[07:27]** Enfim. Então, temos essa organização. A gente vai criando os outros módulos aqui e deixa o core. Ele fez isso, olha que loucura. Eu não sei se eu estou fazendo alguma coisa errada, mas ele criou um categories ali em cima. Então, tenho as duas pastinhas ali. Com o main fica muito mais enxuto. Vamos rodar de novo os testes só para poder validar. Vou executar todos novamente. Então, ficou de bola. Está tudo testado, tudo validado. Então, acreditamos que a nossa aplicação está funcionando. Agora, bora partir para API de categoria, pessoal. Então, é isso aí e até a próxima.

---

← [Testes do DatabaseModule](../m10-integracao-com-nest-js/f344-m10-a15-testes-do-databasemodule.md) · [Melhorando registros de providers](../m11-api-rest-de-categoria/f344-m11-a01-melhorando-registros-de-providers.md) →
