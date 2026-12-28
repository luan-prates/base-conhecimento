---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Entidades"
aula: 2
titulo: "Configurando projeto typescript"
duracao: "05:41"
status: transcrita
conteudo_id: 7636
video_id: "ed6ac6d3-938a-4e2c-b202-0efc6b83f335"
temas: []
---

# Configurando projeto typescript

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Entidades](f319-m03-entidades.md)

← [Entidades](../m03-entidades/f319-m03-a01-entidades.md) · [Criando entidade anêmica](../m03-entidades/f319-m03-a03-criando-entidade-anemica.md) →

## Transcrição

**[00:00]** Bom pessoal, é o seguinte, eu tive que escolher uma linguagem de programação orientada a objetos para a gente fazer os exemplos e eu conseguir demonstrar aqui cada elemento para você. Legal? Agora, o nosso grande ponto aqui, de uma forma ou de outra, é que eu queria pegar uma linguagem meio coringa que todo mundo que sabe orientação a objetos de alguma forma iria entender, e é bem simples. Então, por conta disso, eu vou utilizar o Typescript, legal? Agora, o seguinte, eu vou configurar aqui um projeto Typescript, as coisas bem padrão mesmo, somente para que a gente consiga trabalhar e entender todo esse nosso processo, legal? Então é o seguinte, a recomendação aqui é que você tenha o Node.js instalado, acredito que você já deve instalar, se você não instalar, faça o download e instale o Node.js aí.

**[00:56]** Acredito que todo mundo já deve ter um nível aí para trabalhar com o Node. Legal? Então o que acontece é o seguinte, para eu instalar o Typescript, eu vou dar um npm install, Typescript, menos menos save traço deve, ele vai instalar esse cara para mim, ele vai gerar o meu package.json, o meu package.lock, o meu NodeModules, beleza? E agora eu vou iniciar o projeto Typescript, que é npx tsc menos menos init, se você já tiver o Typescript por instalado, você pode também fazer isso na manha aqui. Quando você fez isso, o que vai acontecer? Ele vai gerar um arquivo chamado Typescript.json, tá? Eu vou deixar o mais padrão esse arquivo aqui possível, mas eu vou fazer algumas modificações só.

**[01:42]** Eu vou deixar incremental true, então toda vez que ele tiver que compilar os arquivos, ele compila somente o que foi mudado. Uma outra coisa que eu vou fazer uma alteração aqui é o altdir. Toda vez que eu compilar o meu camarada, ele vai gerar uma pasta chamada dist, para não ficar gerando um arquivo JavaScript dentro do meu código fonte. Outra coisa que eu vou fazer aqui é eu vou deixar strict true e aqui embaixo eu vou pedir aqui para ele fazer isso. Eu vou criar uma pasta src e ele vai compilar tudo o que sempre está na pasta src. Assim eu não fico misturando meu código Typescript com esses arquivos aqui do Node e etc aqui pra gente.

**[02:31]** Eu acho que fora isso, eu acho que está de boas, o que mais que eu posso configurar, deixa eu ver se eu tenho alguma outra coisa, skip lib check, force, beleza galera, eu vou deixar isso aqui o mais padrão possível para a gente conseguir trabalhar. Agora que a gente já tem essa parada instalada, o que eu vou fazer aqui? Eu vou fazer um teste para ver se a gente consegue deixar essa parada toda bonitona. Então eu vou criar aqui um teste.ts, somente para ver se funciona essa minha configuração, vou dar um sport function hello aqui pra mim, esse meu hello vai entrar um name, que é uma string, e vai retornar aqui pra mim um string, e aqui eu vou retornar um hello name aqui pra mim, beleza?

**[03:31]** Então com isso eu consigo checar aqui se está tudo funcionando, então para eu fazer isso eu vou dar basicamente um npx tsc, e ele vai ter que compilar esse camarada pra mim, se tivesse algum erro ele ia aparecer, se eu olhar minha pasta dist agora ele vai gerar o teste.js compilado basicamente isso que eu acabei de fazer. Maravilha? Então galera, estamos aí com parte do nosso Typescript configurado, a única coisa que eu vou fazer aqui, talvez que possa nos ajudar, não é obrigatório, mas é o seguinte, eu vou trabalhar com o tslint, então eu vou dar aqui um npm install tslint --save-dev, vou também dar um npx tslint --init, maravilha?

**[04:27]** Aqui meu tslint, tslint recommended, jsrules e etc, o que mais que eu vou colocar, é galera, eu acho que é só isso mesmo aqui que a gente pode trabalhar no nosso tslint, e tem aqui um styleguide que ele normalmente acaba sempre dando pra gente, que normalmente eu costumo utilizar, que é o tslint-config-airbnb, acho que ele nem funcionou, deixa eu entender, galera, não vou nem me importar com isso, ponto que a gente já tem toda a configuração que a gente precisa, esse cara está rodando e tudo mais, tá joia meu povo, não vou me atrever a ficar mexendo mais nessas paradas, eu acho que o nosso grande ponto aqui mesmo é a gente ter o TypeScript configurado, o nosso projeto tudo bonitinho, assim dessa forma a gente começa a trabalhar em cada elemento que a gente tem aí do nosso querido Domain Driven Design ali pra mim, beleza?

**[05:35]** Então um grande abraço pra você, até o nosso próximo vídeo pra gente falar de entidades, então vamos lá!

---

← [Entidades](../m03-entidades/f319-m03-a01-entidades.md) · [Criando entidade anêmica](../m03-entidades/f319-m03-a03-criando-entidade-anemica.md) →
