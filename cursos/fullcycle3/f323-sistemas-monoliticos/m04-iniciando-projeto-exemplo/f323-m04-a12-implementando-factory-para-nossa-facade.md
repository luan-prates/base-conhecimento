---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Iniciando projeto exemplo"
aula: 12
titulo: "Implementando Factory para nossa Facade"
duracao: "06:29"
status: transcrita
conteudo_id: 8507
video_id: "20708eb6-f7a0-4c8d-bb1b-a1a40854390c"
temas: []
---

# Implementando Factory para nossa Facade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Iniciando projeto exemplo](f323-m04-iniciando-projeto-exemplo.md)

← [Testando nossa Facade](../m04-iniciando-projeto-exemplo/f323-m04-a11-testando-nossa-facade.md) · [Criando teste para checar estoque](../m05-store-catalog/f323-m05-a01-criando-teste-para-checar-estoque.md) →

## Transcrição

**[00:00]** Olá pessoal! Tudo bem? Bom, duas ótimas notícias aqui pra você. Primeira notícia é que eu descobri o probleminha que a gente estava tendo aqui. Eu estava rodando o npm test, ele vai dar o erro agora aqui. E o erro estava porque ele não conseguia fechar esse objeto, porque não existia esse objeto. Na realidade, aquela hora que eu estava copiando e eu olhei ali no console, eu acabei modificando sem querer esse arquivo, botando um const aqui na frente. E não tem esse const porque o arquivo está sendo chamado aqui. Então, com isso, a gente resolveu aquele probleminha. Importante que a nossa façade está funcionando e está tudo ok.

**[00:47]** Beleza? Bom, agora que a gente resolveu esse nosso problema da façade, o que acontece aqui pra gente? Nós temos um ponto que é extremamente importante. Qual é esse ponto? Pra criar essa façade, a parada ficou um pouco complexa. Então, imagina... Vamos pensar o seguinte. Imagina só você num outro módulo querendo chamar esse e tendo que saber implementação pra você poder chamar a façade. E não faz sentido, né? Porque se você olhar nossa façade aqui, olha só. Eu tive que criar um repositório, saber meu caso de uso, botar meu repositório dentro do caso de uso, jogar meu caso de uso dentro da minha façade pra daí eu executar a façade.

**[01:39]** Não faz sentido quem for usar minha façade saber essa implementação. Concorda comigo? Acredito que sim, né? Por conta disso, o que a gente vai fazer? A gente vai fazer algo simplesmente um pouquinho diferente pra nos ajudar no meio desse processo. Nós vamos criar uma Factory, tá? Então, eu vou criar uma passinha aqui chamada de Factory e dentro dessa passinha Factory eu vou criar um arquivo chamado aqui de façade.factory.ts Nessa façade.factory eu vou dar um export default class product.adm.façade.factory aqui pra mim. E aqui que vem o nosso ponto.

**[02:24]** Eu vou criar um método estático aqui chamado create sem passar nenhum parâmetro. E aqui a gente vai fazer implementação concreta mesmo, extremamente acoplado, porque é aqui que eu vou trabalhar com os caras. Vamos ver se o meu compiler te ajudou, mas eu não vou mexer. Senão eu tenho medo de fazer alguma besteira. Então, vamos lá. Product Repository é igual a new Product Repository. Vamos deixar ele puxar. Aí eu tenho add Product Use Case, onde eu passo o Product Repository. Então, esse cara tá certo. Aí eu crio a minha façade, que é passando a minha façade. Aí eu adiciono meu Use Case.

**[03:10]** Por enquanto tá um Defined e eu retorno a minha façade. Isso significa o que, galera? Que se em algum momento a gente quiser fazer um teste, a gente pode brincar da seguinte forma. Eu posso chegar na minha Factory e eu posso fazer o seguinte. Passage.factory.spec.ts. E para eu fazer isso na hora que eu vou fazer essa brincadeira, eu posso chamar a minha façade diretamente. Então, olha só que interessante. Eu vou no meu teste da minha façade. Cadê? Façade aqui. Tá?

**[03:56]** Na realidade, eu não tô gostando de colocar o teste da minha Factory aqui. O teste da minha Factory teria que dar acesso ao meu método da minha façade. Algo que ele já tá dando. Na realidade, para facilitar um pouco a minha vida aqui, eu posso fazer o seguinte. Vou apagar esse cara daqui. Nesse meu teste que eu tô trabalhando ADM, etc., onde eu tô querendo testar a minha façade, o que eu posso fazer? Eu posso fazer o seguinte. Posso colocar const product façade é igual a product façade factory.create.

**[04:49]** E se eu fizer isso aqui, todo o restante deveria continuar funcionando. Vamos ver. Funcionou. Legal? Então, agora, eu não tenho mais toda aquela complexidade. Então, imagina que alguém de outro módulo vai precisar criar um produto. Então, o que esse alguém vai fazer? Vai criar o product façade e vai simplesmente chamar o método. E vai estar muito feliz e muito contente. E é isso que a gente acabou de fazer. Legal? Próximos passos aqui.

**[05:36]** Como você já percebeu, nós temos o use case de AD product, mas a gente tem um use case de estoque, pra verificar o estoque do camarada. O que eu preciso agora é que você implemente esse use case e implemente também aqui, obviamente, os testes tanto de repositório, quanto de use case, quanto aqui na façade, pra que a gente consiga verificar o estoque. Maravilha? Espero que você tenha gostado sobre o que você viu até agora. Perceba que a abordagem é extremamente simples, mas dessa forma a gente consegue deixar os módulos desacoplados.

**[06:23]** Maravilha? Grande abraço pra você, galera. Tudo de bom e até o nosso próximo vídeo.

---

← [Testando nossa Facade](../m04-iniciando-projeto-exemplo/f323-m04-a11-testando-nossa-facade.md) · [Criando teste para checar estoque](../m05-store-catalog/f323-m05-a01-criando-teste-para-checar-estoque.md) →
