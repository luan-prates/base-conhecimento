---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura Multitenant"
modulo: "Modelos de arquitetura multitenant"
aula: 9
titulo: "Quando migrar entre os modelos"
duracao: "07:25"
status: transcrita
conteudo_id: 16316
video_id: "236ae4bb-2e32-43e1-9a6f-9417671961e7"
temas: []
---

# Quando migrar entre os modelos

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura Multitenant](../f416-arquitetura-multitenant.md) › [Modelos de arquitetura multitenant](f416-m03-modelos-de-arquitetura-multitenant.md)

← [Comparando os modelos](../m03-modelos-de-arquitetura-multitenant/f416-m03-a08-comparando-os-modelos.md) · [Trade-offs avançados entre os modelos](../m03-modelos-de-arquitetura-multitenant/f416-m03-a10-trade-offs-avancados-entre-os-modelos.md) →

## Transcrição

**[00:00]** Olá pessoal, seja bem-vindo à nossa aula de número 9 do nosso segundo módulo de Arquitetura Multitense. Nessa aula vamos falar sobre quando migrar entre os modelos. Você já tinha sua estratégia e por algum motivo está precisando migrar entre os modelos. Agora vamos falar das estratégias de transição dessas arquiteturas. Tudo bem? Por que a migração realidade para sais vamos lá o seu site evoluiu negócio clientes concorrência arquitetura deve se adaptar ao crescimento e não há necessidade e não é erro tá bom gente é evolução estratégica vou Como eu falei na aula anterior, a decisão estratégica é fundamental, mas não quer dizer que ela não evolua ao longo do tempo.

**[00:49]** Tá certo? Vamos lá entender agora os critérios de comparação. Primeira coisa é a questão de pressão de custos. Vamos dizer que você partiu por uma abordagem onde o teu custo é um pouco mais alto e ao longo do tempo você está sofrendo uma pressão para reduzir esse custo é um pouco mais alto e ao longo do tempo você está sofrendo uma pressão para reduzir esse custo. A infraestrutura é muito cara na cloud. Tá bom? Outra coisa é a necessidade de escalar. Começou a tua empresa a crescer muito rápido, o pessoal de vendas lá, de marketing, trabalhou muito bem e aí começou a chegar muito tenant, mais do que você esperava e aí você vai ter uma pressão ali para mudar essa forma de escalar o teu software. Requisito de segurança e conformidade, vamos dizer que saiu uma nova lei no mercado e aí você precisa se adequar a esse padrão, tá certo?

**[01:35]** E aí isso pode ser um fator que mude também. Performance está degradada, tá? Do jeito que está insustentável, muitos tenants estão reclamando de baixa performance, de lentidão no sistema, isso também pode acontecer de você precisar não mudar. Necessidade de customizar, vamos dizer que você adquiriu muitos clientes enterprises, e aí a demanda de personalizar o software está muito alta, e aí você precisa pensar uma forma de atender esses clientes, ok? E quais são os caminhos tipo de migração? De single tenant para share database isolante de esquema, tá? O motivo é custo e gestão simplificado, ou seja, você está num cliente que tem a infraestrutura dele, né? Mas aí você precisa migrar ele para, por exemplo, reduzir o custo, tá? Gerir num local único, mesmo que seja cada um teu tenant.

**[02:28]** Qual vai ser o desafio que você vai ter? Vai ser a aplicação consistente de esquema e a migração de banco de dados inteiro. Ou seja, você vai pegar um banco de dados single tenant e colocar naquele esquema novo, tá? Então, você vai ter que ter uma aplicação consciente de esquema. Ou seja, a tua aplicação era voltada para um único banco, em um único esquema, agora você vai ter que fazer com que ela seja consciente ao esquema por TENET. Ou, vamos dizer, o caso do cliente já é isolante de esquema e você quer mudar ele para share de esquema. Qual o motivo? Massibilizar a escalabilidade, eficiência para milhões. Como eu estou chegando nos milhões ali, aí agora eu quero escalar isso a nível, vamos dizer, mundial. Quais são os desafios? Grandes alterações na aplicação, ou seja, você era single tenant, agora você está no isolated schema, sua aplicação já sabe trabalhar por schema e agora você vai ter que sair do schema e ir a nível de tabela. A cada tabela, a cada consulta vai ter o tema de aí de também a questão das migrations migrations vou deixar de ser de esquema né cada uma para uma única tabela tá bom e o caso contrário às vezes você tá encher de esquema tá deu aquele caso também do vizinho barulhento e você quer vamos dar um downgrade tágrade, tá bom? não é um downgrade, tá?

