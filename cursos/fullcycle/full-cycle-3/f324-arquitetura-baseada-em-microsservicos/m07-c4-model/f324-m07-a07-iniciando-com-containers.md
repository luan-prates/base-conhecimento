---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "C4 Model"
aula: 7
titulo: "Iniciando com Containers"
duracao: "09:15"
status: transcrita
conteudo_id: 9389
video_id: "4d4a1635-98c8-4afd-b727-afcc7f69a0ed"
temas: []
---

# Iniciando com Containers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [C4 Model](f324-m07-c4-model.md)

← [C4 PlantUML](../m07-c4-model/f324-m07-a06-c4-plantuml.md) · [Criando principais relacionamentos](../m07-c4-model/f324-m07-a08-criando-principais-relacionamentos.md) →

## Transcrição

**[00:00]** Bom pessoal, e agora que a gente já tem o nosso diagrama de contexto, nós vamos criar o nosso diagrama de containers, e conforme a gente for criando, eu vou explicando para vocês quais vão ser os componentes que nós teremos, como que a gente vai trabalhar, legal? Então vamos lá meu povo, seguinte, eu vou criar um arquivo aqui chamado de containers.puml, eu vou aproveitar um pouquinho essa partezinha aqui de cima, e vou colar aqui, e aqui ao invés de context, eu vou colocar como container aqui para a gente, maravilha?

**[00:47]** Vou também aqui no finalzinho colocar um end.uml, maravilha? Aqui para a gente. Agora também eu vou aqui, vou colocar aqui o title que a gente vai precisar, maravilha? Também teremos o nosso título aqui para a gente, tá? Agora o que a gente vai ter que entender durante esse nosso processo todo, vai ser o seguinte, nós ainda teremos a nossa pessoa, a nossa person aqui, que vai ser o nosso cliente, legal? E o nosso cliente, ele vai acessar o nosso sistema, legal? Agora a nossa principal diferença, e o que eu vou colocar aqui nos nossos containers, tá galera?

**[01:36]** Eu vou ignorar, só para vocês saberem, a gente vai fazer isso de propósito, ignorar APM, a gente vai ignorar métricas e etc, para facilitar a nossa visualização, e a gente vai deixar o gateway de pagamento setado, o gateway para a gente é importante nesse diagrama de containers, tá? Então eu vou colocar aqui o nosso gateway de pagamento, vou copiar daqui, e vou colocar ele como um sistema externo aqui para a gente, maravilha? Agora, o que mais teremos aqui? O nosso grande ponto é que nós vamos ter uma pessoa acessando, por exemplo, uma single page application, no nosso caso, não vai ser a gente, entre astros, que vai desenvolver a single page application, então eu posso até colocar que a nossa single page application é um sistema externo aqui para a gente, ou a gente pode deixar ele como um sistema interno, isso aí não tem problema aqui, o importante é que a gente tenha uma single page application, então eu vou colocar aqui para a gente o seguinte, nós vamos precisar setar, eu acho que esse é o ponto mais importante de você entender, o boundary, a delimitação do que é o sistema e do que é a nossa responsabilidade, tá?

**[03:11]** Então nesse nosso caso, eu vou colocar assim, System, e aqui eu vou colocar assim, Boundary, legal? E o nosso System Boundary, no nosso caso, eu vou chamar esse cara aqui de Digital Wallet, e aqui eu vou chamar de Digital Wallet também, aqui para a gente, a gente abre a chave e fecha a chave aqui embaixo, Wallet não, Wallet, show de bola, então quer dizer que tudo que está aqui dentro vai fazer parte do nosso sistema, é o que vai fazer sentido para a gente, e aqui a gente vai ter os sistemas que a gente vai precisar, vamos pensar nos sistemas que são os caras que a gente vai desenvolver de uma forma ou de outra, tá?

