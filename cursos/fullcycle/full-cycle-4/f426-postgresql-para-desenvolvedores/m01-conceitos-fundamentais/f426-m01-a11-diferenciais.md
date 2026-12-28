---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "PostgreSQL para desenvolvedores"
modulo: "Conceitos fundamentais"
aula: 11
titulo: "Diferenciais"
duracao: "04:12"
status: transcrita
conteudo_id: 18691
video_id: "5fd44599-147c-4e23-91fc-90279184afc2"
temas: []
---

# Diferenciais

[Full Cycle 4.0](../../00-full-cycle-4.md) › [PostgreSQL para desenvolvedores](../f426-postgresql-para-desenvolvedores.md) › [Conceitos fundamentais](f426-m01-conceitos-fundamentais.md)

← [MVCC na pratica](../m01-conceitos-fundamentais/f426-m01-a10-mvcc-na-pratica.md) · [Dados avançado](../m02-avancando/f426-m02-a01-dados-avancado.md) →

## Transcrição

**[00:00]** Bom pessoal, então vamos lá para o nosso segundo módulo do curso de Postgres, que a gente vai falar um pouco dos diferenciais. A gente passou no módulo anterior sobre alguns conceitos de alguns serviços, de algumas funcionalidades que o Postgres utiliza e acho que a gente pode se aprofundar um pouquinho mais agora. Então assim, a gente falou do MVCC no módulo anterior, que o MVCC é o coração do Postgres aqui. É o que faz ele se destacar perante outros bancos de dados, como a gente comentou. Isso, e o que a gente vai falar um pouco aqui nesse módulo, que são os diferenciais e vantagens do Postgres, é o que leva ele a ser escolhido por grandes empresas, né?

**[00:49]** Acho que a gente pode citar algumas aqui, a Apple, por exemplo, a Netflix. Essas empresas escolhem o Postgres como banco de dados exatamente por essa robustez que ele apresenta. Ele traz robustez, conformidade e extensibilidade. Então vamos falar um pouquinho desses diferenciais aqui. Vamos lá. Ele é mais do que um banco de dados nacional. Por quê? Ele é o banco de open source, ele é o banco open source com a maior aderência ao padrão SQL. Isso significa que ele é previsível e confiável. A reputação do Postgres é de quase nunca corromper dados.

**[01:37]** Ele é reconhecido por isso. Ele implementa todas as propriedades do ACID de forma rigorosa. E é fundamental para sistemas que são... críticos, como a gente falou um pouquinho também disso no módulo 1. O PostGIS pode ser considerado mais do que um banco de dados até, ele é quase que uma plataforma de dados. Ele permite que você adicione funcionalidades através de extensões. Você quer dados geográficos especificamente, tem o PostGIS. Você quer... Séries temporais, nossa, muito específico, mas se você quer séries temporais, você pode instalar o TimescaleDB.

**[02:25]** Existem extensões para o dia a dia do desenvolvedor também, que ajudam a encontrar quais consultas estão mais lentas, ou até extensões que permitem que você consulte tabelas em outro banco de dados, como MySQL, como se fosse uma tabela local. Então ele permite essa... extensibilidade, como eu falei. Essa extensibilidade, junto com a conformidade ao SQL e a robustez, é o que leva ele a ser escolhido para missões críticas, vamos dizer assim. Deixa eu citar algumas outras extensões, como... Deixa eu pensar aqui.

**[03:14]** Ah, essa que eu falei, por exemplo, de consultar... Tabelas de outros bancos. É o FDW. Foreign Data Wrapper. Isso facilita muito. A integração entre alguns sistemas. Ou se você tem sistema legado, no seu fluxo. Ou sistemas que estão. Em arquiteturas, não padronizadas. Você consegue fazer um pouco. Facilitar um pouco a sua vida. Com essas extensões. Como o Postgres apresenta essa extensibilidade, ele também apresenta tipos de dados que são mais avançados do que aqueles tipos básicos. Vamos falar no próximo vídeo então um pouquinho sobre esses tipos de dados avançados, que permite que você use o banco de dados de uma forma muito mais inteligente.

**[04:08]** Então vamos falar disso no próximo vídeo.

---

← [MVCC na pratica](../m01-conceitos-fundamentais/f426-m01-a10-mvcc-na-pratica.md) · [Dados avançado](../m02-avancando/f426-m02-a01-dados-avancado.md) →
