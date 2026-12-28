---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura Multitenant"
modulo: "Modelos de arquitetura multitenant"
aula: 1
titulo: "Visão geral dos modelos"
duracao: "07:01"
status: transcrita
conteudo_id: 16308
video_id: "04c8b553-e0cd-4440-b79a-e27df219d9ed"
temas: []
---

# Visão geral dos modelos

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura Multitenant](../f416-arquitetura-multitenant.md) › [Modelos de arquitetura multitenant](f416-m03-modelos-de-arquitetura-multitenant.md)

← [Agenda](../m02-introducao-a-arquitetura-multitenant/f416-m02-a06-agenda.md) · [Modelo Single-Tenant](../m03-modelos-de-arquitetura-multitenant/f416-m03-a02-modelo-single-tenant.md) →

## Transcrição

**[00:00]** Olá pessoal, seja bem-vindo a nossa primeira aula do segundo módulo de nosso curso. Nesta aula vamos ter uma visão geral dos modelos que nós veremos sobre arquitetura multi-tenancy. Antes de começar, vamos falar sobre a importância da escolha do modelo correto. O primeiro fator que vai nos influenciar sobre escolher o modelo certo é a decisão estratégica fundamental. influenciar sobre escolher o modelo certo é a decisão estratégica fundamental. Ali a gente vai pensar em qual é a estratégia de negócio e qual vai ser o modelo que melhor se encaixa com essa estratégia. Outro fator que vai ajudar a gente na importância da escolha do modelo é o impacto. Qual é a complexidade de implementação entre o modelo e a exigência do cliente.

**[00:46]** Qual é a exigência do projeto com relação à escalabilidade? Qual é a exigência do projeto com relação à segurança dos dados? É um sistema que exige um isolamento por contrato? O isolamento tem que ser único? Qual é a exigência também do cliente com relação à performance? Às vezes tem um cliente que exige que a performance seja imediata, os resultados estejam ali na mão rapidamente. E também com relação ao custo. Tem cliente que prefere pagar um pouco mais caro, mas ele vai ter uma coisa mais personalizada para ele mesmo. Um fator que tem que ficar importante para a gente. Não existe bala de mesmo, tá? Um fator que tem que ficar importante para a gente. Não existe bala de prata. Tá bom? O que existe é a necessidade certa com a sugestão certa, tá bom?

**[01:33]** É igual trabalhar com aqueles brinquedinhos Lego de criança. É quadrado com quadrado, ciclo com ciclo e triângulo com triângulo. Não adianta tentar encaixar uma coisa com a outra, tá bom? Vamos avançar. Um fator importante que a gente tem que lembrar. O isolamento dos dados. O objetivo principal de trabalhar com multitenância, e é uma coisa que a gente tem que estar sempre enfatizado, é os dados de um tenant não podem ser acessíveis para outro tenant, independente do seu projeto, tá bom? E o isolamento pode ser físicoico se você tiver uma infraestrutura dedicada o lógico se for uma separação por identificadores Ok vamos falar agora dos principais modelos de tênis são considerados os três modelos chaves do projeto o primeiro deles a imagem ela fala por cima é uma casa no meio do nada, totalmente isolada da comunidade.

**[02:28]** Ele é conhecido como Single Tenant. Ele quer dizer o quê? Que há aplicação e mais um banco de dados dedicado por Tenant. É o modelo on-premise tradicional. O cara tem a infraestrutura dele, você vai instalar a sua aplicação, o seu servidor de aplicação e ter o banco de dados lá somente para aquele cliente no ambiente seguro, totalmente isolado. O outro modelo, também conhecido como Shared Database e Isolated Schema, o que ele quer dizer? Que a aplicação é a mesma, o banco de dados é o mesmo, só que o esquema do banco de dados é diferente pelo tenant. Como diz a imagem ali, nós temos um prédio, onde o prédio representa um servidor de banco de dados. E cada caixa d'água está atendendo um apartamento.