**[03:45]** mas mudar para o isolante de esquema ou seguir o tênis, né? compliance clientes premium performance, então vai ser o desafio, você vai ser extrair os dados de um tenant específico e realizar o provisionamento dedicado para aquele cliente, tá? esse vai ser o seu desafio tá bom tá entendido isso né gente então qual vai ser os desafios na migração independente de qual migração você fizer primeiro dela é downtime tá bom é que você vai ter que fazer minimizar interrompendo seu serviço entender janelas de imigração janela de downtime ou teu cliente integridade dos dados pode acontecer também a perda, a corrupção desses dados no momento ali que você estiver migrando de um modelo para outro a complexidade do código a reescrita da camada de acesso a dados vai ser impactado isolator de esquema era um você mudou para isolator de esquema que você vai começar a chavear por esquema e o outro você vai chavear por tabela no caso de coluna, tá?

**[04:46]** A performance após migração depois que você fizer a migração é garantir que o novo modelo mantenha a performance que tinha ou se o teu problema de migração foi performance que atenda a nova expectativa do cliente e também você tenha o plano de rollback tá bom? Vamos dizer que você fez toda a migração você fez todo um aparato ali um projeto mas lá no final quando tá em produção cliente não tá funcionando eu pôde roubeck imediato para que o cliente não fique sem trabalhar tá bom e vamos ver que boas partes na migração primeira dela é planejamento detalhado qual o escopo quais são os riscos e quais são as etapas que serão executadas e validações dessas etapas tá bom automatização se você puder automatizar através de ferramenta de etl isso vai reduzir erros e tempo tá bom em boas ferramentas no mercado pintar uma delas e pode te ajudar nessas migrações tá Independente do esquema, você já pode deixar fluxos prontos de migração, é só acionar e ser feliz, tá? Testes extensivos, gente, tudo que é cenário.

**[05:52]** Às vezes as pessoas gostam de codificar, principalmente empresas que estão em nível de startup, não tem a cultura de criar testes. O máximo de testes que você já poder ter, cenários extensivos, faça, tá? Você gan o máximo de teste que você já poder ter cenários extensivos faça tá você ganha muito depois desses testes o dom mudança drástica assim arquitetura esses testes vão lhe proteger então cubra o máximo de cenários possível comunicação transparência com equipes e clientes toda fase tal vamos evoluir estamos assim entende então a comunicação também é fundamental monitoramento pós-migração tá acompanhamento de perto tá é monitores telões é alarmísticas a depois que você migrar você ser acionado instantaneamente para você atuar proativamente antes do cliente reclamar Ok então gente espero que você tenha entendido os processos. Quando, como.

**[06:48]** Migração sempre é um processo complexo. Sempre. Mas às vezes ele é necessário. Porque a empresa não evolui. Você não tem como ser a mesma eternamente. Você vai evoluindo. A partir da sua jornada de vida. De uma empresa. O estratégico muda. O capitão mudou o leme do a direção do navio então você tem que ser safo e sempre identificar os gatilhos certos e sempre tem um bom planejamento tá bom é isso que eu queria trazer para vocês nessa aula na próxima vamos falar sobre trade-offs avançados entre os modelos Ok obrigado e até a próxima aula

---

← [Comparando os modelos](../m03-modelos-de-arquitetura-multitenant/f416-m03-a08-comparando-os-modelos.md) · [Trade-offs avançados entre os modelos](../m03-modelos-de-arquitetura-multitenant/f416-m03-a10-trade-offs-avancados-entre-os-modelos.md) →
