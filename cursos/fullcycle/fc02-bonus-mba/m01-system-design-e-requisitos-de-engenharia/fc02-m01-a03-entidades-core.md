---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Bônus MBA"
modulo: "System design e requisitos de engenharia"
aula: 3
titulo: "Entidades Core"
duracao: "03:27"
status: transcrita
conteudo_id: 15976
video_id: "5affc7ad-6582-42df-b525-590097d5ab07"
temas: []
---

# Entidades Core

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Bônus MBA](../fc02-bonus-mba.md) › [System design e requisitos de engenharia](fc02-m01-system-design-e-requisitos-de-engenharia.md)

← [Plano de capacidade](../m01-system-design-e-requisitos-de-engenharia/fc02-m01-a02-plano-de-capacidade.md) · [Design de API](../m01-system-design-e-requisitos-de-engenharia/fc02-m01-a04-design-de-api.md) →

## Resumo da plataforma

### Entidades core e identidade
Entidades core são os recursos centrais do domínio que o sistema precisa reconhecer como elementos distintos e rastreáveis. Elas importam porque organizam o problema em partes estáveis antes de decidir API, banco de dados ou fluxo interno. Uma entidade não é apenas um dado solto: ela representa algo único no sistema. Por isso, identidade é o critério principal, geralmente expressa por um ID ou outro identificador único.

### Como extrair entidades do requisito
Retomando o requisito funcional já estabelecido, a forma prática de começar a modelagem é procurar os substantivos que representam recursos do problema. Essa técnica não resolve tudo sozinha, mas funciona como um filtro inicial muito eficiente para sair da linguagem de negócio e chegar aos objetos centrais do sistema. O objetivo não é listar qualquer palavra do texto, e sim identificar aquilo que precisa existir como elemento próprio no domínio. Quando o substantivo representa algo único e relevante para o caso de uso, ele é um forte candidato a entidade.

### Aplicação no cenário de solicitar corrida
No cenário em que o passageiro solicita uma nova corrida a partir de uma localização e um destino, surgem imediatamente alguns candidatos claros: passageiro, corrida, origem e destino. Passageiro é uma entidade porque o sistema precisa distinguir um usuário específico dos demais. Corrida também é uma entidade porque cada solicitação precisa ser identificável individualmente. Origem e destino aparecem como partes relevantes do fluxo, pois estruturam a solicitação e se relacionam com a corrida.

### Relações entre entidades
Identificar entidades isoladamente não basta; o valor real aparece quando suas relações ficam explícitas. Uma corrida se conecta a um passageiro e também a uma origem e a um destino, formando a estrutura mínima do caso de uso. Essas relações ajudam a enxergar como os dados circulam e quais associações o sistema precisa preservar. Esse passo prepara o terreno para modelagem de persistência e para o desenho dos recursos expostos externamente.

### Entidade versus atributo
Nem todo termo extraído do requisito deve virar entidade. O critério decisivo é verificar se o elemento precisa existir como recurso único e referenciável, em vez de apenas descrever outro recurso. Quando há identidade própria, faz sentido tratá-lo como entidade; quando o termo apenas caracteriza outra entidade, ele tende a ser atributo. Essa distinção evita inflar o modelo com objetos desnecessários e mantém o domínio alinhado ao problema real.

### Ponte para API e persistência
As entidades core funcionam como ponte entre o texto do problema e os artefatos técnicos que vêm depois. Ao saber quais recursos existem e como se relacionam, fica mais fácil estruturar tabelas, coleções, chaves e vínculos de persistência. A mesma organização também orienta a API, porque ações realizadas sobre entidades frequentemente se transformam em operações expostas pelo sistema. O foco aqui ainda não é fechar endpoint ou banco, mas construir a base conceitual que sustenta essas decisões.

## Transcrição

**[00:00]** Agora que a gente entendeu a ideia do plano de capacidade, a gente vai para um outro ponto aqui, que é, no final das contas, entidades relacionadas aos nossos recursos. Então, assim, entidades relacionadas. Então, o que é uma entidade relacionada aí? Ou seja, quais são os principais componentes que são únicos no sistema que acabam representando parte dos meus requisitos funcionais? Normalmente, o que a gente faz para definir essas entidades é o que normalmente?

**[00:47]** normalmente são substantivos substantivos relacionados aos requisitos funcionais eu vou dar um exemplo aqui para você exemplo a gente tem esse requisito funcional aqui do passageiro barro cliente. Ele solicita uma nova corrida a partir de uma localização e um destino. Então, olha só que interessante. Quais são caras que eu posso utilizar aqui como entidade? Passageiro, certo? como entidade, passageiro, certo? Ele solicita uma nova corrida a partir de uma localização, né? E também essa localização pode ser também um destino, né?

**[01:39]** Então eu posso ter origem e destino, né? Origem e destino. Então se você perceber, com apenas uma lida em um requisito funcional, eu já consegui pegar de cara algumas entidades que elas vão estar relacionadas para que eu consiga aí saber, por exemplo, no final, como que eu modelo uma API, um banco de dados, o relacionamento entre os componentes, tá? Então, entidades relacionadas ou entidades relacionadas ou entidades core do sistema ela faz com que você consiga visualizar pedaços de um caso de uso conseguindo ter uma interação.

**[02:27]** Então, isso aí é um ponto importante. Uma dica que eu dou para você também é que toda vez que essa entidade realiza uma ação, normalmente essa ação acaba, entre aspas, definindo um endpoint na nossa aplicação. Mas isso a gente fala daqui a pouco, tá? Então, somente para você saber, entidades relacionadas barcó, pelo core da aplicação, normalmente são substantivos relacionados aos requisitos funcionais, tá? E toda vez que a gente fala de entidade, a gente está falando de algo único, ou seja, possui ID. Por que possui ID? Eu tenho um cliente que tem um ID. Eu tenho uma localização que ela tem um ID de alguma forma.

**[03:14]** Uma corrida, ela tem o número da corrida. Tudo que é único, normalmente, é uma entidade. Fechou? Então, vamos nessa para o nosso próximo passo agora aqui.

---

← [Plano de capacidade](../m01-system-design-e-requisitos-de-engenharia/fc02-m01-a02-plano-de-capacidade.md) · [Design de API](../m01-system-design-e-requisitos-de-engenharia/fc02-m01-a04-design-de-api.md) →
