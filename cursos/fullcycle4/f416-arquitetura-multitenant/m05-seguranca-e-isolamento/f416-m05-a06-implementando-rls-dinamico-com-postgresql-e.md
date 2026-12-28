---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura Multitenant"
modulo: "Segurança e isolamento"
aula: 6
titulo: "Implementando RLS dinâmico com PostgreSQL e tenancy-aware query building"
duracao: "05:43"
status: transcrita
conteudo_id: 16333
video_id: "34fb5654-abaa-47e2-aaaa-5bfad14fc44d"
temas: []
---

# Implementando RLS dinâmico com PostgreSQL e tenancy-aware query building

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura Multitenant](../f416-arquitetura-multitenant.md) › [Segurança e isolamento](f416-m05-seguranca-e-isolamento.md)

← [Testes automatizados de isolamento](../m05-seguranca-e-isolamento/f416-m05-a05-testes-automatizados-de-isolamento.md) · [JWT com claims multi-tenant e separação de escopo](../m05-seguranca-e-isolamento/f416-m05-a07-jwt-com-claims-multi-tenant-e-separacao-de-escopo.md) →

## Transcrição

**[00:00]** Olá pessoal, seja bem-vindo à aula 4.6. Nessa aula vamos aprofundar um pouco mais sobre o uso do RLS em conjunto com a construção de queries voltadas para o TEM. Tudo bem? Então, a ideia aqui dessa aula é ter duas abordagens funcionando junto, assim como essa imagem das engrenagens funcionando em perfeita sincronia, tá bom? Qual é a vontade da nossa? É fomentar um isolamento sincronia tá bom Qual é a vontade da nossa é fomentar o isolamento mais robusta adicionando mais uma camada de validação com relação a filtragem do tênis tá bom a de um lado nos teu RLS dinâmica na parte do banco de dados e do outro lado vamos ter a filtragem pela aplicação que as regras de negócio e as consultas feitas ao banco terem a garantia da tenant ID, tá bom? Vamos recapitular ali o relógio de demanda no posto, né?

**[00:49]** Segue aquele mesmo caminho, a gente seta primeiro nas variáveis de seção o tenant ID e depois a gente aplica a regra voltada para aquele tenant, certo? Só que aí tem um detalhe, agora a gente não vai mais setar ali como eu fiz na outra aula diretamente no meu cliente de banco de dados a gente vai acertar agora via aplicação tá bom no momento que eu recebo um acionamento ali eu vou você tá ali com alternante daquela sessão que estou fazendo aquela operação tá é uma questão avançada também que a gente pode colocar em vez de eu ter esse código ali onde eu seto essa variável toda vez e essa filtragem eu posso também criar uma função encapsular essa regra de tenant ID num único local onde eu posso ser chamado de diversos locais isso é legal porque ocorre um reaproveitamento desse código e também esse código fica centralizado no local único para facilitar a manutenção no futuro e um detalhe também que a gente não pode esquecer a questão do admin né vai passar a questão de que quando eu for chamar o admin ele não vai funcionar os filtros ele vai trazer todos os dados tá então eu tenho um exemplo aqui essa função get curto-interno de onde eu retorno o id né eu tenho um exemplo aqui, essa função getCurrentTenantId, onde eu retorno o ID.

**[02:08]** Eu tenho aqui uma validação a ser superdminDBUser. Se for, retorna nulo porque não faz efeito. E se não for, eu posso colocar ali, pegar o tenant ID de acordo com a seção que eu coloquei. Do outro lado, vamos ter a aplicação. Todas as queries geradas pela aplicação têm que obrigatoriamente incluir o filtro do tenant ID e existe algumas formas de implementar tá uma delas é através da injeção de contexto tá que ela traz local do Java e o contexto da requisição ou eu posso fazer isso via o rms e frameworks ou criar padrões customizados tá vou mostrar vocês aqui um exemplo mas é em Java, usando o Spring Data JPA e Bernet Filter que é um código conceitual não quer dizer que esse exemplo aqui possa ir para a produção, o que a gente faz aqui, a gente tem uma entidade de produto onde eu crio um interceptor que é o Tendency Filter, ativo o filtro da seção do JPA então eu crio aqui o nosso produto, a class, está vendo?

**[03:05]** É uma entidade. E aí eu tenho uma seção aqui. Na seção eu pego a current session, onde vai estar injetado ali o tenant ID e seto está vendo o filtro aqui? Parâmetro tenant ID de acordo com get tenant, que é o contexto do tenant. Um exemplo no contexto do tenant, tá bom? em Go, eu não trouxe o Gorm, Um exemplo em Go, eu não trouxe o Gorm, mas eu trouxe aqui uma forma mais comum de se fazer, que é usando o SQL DB puro. Então, eu crio um middle que eu consigo, através da minha chamada HTTP, extrair ali a questão do tenant ID. Então, ele vai estar no meu contexto do Go, no meu contexto geral, né? Da chamada. E aí eu consigo injetar de forma automática diretamente ali na minha consulta, tá? Então eu passo ali a query args, normal, e é isso aqui, essa parte que a gente tem injetado automaticamente.

**[03:54]** Qual é a questão que a gente quer aqui? É sempre garantir a coerência da aplicação em banco de dados. A gente quer que aquelas engrenagens continuem perfeitas, funcionando em sincronia, tá? Qual o risco que a gente quer mitigar? Tendency ID inconsistente. A aplicação vai fornecer um Tendency ID no seu query ali e o banco de dados vai ter nas suas variáveis de seleção um Tendency? Não. Não vai ser legal, né? Então, onde é que a gente vai buscar essa fonte da verdade? É sempre no contexto de segurança da aplicação, tá? At aplicação através do JWT. Então essa sempre vai ser a fonte da verdade. Sempre validar e sincronizar o tenant ID em ambas camadas, de acordo com a seção ali, de acordo com o contexto, você tem que garantir que o tenant ID sempre seja atualizado e sincronizado com quem está fazendo aquela requisição. E o mais importante aqui é a base de todo o fundamento, né? Que é a questão de você garantir testes e garantir que a tua segurança aqui está muito bem robusta.

**[04:49]** Beleza? Pessoal, nós falamos nessa aula sobre a defesa em profundidade para isolar dados, né? Aquela questão de camada e de segurança e cada vez mais vocês se aprofundando. E o RLS no banco de dados mais o TenantW na aplicação, é um sinônimo de robustez. Você está garantindo dos dois lados que quem está fazendo aquela operação pertence àquele tenant e ele somente vai ter acesso àqueles dados. Isso é muito legal, pessoal. Eu recomendo que vocês usem, apliquem o máximo que vocês puderem. Não quer dizer que se você usar só o filtro do lado da aplicação vai estar errado. Não, não é. Mas vocês vão ver que você cada vez mais vai construir softwares e se garantindo em todas as camadas de teu software. Beleza? Na próxima aula vamos falar sobre JWT com claims, multi-tenancy, e como é que eu faço para separar esses escopos.

**[05:38]** Beleza? Obrigado e até a próxima aula.

---

← [Testes automatizados de isolamento](../m05-seguranca-e-isolamento/f416-m05-a05-testes-automatizados-de-isolamento.md) · [JWT com claims multi-tenant e separação de escopo](../m05-seguranca-e-isolamento/f416-m05-a07-jwt-com-claims-multi-tenant-e-separacao-de-escopo.md) →
