---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Domain Services"
aula: 7
titulo: "Implementando programa de rewards"
duracao: "08:04"
status: transcrita
conteudo_id: 7698
video_id: "60373317-6750-4ed4-a902-425a61cf3c88"
temas: []
---

# Implementando programa de rewards

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Domain Services](f319-m07-domain-services.md)

← [Definindo políticas de Reward](../m07-domain-services/f319-m07-a06-definindo-politicas-de-reward.md) · [Testando regra de reward points](../m07-domain-services/f319-m07-a08-testando-regra-de-reward-points.md) →

## Transcrição

**[00:00]** Olá pessoal tudo bem? Chegou a hora de a gente colocar a mão na massa e fazer implementação desse camarada aqui. Então o que acontece? Esse cara ele vai mexer com outros pontos que pra gente é algo bem importante tá? Que é nosso cliente. No nosso cliente até agora a gente não tem essa parada de ponto né? Então o que eu vou fazer? Eu vou na minha entidade de cliente, customer aqui e nessa entidade de cliente, o que que eu vou fazer no final das contas? Eu vou fazer a criação dessa nossa propriedade tá? Então vou colocar aqui ó private reward points é um number que é igual a zero tá? Então ele vai começar com zero aqui nos nossos rewards. O bom que dessa forma como eu fizer isso a gente não vai ter nenhum problema né? Com modificação de assinatura, a gente não vai precisar refatorar de forma geral aqui todos os nossos outros testes pela entrada de dados desse cara aqui tá? Porém tá? Porém tá muito claro aqui pra mim que pra gente o reward points não é algo assim que simplesmente você altera o valor. É algo que você só pode adicionar. Você concorda comigo? É que nem conta bancária. Eu não seto o saldo. Eu somo todas as entradas e saídas pra eu conseguir pegar o saldo. Então nesse nosso caso aqui o que que eu vou fazer?

**[01:35]** Eu vou simplesmente tá? Somar. Eu vou criar um método aqui pra gente chamado de add reward points que eu vou ter a quantidade de pontos que ele vai somar os pontos pra mim tá? Então perceba eu não seto o saldo. Eu só posso adicionar esse cara aqui. Legal? Então isso aí é um ponto importante. Outra coisa que eu vou querer pegar aqui, provavelmente a gente vai precisar, é pegar os dados né? Quantos pontos eu tenho. Então eu vou colocar get e aqui eu vou colocar reward points que é um number. Ele vai trazer o total de pontos que eu tenho até agora. Legal? Show de bola? Então acho que com o nosso customer tá em ordem. Agora a gente precisa fazer a implementação aqui do nosso service. E como é que vai funcionar o nosso place order aqui do nosso service? Eu vou fazer o seguinte. Eu vou criar um método estático chamado de place order. Onde ele vai precisar entrar um customer, ele vai precisar entrar os itens da minha order e vai retornar o order. Olha só que maravilha galera. Ele vai pegar order igual new order, customer id. Aqui ele já está de sacanagem. Aqui não está funcionando o copilot. Mas vamos adicionar aqui, importar o nosso customer. Aqui eu preciso também importar o order item que ele vai precisar receber uma rede itens. E aqui obviamente ele vai

**[03:20]** retornar uma nova order aqui pra gente. E essa order aqui é o que ele está importando aqui pra gente. Ah, é porque a gente não está retornando a ordem aqui no final. Então beleza galera. Basicamente aqui no place order, a primeira coisa que eu vou ter que verificar é se eu tenho itens realmente nessa ordem. Senão a coisa vai estar ruim. Então eu vou fazer o seguinte, eu vou fazer um if aqui e vou fazer if order items ponto lent. Eu acho que eu posso colocar igual a zero. If items for igual a zero, items are required ou eu vou mudar esse nome aqui vai ficar melhor. Order must have at least one item. Legal? Então beleza agora aqui.

**[04:26]** E agora eu vou fazer o seguinte, eu vou ter que criar uma nova ordem aqui pra mim. E agora a gente começa a cair num dilema. Por que? Na hora que eu for criar uma ordem eu vou ter que gerar um ID pra essa ordem aqui. Então vou fazer o seguinte, eu vou colocar order é igual a new order aqui pra mim e eu vou precisar de um ID. Por enquanto eu vou deixar ID e a gente pensa como é que a gente vai fazer. Aí ele vai ter o customer ID e os itens que a gente vai precisar aqui pra gente. Legal? Opa, eu não tenho acesso ao ID, a propriedade ID do customer. Então vou chegar aqui, vou dar um, olha até tá me ajudando o Copilot. Get ID vai retornar o ID aqui pra gente. Show de bola. Então agora aqui ele parou de reclamar. E agora assim que ele criar esse camarada aqui pra mim, eu vou chegar aqui no meu customer, customer, nossa tá difícil hein. Eu vou aqui no meu customer, ponto, add reward point e eu vou falar que o reward point meu é o total da minha ordem dividido por dois. Legal? E depois disso eu vou dar um return order aqui pra mim. Legal?

**[05:48]** Então galera, tá feito. O grande ponto aqui é esse nosso ID. Esse nosso ID aqui a gente tem que gerar um ID único. Como que eu posso gerar um ID único? Nesse caso aqui tá, eu vou utilizar o UUID. Então npm install a UUID e eu acho que arroba types barra UUID se não me engano. Vamos dar um enter aqui. O UUID galera, aqui adicionou os nossos packages. O UUID ele nos ajuda no final das contas gerar um valor único ali pra gente conseguir trabalhar. Legal? E agora que eu tenho meu UUID eu vou ter que importar esse cara né. Import a versão 4 do UUID que a gente vai trabalhar. Olha aqui, já até colocou aqui. E aqui eu vou colocar o UUID como cara. Então ele vai gerar uma ordem com um valor único aqui pra gente. E vou conseguir trabalhar na boa, feliz e contente. Agora a grande sacada aqui é, será que o teste vai passar?

**[07:01]** Então o total tem que ser 10 e os meus pontos eles têm que ser 5. Essa que é a grande sacada agora aqui. Então vamos rodar esse camarada aqui, vou dar um run e vamos ver se esse cara passa. Passou os dois testes, mas somente por precaução na realidade, eu vou dar um npm test pra ver se todos os testes estão passando. Porque a gente mexeu em customer né, só pra gente ter um pouco de paz de espírito. E tivemos então aqui galera, então temos todos os nossos testes passadinhos aqui pra gente, tudo tranquilo, pra gente conseguir trabalhar. Legal? Eu acho que por hora é isso que eu queria trazer. Falamos sobre domain services, eu acho que de exemplo está muito claro. A gente fez uma alteração em lote, a gente fez uma consulta em lote e a gente fez uma criação que dependia de dois agregados diferentes ali pra gente. Maravilha? Então um grande abraço pra você, tudo de bom e até o nosso próximo vídeo.

---

← [Definindo políticas de Reward](../m07-domain-services/f319-m07-a06-definindo-politicas-de-reward.md) · [Testando regra de reward points](../m07-domain-services/f319-m07-a08-testando-regra-de-reward-points.md) →
