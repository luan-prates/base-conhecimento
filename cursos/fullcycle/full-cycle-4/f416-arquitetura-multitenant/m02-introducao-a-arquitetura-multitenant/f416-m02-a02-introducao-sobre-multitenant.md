---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura Multitenant"
modulo: "Introdução à arquitetura multitenant"
aula: 2
titulo: "Introdução sobre multitenant"
duracao: "08:01"
status: transcrita
conteudo_id: 16303
video_id: "97e8a09f-6267-491e-abca-a5c682ff19ad"
temas: []
---

# Introdução sobre multitenant

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura Multitenant](../f416-arquitetura-multitenant.md) › [Introdução à arquitetura multitenant](f416-m02-introducao-a-arquitetura-multitenant.md)

← [Abertura](../m02-introducao-a-arquitetura-multitenant/f416-m02-a01-abertura.md) · [Exemplo do mundo real](../m02-introducao-a-arquitetura-multitenant/f416-m02-a03-exemplo-do-mundo-real.md) →

## Transcrição

**[00:00]** Olá pessoal, seja bem-vindo ao primeiro módulo de Arquitetura Multitenancy. Neste módulo nós vamos falar sobre a introdução do que é uma arquitetura multitenant. Vamos rapidamente dar uma olhadinha na nossa agenda. Nós vamos falar sobre o que é multitenancy. Você poder ver também de onde surgiu esse termo multitenancy. Exemplos do mundo real. Vamos também ver a diferença entre multtenant e multi-instance, vantagem de vantagens em cada caso, e o que vamos aprender realmente neste curso, e alinhar nossas expectativas. Antes de mais nada, o que é multi-tenancy? Imagine, em uma aplicação multi-tenant, vários clientes, ou tenants, ou locatários também, é um outro termo usado, eles compartilham a mesma aplicação e infraestrutura, mas os dados são isolados.

**[00:51]** É como um prédio comercial, todos usam o mesmo prédio, mas cada empresa tem sua própria sala, fechadura e segurança. Dantas, de onde surgiu esse termo, a palavra multi-tenancy? Antes da nuvem, empresas compravam servidores e instalavam os sistemas localmente e precisavam de uma equipe para dar suporte. Isso era caro, lento e difícil de escalar. Esse modelo era chamado de single tenant tradicional. Um cliente, uma infraestrutura, uma única instância. A virada de chave veio com a computação em nuvem, onde termos como elasticidade, automação e pay-as-go, ou pagamento conforme uso, plataforma como AWS, Azure e Google Cloud, tornaram possível entregar software para milhares de clientes de forma centralizada.

**[01:51]** Com isso nasceu o modelo SaaS moderno, e o multi-tenancy surgiu como uma necessidade natural de escala. Com ele, empresas passaram a compartilhar a aplicação entre diversos clientes, mantendo o isolamento lógico dos dados. Imagine como era antes da nuvem. Normalmente uma empresa de grande porte precisava ter profissionais especializados, ter uma sala refrigerada e tudo mais. Então precisava ter um parque tecnológico e pessoas especializadas para manter esse parque. Além dos custos como energia refrigeração manutenção predial e tudo mais né então imagine como era ter uma infraestrutura própria né cada cada instância ou baia desse hack né você dizer assim era um servidor podia ser um servidor de aplicação um servidor de rede um servidor de banco de dados servidor de banco de dados, um servidor de arquivos e etc.

**[02:47]** E muitas das vezes, para uma empresa de médio ou grande porte, um único computador, vamos chamar assim, ele não atendia todos os cenários, ou até mesmo uma única aplicação precisava de um ou mais componentes como este. Um servidor de aplicação e também precisava de um servidor de storage para armazenar, por exemplo. Imagine também os equipamentos, acessórios que precisavam ter para manter a comunicação, como o rack para sustentar esses equipamentos, os suítes, os roteadores e todo o cabeamento estruturado que era necessário ter para poder toda essa comunicação estar funcionando e todo o pessoal especializado em dar manutenção e instalação nesses equipamentos. Imagine também o custo de profissionais altamente capacitados para cada tipo de tema, para cada tipo de recurso, de aplicação, se precisava de profissionais que entendessem daquele tema em específico.

