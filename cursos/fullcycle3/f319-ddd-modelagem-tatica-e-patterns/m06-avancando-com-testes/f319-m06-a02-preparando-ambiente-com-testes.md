---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Avançando com testes"
aula: 2
titulo: "Preparando ambiente com testes"
duracao: "08:56"
status: transcrita
conteudo_id: 7663
video_id: "2cd2753d-2ab4-4463-a3d9-11ec2ede396b"
temas: []
---

# Preparando ambiente com testes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Avançando com testes](f319-m06-avancando-com-testes.md)

← [Introdução aos testes automatizados](../m06-avancando-com-testes/f319-m06-a01-introducao-aos-testes-automatizados.md) · [Testando Customer](../m06-avancando-com-testes/f319-m06-a03-testando-customer.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora chegou a hora de a gente colocar a mão na massa e preparar aqui o nosso ambiente para que nós possamos fazer todos os nossos testes e seguir o nosso projeto daqui para frente. Legal? Então, como que eu vou fazer aqui? Nós precisamos instalar uma série de coisas, não é nada muito difícil, mas vai nos ajudar bastante. Legal? Eu vou instalar algumas coisinhas aqui que vão nos ajudar. Uma das coisas que eu vou instalar, e você vai perceber que é importante, então eu vou dar um npm install aqui para a gente, que eu vou dar um que é o Jest. O Jest é o camarada que vai nos ajudar a trabalhar com testes, ele aqui é o nosso test runner, vamos dizer aqui para a gente.

**[00:48]** Porém, como a gente está trabalhando com TypeScript, eu vou colocar arroba types barra Jest aqui também para a gente utilizar. Então, o cara que eu vou colocar aqui também, para nos ajudar caso a gente precise executar qualquer coisa TypeScript ou qualquer coisa para rodar o nosso TypeScript, eu vou instalar aqui também o nosso test node. Então, eu vou dar um enter aqui e antes disso eu vou colocar menos menos save dev, porque isso aí vai nos ajudar a essas dependências irem lá no nosso package.json como dependências de desenvolvimento. Então, vamos lá, vou dar um npm install e está aqui para a gente.

**[01:33]** Outro camarada que eu vou fazer aqui também, é o seguinte, é um cara muito bacana galera, esse é um projeto muito bacana, que ele é chamado de SWC, foi uma galera lá da Vercel que criou, que basicamente é um compilador feito em Rust, que ele consegue transpilar mais rapidamente todo o nosso código para JavaScript, para a gente rolar, eventualmente a gente consegue rodar esses testes muito mais rapidamente. E esse cara aqui ele chama SWC, então vou colocar SWC barra Jest, arroba SWC barra CLI e arroba SWC barra core aqui também, para que a gente consiga trabalhar.

**[02:19]** Vou dar um enter aqui, esse cara vai instalar e agora que nós temos esse cara, nós vamos fazer o seguinte, nós vamos também fazer a instalação, a instalação não, a inicialização do Jest, para que o Jest gere um arquivo de configuração para a gente e ao mesmo tempo ele prepare melhor o nosso ambiente. Então vou dar aqui um npx Jest menos menos init e ele vai fazer algumas perguntas aqui para a gente, a pergunta principal é, você quer que ele gere um arquivo de configuração do TypeScript? Eu vou falar que sim, porque eu estou trabalhando com JavaScript, o que você vai usar nesse caso? Vai utilizar Node? Sim. Você vai querer report de coverage, para mostrar a nossa cobertura de teste?

**[03:09]** Eu vou falar que não, a gente não precisa disso agora. Se você for utilizar, qual camarada que você vai utilizar aqui nesse nosso caso? Eu vou utilizar o V8, você quer que ele limpe as chamadas dos mocs, instâncias e resultados antes de cada teste? Eu vou falar que sim, eu acredito que a gente nem vai precisar trabalhar muito com mocs e coisas desse tipo, mas ainda assim eu vou colocar que sim e ele gerou aqui o nosso Jest.config. Então vamos olhar agora aqui, se você perceber eu tenho agora um arquivo chamado Jest.config.ts Nesse arquivo aqui, você vai perceber que tem diversas configurações para você trabalhar com o Jest, legal? E nesse cara aqui a gente vai ter que adicionar uma parada, e essa parada você vai copiar e colar, tá?

**[04:01]** E eu já vou explicar o que esse cara faz, que é um transform, o que o transform faz? Nesse caso aqui ele está pegando uma expressão regular e ele está falando o seguinte, pegue todos os arquivos que possam ser TS ou JS, tendo opcionalmente o X no final, certo? E esse cara aqui, ele vai utilizar o SWC Jest para rodar os testes, então vai ficar muito mais rápido o nosso processo de rodar testes aqui pra gente, legal? E com isso, agora nós temos que ser capaz, a gente já tem que ser capaz de rodar os nossos testes, somente para a gente dar uma olhada, se a gente for olhar o nosso package.json você vai ver aqui que ele adicionou também aqui automaticamente o nosso script, teste do ponto Jest aqui pra gente e isso aí vai ser bem bacana porque vai ajudar a gente rodar isso aqui, npm test aqui pra gente e nesse caso aqui ele vai dar um erro porque ele não vai encontrar nenhum teste aqui pra gente, tá?

**[05:08]** Mas basicamente o que vai acontecer é que ele vai falhar, não vai ter encontrado nenhum teste e aqui é basicamente isso que vai acontecer. Então nesse nosso caso aqui, o que eu vou fazer? Eu vou chegar agora aqui, vou criar um arquivo chamado customer.spec.ts, esse aqui é um padrão que o Jest procura aqui nos arquivos dele e uma outra coisa que você vai perceber é o seguinte, é uma questão de convenção aqui, tá pessoal? Eu prefiro sempre trabalhar com os meus arquivos de teste mais próximo do fonte que ele tem referência. Tem gente que prefere criar uma pasta de teste e fazer os testes, concentrar os testes tudo na pasta.

**[05:55]** Pra mim, quanto mais próximo estiver do arquivo é melhor, então eu prefiro colocar tudo junto mas não tem nada de errado você criar a sua pasta de teste e qualquer coisa desse tipo, tá? Eu prefiro trabalhar dessa forma, muita gente que eu conheço também, legal? Agora somente pra gente poder terminar esse nosso vídeo, o que eu vou fazer aqui? Eu vou criar uma suíte de teste de customer e vou fazer um teste simples, como 1 deve ser igual a 1, somente pra passar e ver se os nossos testes estão rodando. Então eu vou colocar assim, describe, e aqui eu vou colocar assim, CustomerUnityTests, aqui inclusive o meu Autopilot está querendo me ajudar, aqui, e agora, opa, ficou com dois carinhas aqui, e agora dentro dessa suíte de testes aqui, é onde eu vou criar cada teste meu, tá?

**[06:56]** Então eu vou criar um teste aqui somente pra gente entender como é que isso funciona. Eu vou colocar assim, que should get 1 as result, só pra gente ter um exemplo aqui do que a gente vai fazer, e aqui eu vou fazer o seguinte, eu vou falar constante result to be 1, e eu vou dar um expect result to be 1, legal? Então quando ele rodar, o que ele vai fazer? Ele vai pegar um valor de result e vai esperar que o valor do result seja 1, legal?

**[07:45]** E isso aqui tem que passar, esse nosso teste tem que passar. E quando eu rodar agora NPM test, ele vai ter que rodar, ele vai encontrar esse teste e ele vai falar que esse teste passou aqui pra gente. Então vamos lá, NPM test, e prontinho, tá aqui, o nosso teste passou. Então isso significa que tá funcionando já o nosso ambiente rodando o teste, e aqui se você olhar, olha só, ele rodou no CustomerUnitTest, tá, a should get 1 as result, legal? E funcionou bonitinho. E agora no nosso próximo vídeo, nós vamos começar a fazer a cobertura do que nós já criamos utilizando testes, eventualmente adicionando alguns métodos que a gente vai trabalhar, mas o importante é que nós tenhamos os nossos testes até agora, de tudo que a gente fez, pra que a gente possa prosseguir com os outros padrões, pra que a gente possa ficar inclusive muito mais confortável na hora de trabalhar.

**[08:50]** Maravilha então, meu povo? Então é isso aí, até o nosso próximo vídeo. Legendas pela comunidade Amara.org

---

← [Introdução aos testes automatizados](../m06-avancando-com-testes/f319-m06-a01-introducao-aos-testes-automatizados.md) · [Testando Customer](../m06-avancando-com-testes/f319-m06-a03-testando-customer.md) →
