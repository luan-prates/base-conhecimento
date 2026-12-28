---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura Multitenant"
modulo: "Introdução à arquitetura multitenant"
aula: 3
titulo: "Exemplo do mundo real"
duracao: "04:06"
status: transcrita
conteudo_id: 16304
video_id: "c9333a0f-a5fb-4eef-abb8-6251c620aae3"
temas: []
---

# Exemplo do mundo real

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura Multitenant](../f416-arquitetura-multitenant.md) › [Introdução à arquitetura multitenant](f416-m02-introducao-a-arquitetura-multitenant.md)

← [Introdução sobre multitenant](../m02-introducao-a-arquitetura-multitenant/f416-m02-a02-introducao-sobre-multitenant.md) · [Diferença entre multi-tenancy e multi-instance](../m02-introducao-a-arquitetura-multitenant/f416-m02-a04-diferenca-entre-multi-tenancy-e-multi-instance.md) →

## Transcrição

**[00:00]** Olá pessoal, seja bem-vindo a nossa aula de exemplos do mundo real. Nessa aula nós vamos ver sistemas ou plataformas que nós usamos em nosso dia a dia, ou conhecemos ou já ouvimos falar, mas em nossa concepção ainda não tínhamos uma ideia da nossa visão de que eram plataformas multitenancy. Então a nossa intenção de hoje é trazer essa visão, abrir o leque da nossa visão, para que possamos enxergar realmente que a multitenância é uma coisa muito utilizada hoje. Em primeiro lugar, eu vou trazer plataformas, sites, multitenancy mais famosas globalmente falando. Todos nós hoje temos contas no Google, seja uma conta corporativa, uma conta individual. E para eles, cada domínio desse é um tenant, seja uma pessoa física ou uma eles cada domínio desse é um tênis tá seja uma pessoa física uma corporação a os seus fósseis uma ferramenta bastante conhecida para o meio de marketing vendas né ela é um CRM poderosíssimo na maioria das empresas de vendas setor de vendas e marketing trabalham com essa ferramenta e cada empresa dentro da plataforma do Salesforce, ela tem o seu próprio espaço lá dentro.

**[01:07]** E uma outra bem conhecida também, ferramentas para lojas virtuais e comércio eletrônico, é a Shopify. Cada loja virtual é um tenant dentro da Shopify. Todos eles têm a sua forma diferenciada de entender o que é um tenant, para a Shopify é uma loja, para o empreendedor que é um tênis né para chocar uma loja para o seu esforço também uma empresa mas no caso do Google pode ser uma empresa como também pode ser um usuário comum o nós né eu também exemplo de uso no Brasil nós temos a plataforma para muito microempreendedores bem conhecida líder do mercado que a conta azul ela tem uma plataforma uma rep, uma RP nuvem, SaaS, que trabalha com contabilidade e tudo mais. Para cada empresa dessa, cada cliente lá dentro é um tenant. A Pipify também é uma plataforma de automação de processos bem conhecida, também eles dividem ali a pessoa ou cliente como tenant, e a Red Station também é uma plataforma famosa de marketing vendas no nosso Brasil também para cada cliente que tem independente da ferramenta que usa ele é um tênis para a plataforma da rd station é mas o cliente ou empresa ela não é somente uma forma de classificar um tênis então nesse exemplo aqui eu queria também trazer outras formas de você é de classificar um tenant. Então neste exemplo aqui eu queria também trazer outras formas de você como classificar um tenant. No exemplo eu trouxe três situações, um portal de franquias, uma rede de clínicas ou uma rede de escolas e para eles três, um tenant pode ser uma filial.

**[02:38]** Uma clínica tem várias filiais, uma escola tem uma escola em Salvador, no Rio de Janeiro, em São Paulo, e aí cada escola nessa cidade pode ser um tenant, tá? Uma unidade, assim, né, pode ser uma unidade, vamos dizer, um bairro, né, de uma cidade, vários bairros terem uma clínica, tá? Como também pode ser grupos, né? O bem-vindo de uma clínica pode ser dividido em vários grupos e esses grupos também podem ser considerados um tenant dentro da ferramenta que está sendo usada, a plataforma SaaS que está sendo usada, neste caso, para esse tipo de aplicação. Ok? Então, no resumo do que nós queremos ver nessa aula, o modelo multi-tenant está praticamente em todos os grandes produtores SaaS que usamos hoje em dia, né? Google Space e nossos RPs e etc.

**[03:26]** Mesmo em sistemas internos também, a multitenância é usada para separar filiais, unidades ou grupos. E o ponto mais importante dessa aula, que ficou mais claro, o multitenância permite escalar com controle e reduzir custos drasticamente. Por isso virou o padrão da indústria. No momento que a gente tem um software que ele escala de acordo com a demanda, sem eu ter que investir em mais parque tecnológico, em mais pessoas para dar manutenção nesse parque, com certeza o custo é reduzido drasticamente. Tá ok? Na próxima aula, nós vamos falar sobre diferenças entre multi-tenant e multi-stance. Obrigado e vejo você na próxima aula.

---

← [Introdução sobre multitenant](../m02-introducao-a-arquitetura-multitenant/f416-m02-a02-introducao-sobre-multitenant.md) · [Diferença entre multi-tenancy e multi-instance](../m02-introducao-a-arquitetura-multitenant/f416-m02-a04-diferenca-entre-multi-tenancy-e-multi-instance.md) →
