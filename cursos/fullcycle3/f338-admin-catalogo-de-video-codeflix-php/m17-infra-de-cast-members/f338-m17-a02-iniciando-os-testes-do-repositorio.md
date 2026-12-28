---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Infra de cast members"
aula: 2
titulo: "Iniciando os testes do repositório"
duracao: "06:33"
status: transcrita
conteudo_id: 8143
video_id: "4e3fe731-35a0-4ff2-b42e-03c7274bd09e"
temas: []
---

# Iniciando os testes do repositório

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Infra de cast members](f338-m17-infra-de-cast-members.md)

← [Criar teste do model migration e factory](../m17-infra-de-cast-members/f338-m17-a01-criar-teste-do-model-migration-e-factory.md) · [Testes de integração e implementação do insert de cast members](../m17-infra-de-cast-members/f338-m17-a03-testes-de-integracao-e-implementacao-do-insert-de.md) →

## Transcrição

**[00:00]** Continuando, então agora nós vamos criar a nossa camada de infra, não mais a camada de infra, agora é exatamente o repositório, o repositório de Cache Member, e vamos começar primeiramente pelos testes, porque os testes que vai gerar exatamente uma implementação justamente dessa nossa implementação real. Então vamos lá. Vou botar o projeto aqui para gerar uma nova Clash Test, onde está ficando nossos testes de Feature, no caso da camada de infra, também de Feature, Testes, Feature, App, Repositories, temos o diretor eloquente, o nome do teste, vamos conseguir a mesma nomenclatura, poderia simplesmente comprar de um arquivo que já existe, é interessante caso você já tenha pego a dinâmica, mas aqui eu vou fazer do zero de novo. Vamos criar um teste aqui, vai chamar justamente Cache Member, como é que eu coloquei o nome dos outros?

**[00:51]** Cache Member, eloquente e repositor. Repositório. Não esqueça do sufixo teste, aí eu tenho que passar agora o namespace, colocar o namespace, ele está dentro de App, Repositories, eloquente. Fica meio redundante, já que está dentro do namespace eloquente, e coloco de novo o nome eloquente, mas é gosto. Criou certinho o namespace correto, maravilha. Primeira coisa que a gente vai fazer aqui, exatamente como a gente já fez nos outros, que é esse aqui, cria o nosso gráfico e já declara o nosso repositor.

**[01:38]** Copiar aqui só para adiantar. Aqui a gente importa o nosso Cache, que ainda não existe, é o nosso Cache Member, eloquente e repositor, ele vai ser dentro do Model, que é justamente o nosso Cache Member. Então, o que eu vou fazer aqui? Eu vou definir o namespace desse nosso repositório, não use, vai estar dentro de App, Repositories, eloquente, com o nome de Cache Member, eloquente e repositor. Pronto, o nosso teste já definiu o que tem que ficar nesse namespace aqui. Vou importar o nosso Model, que é justamente o nosso Cache Member. Eu vou renomear ele aqui para Model, vou importar também o Cache Member, que é a nossa entidade, vou renomear ela para Entity, e vou chamar de Entity Cache Member, aí fica o meu critério, deixar apenas Entity, porque a gente já tem bem essa ideia de que a separação Model é Model, entidade é o coração da nossa aplicação.

**[02:48]** Tá certo, nossos imports, aqui a gente tem que criar a escada, por isso está na meia, porque a gente não criou ela ainda. Então vamos criar isso, justamente para fazer passar, não passar o teste, mas pelo menos parar de encher aqui, porque essa flecha não existe. Então vamos criar ela. Vai estar dentro de App, Repositories, Eloquente, e vai ficar aqui dentro. Vou colocar o namespace, já tenho ele definido aqui. O nome da classe é esta, e beleza.

**[03:39]** Aqui já tem que parar de encher, vamos ver, parou, beleza, deu certinho. Se eu pressionar o ctrl aqui, consigo abrir, então está tudo certo. Próximo passo, eu tenho que garantir que este cara aqui realmente está implementando a interface, que é justamente a interface do nosso domínio, a interface do repositório que define exatamente como que vai lidar com este repositor, este agregado. Vamos chamar aqui de test-set-implement-interface-repositório. Estou verificando, se você quiser pressionar o nome de qualquer jeito, tanto faz, não importa o nome, mas está conveniente para fazer, então eu vou verificar se isto aqui está implementando a interface.

**[04:32]** Então o que é que a gente vai fazer? Eu faço um disso. Password instance off, então vou verificar o que é esperado, o que implementa a interface, que é justamente a nossa test-member, então vamos chamar uma repositor-interface. Vou verificar se importou certinho, importou, lá do nosso domínio, perfeito. Vou verificar se isto aqui está implementando a interface, se eu rodar, não vai passar, e não tem que passar mesmo, porque a gente não implementou ainda. Se eu rodar este teste aqui, falhou, justamente porque não está implementando. Você pode ver aqui, está falhando justamente por este motivo. Então, eu vou vir aqui agora e vou fazer implementar esta interface.

**[05:18]** Justamente a interface, test-member, repositor, repositório, interface. Agora está dando erro, porque como implementar a interface, você tem que implementar todos estes métodos que a gente definiu aqui. Aqui eu vou nome ctrl-d. Ok. Vou cortar este test-member, que é justamente a entidade. Vou usar o terno aqui, para chamar o teste-member, entidade, até abrir o terno. Beleza. Tem que importar esta interface. Ok.

**[06:12]** Se eu rodar aqui agora, já passou, beleza. Então, a gente já criou o nosso repositor, já criamos ele aqui, e também já fizemos ele implementar a interface que precisa. Agora a gente vai fazer os outros testes para garantir os demais comportamentos do nosso repositor. Então é isso aí, e bora para as próximas aulas.

---

← [Criar teste do model migration e factory](../m17-infra-de-cast-members/f338-m17-a01-criar-teste-do-model-migration-e-factory.md) · [Testes de integração e implementação do insert de cast members](../m17-infra-de-cast-members/f338-m17-a03-testes-de-integracao-e-implementacao-do-insert-de.md) →