**[03:44]** A refrigeração também, como eu falei, esses equipamentos ficavam em uma sala, eles precisavam estar sendo refrigerados, principalmente com o alto uso, a quantidade de uso, esses equipamentos iam aquecendo e precisavam estar em uma temperatura legal para que eles pudessem funcionar bem e ter uma longevidade. E também essas salas normalmente eram chamadas de salas-cofres. Elas precisavam ter recursos de segurança, crachá, biometria e vigilância CFTV e tudo mais. Controle de acesso. E isso eram consideradas instâncias isoladas, por mais que estivessem no mesmo prédio, na mesma sala, mas eram sim configurações e instâncias isoladas, aplicações isoladas por mais que tivessem no mesmo prédio na mesma sala mas eram sim configurações e instâncias isoladas aplicações isoladas dentro da mesma empresa na corporação e isso gerava um custo muito alto para empresa tá imagine todo esse esse parque tecnológico esse apetite tecnológico ele era custoso para empresa então isso era a nuvem né, se dizer assim, é chamada on-premise hoje.

**[04:48]** Quando invento de evoluir esse modelo de eu não ter que ficar sempre comprando novos servidores, a minha aplicação ia crescendo ou o número de clientes iam crescendo, surgiu a necessidade de evoluir esse modelo para que esses computadores estivessem na nuvem. Isso ia dar mais elasticidade e automação para que as corporações crescessem de acordo com a sua necessidade. No momento em que a quantidade de serviços ia ampliando, a quantidade de banco de dados, de servidores, de aplicações ia ampliando, eu posso elasticamente crescer de acordo com a minha necessidade ou reduzir também de acordo com a minha necessidade. E também automatizar esses processos. Eu ia evoluindo de acordo com a escala ao qual a minha aplicação ia crescendo.

**[05:42]** E com isso, eu gerava também um compartilhamento com isolamento imagine eu você tem uma aplicação ao qual você espera na ws por exemplo você não sabe onde é que realmente fisicamente está aquele servidor ao qual está hospedado a tua aplicação né e a ws ela garante toda a manutenção desse parque tecnológico, antigamente ao qual nós éramos responsáveis por manter esse parque. E ela entrega um serviço onde ela garante o isolamento daquela rede, daquele recurso computacional nosso, dos outros clientes dela. Então, ela entrega essa infra para a gente, mas garante que essa infra, por mais que esteja no mesmo servidor, no mesmo rack, no mesmo prédio, ela esteja isolada por cada cliente que contratou aquele serviço.

**[06:34]** E com isso, automaticamente, gera uma redução de custos. Um único servidor antigamente, ao qual era custoso, era caro comprar um servidoridor era para atender uma única empresa agora você tem um parque de servidores né que atende em empresas tá no servidor também atendem como um parque gigante como a Google EA da Bia se tem atende vários outros clientes também com isso ela gera também uma redução de custo para ela e uma automação automatização melhoria dos cursos com da empresa né e isso foi o a principal motivação da ampliação da arquitetura muito tênis então um resumo né do que que nós vimos agora nós entendemos ali como era o modelo antigo que ele era físico e isolado. A nuvem, ela trouxe esse recurso, essa facilidade de ter elasticidade e automação desses recursos.

**[07:31]** E o Multitenance, ele nasceu para escalar o SAIS com eficiência. Ou seja, a gente consegue ter o nosso software service, nosso software como serviço com eficiência. Ou seja, com as técnicas da arquitetura multitenant se nós conseguimos gerir melhor o nosso site. Espero que vocês tenham entendido, que vocês tenham gostado desse resumo introdutório e na próxima aula nós vamos ver exemplos do mundo real. Até mais!

---

← [Abertura](../m02-introducao-a-arquitetura-multitenant/f416-m02-a01-abertura.md) · [Exemplo do mundo real](../m02-introducao-a-arquitetura-multitenant/f416-m02-a03-exemplo-do-mundo-real.md) →