**[04:02]** Então nesse nosso caso, a gente vai colocar assim, Container, legal? E o Container é o que vai representar o que a gente precisa aqui, entendeu? Então esse é o nosso ponto, então eu vou colocar assim, por exemplo, uma SPA, legal? E aqui eu vou colocar assim, dentro do nosso Container, aqui para a gente, SPA, vamos imaginar aquela React, e eu vou colocar assim, Digital Wallet Web App, tá? Somente para vocês saberem, pessoal, a gente não vai desenvolver uma SPA, a gente só vai fazer o back-end, mas eu quero que fique completo quando a gente for olhar, somente para você entender, olha o que a gente está criando até o momento, para ficar mais claro aí para você, o que a gente está trabalhando, vamos nessa, quer ver ó, Processing, olha só, não sei se você consegue visualizar, mas agora a gente tem esse tracejado em volta, aqui eu tenho uma SPA, que é do tipo React, e a gente coloca Digital Wallet Web App, legal?

**[05:06]** Então isso aqui que é interessante, a gente tem essa delimitação, legal? Qual outro Container nós vamos ter, tá pessoal? A gente vai ter diversos micro-serviços, esses caras vão ser os nossos Containers. Vamos lá, um Container que a gente vai ter, vai ser o Core da nossa carteira, ou seja, o cara que vai, por exemplo, gerenciar clientes, executar uma transação, tá? Então eu vou chamar esse cara aqui de Wallet Core, aqui para a gente, e eu vou colocar aqui ó, Wallet Core, legal? E tudo que a gente vai desenvolver, a gente vai fazer em TypeScript, então eu vou colocar aqui TS, e aqui eu vou colocar assim ó, Wallet Core is responsible for the transactions, por exemplo, ok?

**[06:02]** Então a gente tem agora mais um sistema aqui dentro. Qual outro micro-serviço que a gente vai ter, galera? Balance, tá? A gente vai precisar de um micro-serviço que rapidamente consiga retornar quanto o cliente ele tem de saldo, tá? Então eu vou chamar esse cara aqui de Balance Service, somente para ficar claro aqui também, tá? E eu vou chamar esse aqui ó, vamos lá, Balance Micro-Service, vai ser em TypeScript, tá? E eu vou colocar aqui ó, Returns Customer Balance, legal? Qual outro micro-serviço que a gente vai ter? Statement, tá? Basicamente o extrato bancário do cara, né?

**[06:49]** Então eu vou colocar Statement Service, e eu vou chamar esse cara aqui de Statement Micro-Service TypeScript, e aqui Returns Customer Statement, tá? Maravilha! Qual outro micro-serviço que a gente vai ter, galera? Olha só que interessante, a gente não vai ter uma gateway de pagamento? Agora e se eu mudar de gateway de pagamento? E se eu quiser ter várias gateways de pagamento? Eu não posso fazer com que a minha aplicação ela fique presa numa gateway, então é por conta disso a gente vai criar o que?

**[07:35]** Um micro-service que vai ser uma ACL, que é um Anti-Corruption Layer, tá? Esse camarada aí, ele vai ser basicamente uma interface que quando os nossos serviços chamarem, ele vai mandar para a gateway que a gente tem, então esse cara tem as implementações, então eu não sujo a implementação do meu sistema. Então eu vou chamar esse cara aqui de Payment ACL, Anti-Corruption Layer, então eu vou chamar esse cara aqui, vamos lá, de Payment ACL, legal? E eu vou chamar esse cara aqui de Anti-Corruption Layer for Payment Gateway, beleza?

**[08:27]** Olha pessoal, olha só como é que está ficando, vamos olhar aos poucos como a gente está trabalhando e eu espero que vá ficando cada vez mais claro esse nosso ponto aqui, legal? Então quando a gente olha, a gente já vê aqui o cliente, a gente vê a nossa SPA, o core, a gente vê o balance para a gente pegar o saldo, o statement, para pegar o extrato e a gente tem também o ACL para a gente executar as transações para bater no nosso gateway de pagamento, show de bola? Para esse vídeo não ficar gigante, eu vou cortar agora aqui, mas no próximo vídeo a gente vai falar sobre banco de dados e relações entre os nossos sistemas, fechou? Um grande abraço e até o nosso próximo vídeo.

---

← [C4 PlantUML](../m07-c4-model/f324-m07-a06-c4-plantuml.md) · [Criando principais relacionamentos](../m07-c4-model/f324-m07-a08-criando-principais-relacionamentos.md) →
