---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Introdução aos modelos de autorização"
aula: 4
titulo: "O que é DAC e MAC"
duracao: "03:43"
status: transcrita
conteudo_id: 15784
video_id: "c11d2d2b-6e70-4a02-8d8d-eb7449492392"
temas: []
---

# O que é DAC e MAC

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Introdução aos modelos de autorização](f428-m07-introducao-aos-modelos-de-autorizacao.md)

← [O que é ACL](../m07-introducao-aos-modelos-de-autorizacao/f428-m07-a03-o-que-e-acl.md) · [O que é ABAC](../m07-introducao-aos-modelos-de-autorizacao/f428-m07-a05-o-que-e-abac.md) →

## Transcrição

**[00:00]** Existem outros modelos de autorização que são baseados na ACL. Nós vamos ver dois modelos que são muito famosos. O primeiro é o DEC, que é Discretionary Access Control, ou acesso de controle discricionário. Então, ele incorpora os mesmos princípios da ACL. CL, nós vamos ter um recurso ou um objeto, mas esse recurso ou objeto tem o seu devido proprietário, aquela pessoa que criou aquele recurso. Vamos pegar como exemplo um documento de texto. Então o proprietário tem total controle sobre esse recurso, que ele pode conceder ou revogar permissões daquele recurso para outros usuários.

**[00:46]** Então, se a Alice é dona de um documento de texto, ela pode conceder a permissão para a Bob editar aquele documento. Nós podemos ver isso muito bem em sistemas operacionais. Você vai criando seus arquivos e pastas. Você é dono desses recursos, você pode conceder essas permissões para outros usuários, independente da limitação da sua conta. Então isso é muito utilizado em Linux, Mac, Windows e sistemas operacionais de modo geral. O outro que nós vamos ver aqui também é muito utilizado em sistemas operacionais, mas ele tem uma pegada diferente, mas são os mesmos princípios também da CL.

**[01:33]** Mas o que vai acontecer é que nós vamos ter rótulos de segurança. Esses rótulos de segurança são ligados aos recursos, aos objetos Então eu posso ter um rótulo confidencial, um rótulo de secreto E aí eu tenho níveis de segurança que são atribuídos aos usuários Vamos pegar em questão de... Quando a gente vê confidencial e secreto, já estou imaginando logo organizações governamentais, então às vezes eu posso ter uma credencial nível de confidenciais, dependendo dessa credencial que eu tiver.

**[02:30]** Vamos supor que eu seja alguém gerencial ali na minha organização governamental, poderia acessar os dois, enfim. E aí, faça esse controle. Também isso pode ser usado em sistemas operacionais, você vai encontrar sistemas operacionais voltados para isso, que permitem lidar com esse tipo de abordagem, mas a gente poderia tudo bem importar isso para sistemas. Posso fazer essa implementação também. Mas existem outros modelos que também são inspirados na CL, ela é muito utilizada, mas é importante conhecer esses dois aqui. Quanto mais modelos nós conhecermos, vai ficar melhor a forma de implementação, que na verdade importa a princípio que a gente entenda esses modelos para saber escolhê-los ou combiná-los.

**[03:26]** A visão ao qual nós temos da autorização muda-se completamente quando você começa a se preocupar mais com a teoria e com os padrões. E aí a implementação vai se tornando uma consequência do seu conhecimento.

---

← [O que é ACL](../m07-introducao-aos-modelos-de-autorizacao/f428-m07-a03-o-que-e-acl.md) · [O que é ABAC](../m07-introducao-aos-modelos-de-autorizacao/f428-m07-a05-o-que-e-abac.md) →