**[03:17]** Isso quer dizer que é um esquema para cada cliente. E Shared Database e Shared Schema, que é o modelo mais tradicional mais utilizado quer dizer que é o mesmo banco de dados as mesmas tabelas e o identificador é pelo tênis então eu tenho uma tabela ali users vai ter uma coluna chamada tem a tia de e nessa coluna vai ter o agido usuário e o tema tinha de lá no na linha dois vai ter o ID 2 e o tenant 1, 2, 3. Entende? Então, esses são os três principais modelos. Cada um tem suas vantagens e desvantagens e a gente vai detalhar ao avançar no curso. Beleza? E aí, quais são os fatores, Dantos, para a gente escolher o modelo certo para o meu cenário? Vamos lá. O primeiro que você tem que ter em mente é o custo. A infraestrutura vai ser sua, vai ser do cliente.

**[04:08]** Qual vai ser a forma de licenciamento? O cliente, às vezes, tem um banco de dados Oracle, ele quer usar aquele banco de dados dele e já tem a licença. Ele já tem DBA, já tem certos fatores para ajudar aquilo ali. Às vezes, o outro cliente não. Eu quero um um banco open source, um post, um mySQL da vida, e está tudo bem. E como é que vai ser também a manutenção desse software? Vai ser uma manutenção colegiada, uma manutenção que já está incluída no pacote, vamos dizer assim, de um SaaS comum, onde a software house faz a manutenção, ou o cliente tem a equipe dele de suporte que ele vai dar a manutenção. Tá bom? Outro fator importante que você tem que colocar em mente ao escolher um modelo é a segurança dos dados e a conformidade, ou seja, a legislação. Se você fecha um contrato com o governo onde lá diz que você precisa ter uma cláusula que exige um certo tipo de funcionalidade, esse nível de isolamento ele é exigido pelos clientes, então você também precisa levar esse fator em conta.

**[05:10]** Outro fator que você tem é a complexidade de implementação. Qual vai ser o complexo a implementar no formato A ou no formato B? O quanto vai gerar de custo para mim e para o meu cliente? A escalabilidade é a capacidade de expandir. Às vezes o cliente tem um contexto fechado, onde aquele hardware, o conjunto de hardware serve eternamente ali, entre aspas, a necessidade dele, mas aquele outro cliente não. Aquele outro cliente quer um custo mais reduzido, ele quer participar ali num modelo mais comum, vamos chamar assim, onde todos possam usar. Tá bom? A personalização. Às vezes tem cliente que não, eu quero o meu software, eu quero que você mude a carinha dele, eu quero que você coloque novas coisas, eu quero que você integre com coisas minhas aqui internas, um software ABC que eu tenho aqui legado, eu preciso que você faça integração.

**[05:58]** Vai ser muito mais complexo você fazer essas personalizações e integrações se você tiver uma única base de código em um único local. É possível fazer, é, mas é mais complexo. E aquele velho vizinho barulhento. Pode acontecer o cliente ter algum parceiro ali, vamos dizer assim, que usa o teu software também junto com ele e aquele cara usa mais e você usa menos e isso vai impactar você. Normalmente existem outras estratégias para diminuir o impacto do vizinho barulhento, mas ocorre sim de qualquer forma. Tá bom? O resumo do que nós vimos agora, que a importância que você tem que ter na cabeça é a escolha do modelo multilaterno certo e você sempre tem um balanceamento entre o isolamento, o custo, a escalabilidade e a complexidade de implementação.

**[06:46]** Tá ok? Espero que tenha entendido essa aula introdutória. Na próxima aula, vamos detalhar o que é o modelo signo-alternante, como contrasta e a base de comparação para os outros modelos. Tá ok? Obrigado e até a próxima aula.

---

← [Agenda](../m02-introducao-a-arquitetura-multitenant/f416-m02-a06-agenda.md) · [Modelo Single-Tenant](../m03-modelos-de-arquitetura-multitenant/f416-m03-a02-modelo-single-tenant.md) →
