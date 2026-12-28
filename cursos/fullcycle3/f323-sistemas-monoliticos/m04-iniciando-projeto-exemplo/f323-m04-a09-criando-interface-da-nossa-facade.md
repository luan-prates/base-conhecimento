---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Iniciando projeto exemplo"
aula: 9
titulo: "Criando interface da nossa Facade"
duracao: "06:48"
status: transcrita
conteudo_id: 8504
video_id: "764c9429-6a98-47f6-aa51-e08a9834c58d"
temas: []
---

# Criando interface da nossa Facade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Iniciando projeto exemplo](f323-m04-iniciando-projeto-exemplo.md)

← [Implementando find a product](../m04-iniciando-projeto-exemplo/f323-m04-a08-implementando-find-a-product.md) · [Implementando Facade](../m04-iniciando-projeto-exemplo/f323-m04-a10-implementando-facade.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Tudo que a gente fez até agora foi para chegar exatamente nesse momento aqui. Por que eu estou dizendo isso? Porque nós desenvolvemos esse módulo aqui Product ADM, onde a gente consegue adicionar um novo produto e a gente consegue fazer o que no final das contas? Buscar um produto. Algo extremamente simples. Porém, lembre-se, nós podemos ter outros módulos e esses módulos podem querer fazer uma verificação. Por exemplo, na hora que eu vou fazer uma compra, eu posso querer verificar o meu estoque. Como que eu verifico o estoque? Através desse método. Através do use case daqui. O grande ponto é que se o meu checkout descobrir que eu tenho um use case para eu fazer a verificação do meu estoque, eu estou enrolado. Por que? Porque o meu checkout vai se acoplar diretamente nesse módulo. E é exatamente isso que eu não quero. Eu quero colocar uma barreira de proteção e essa barreira de proteção vai falar com o meu produto. Então o meu checkout agora, por exemplo, ele vai perguntar para essa camada e essa camada vai mandar uma requisição para o nosso módulo. E esse cara aqui é o que a gente chama de façade. Façade é uma faixada. É algo que abstrai a complexidade para que você não saiba o que está acontecendo para o lado de dentro. Então, imagina que você vê uma

**[01:41]** casa super bonita, mas você não sabe se a casa está suja, se ela está limpa atrás, como ela foi construída. A única coisa que eu vejo é a faixada. Então é isso que nós vamos fazer agora. Desenvolver essa faixada. Mas, para que esse cara, por exemplo, consiga fazer a chamada dessa faixada, a gente precisa definir o que tem nessa faixada. E para a gente fazer essa definição, obviamente nós precisamos de uma interface. Porque se um dia eu trocar a minha faixada, eu tenho que garantir que eu estou implementando todos os métodos dela. Hoje a minha faixada é esse método, é esse módulo. Amanhã a minha faixada pode ser um módulo que faça toda chamada via gRPC, ou que faça uma chamada via API REST. E esse cara nem vai saber. Então vamos fazer a implementação desse cara agora. Deixa eu fechar os arquivos anteriores. E eu vou colocar essa minha faixada aqui dentro do meu productadm. Então vou colocar aqui uma pasta chamada façade. E eu vou chamar esse cara aqui de product-adm.interface.ts. Eu vou colocar como façade.interface.ts.

**[03:02]** E aqui, o que eu vou fazer aqui? Muito simples. O que esse nosso cara aqui faz? A gente vai precisar adicionar um produto e verificar se o estoque desse produto. Então nesse meu caso, o que eu vou fazer? Eu vou dar um export default interface, onde eu vou ter um productadm.façade.interface. Essa interface aqui, o que ela vai ter no final das contas? Ela vai ter um método chamado de addProduct. E ela vai ter um método chamado de checkStock.

**[03:49]** E baseado nisso aqui, nesses dois métodos que ele tem, é o que todo mundo de fora vai achar. O restante ninguém sabe que é caso de uso, ninguém sabe de nada. Aqui é somente a assinatura. Para eu adicionar um produto, eu preciso ter um DTO da minha faixada. Não tem jeito. Eu tenho que ter um contrato de dados de entrada da minha faixada. Então o que eu vou fazer? Eu vou colocar no mesmo arquivo, mas a gente poderia separar inclusive para ficar mais organizado. Eu vou dar um export interface addProduct.façade.input.dto, onde eu tenho um ID, que eu posso ter ou não, um name, um description, um purchasePrice e um stockNumber. Legal? Então esse aqui é o nosso primeiro DTO que a gente vai trabalhar.

**[04:52]** Então aqui eu vou ter um input, que vai ser um product.adm.product.façade.input.dto, onde ele vai retornar void aqui para mim. Simplesmente eu adiciono o produto. Um outro ponto que eu vou precisar é para eu checar o stock. Legal? Como que eu faço a checagem do stock? Eu vou dar um export interface checkStock.façade.input.dto e nesse caso aqui eu vou passar o product ID que eu vou querer. Então esse cara aqui eu vou passar um input, que é o meu checkStock.façade.input.dto e aqui eu vou ter que retornar um output.

**[05:52]** Qual o output que eu vou retornar? Vou colocar export interface checkStock.façade.input.dto, que é onde eu estoque, e eu vou colocar aqui também o product ID. Eu nem precisaria, mas eu vou passar como output. Então aqui esse cara vai como output aqui para mim. Show de bola galera? Então agora o que acontece? Todo mundo que quiser falar com esse meu módulo sabe que vai ter esses dois métodos com essa assinatura para chamar. E só, ele não sabe como vai ser a implementação desse camarada. Legal? No próximo vídeo o que a gente vai fazer? A gente vai fazer a implementação concreta da nossa façade. Então vamos nessa!

---

← [Implementando find a product](../m04-iniciando-projeto-exemplo/f323-m04-a08-implementando-find-a-product.md) · [Implementando Facade](../m04-iniciando-projeto-exemplo/f323-m04-a10-implementando-facade.md) →
