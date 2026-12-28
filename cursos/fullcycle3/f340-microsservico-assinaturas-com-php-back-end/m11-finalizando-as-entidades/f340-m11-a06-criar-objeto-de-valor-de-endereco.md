---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Finalizando as entidades"
aula: 6
titulo: "Criar objeto de valor de endereço"
duracao: "11:10"
status: transcrita
conteudo_id: 13456
video_id: "7b8f3b6d-a3aa-4190-9cd5-4bb2d694e936"
temas: []
---

# Criar objeto de valor de endereço

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Finalizando as entidades](f340-m11-finalizando-as-entidades.md)

← [Testar a nova validação de domínio para idade](../m11-finalizando-as-entidades/f340-m11-a05-testar-a-nova-validacao-de-dominio-para-idade.md) · [Validações no objeto de valor de endereço](../m11-finalizando-as-entidades/f340-m11-a07-validacoes-no-objeto-de-valor-de-endereco.md) →

## Transcrição

**[00:00]** agora nós vamos criar um teste para o nosso objeto de valor é vamos lá aqui ó vamos dentro de testes a gente tem os nossos units, a gente tem aqui o nosso core, feedwork, value de object então a gente vai criar aqui um IdrisTest, não esqueça do sufixo test e vamos validar esse cara beleza, aqui ó, o que a gente vai validar primeiramente? no construtor dele, vamos validar as propriedades o que eu achou filt beleza Idris, aí ele quer sugerir um fundator, não faz nem sentido Idris beleza, eu faço um new Idris eu poderia ter um from Idris ali, que eu passaria uma arriga e ele criaria o próprio objeto fazer um self, poderia, não tem erro nisso não vamos passar aqui, parâmetros e preparâmetros, então street vamos ver se ele sugeriu os restos, opa, zip code e por último o number

**[01:41]** perfeito, então a gente criou o nosso objeto de valor, isso aqui não pode ser uma exceção porque teoricamente ele deu certo, ou seja, e agora só faço o expect aí eu pego nosso objeto de valor, eu vou pegar aqui por exemplo o street já que a gente criou o nosso getter ali, eu faço um to be street, o resto aqui também, perfeito, é isso, então a gente criou o nosso objeto de valor não tem que ser uma exceção e está ok vamos voltar aqui para ver, fazer um pinte e opa, uma falha ali, por que?

**[02:29]** é justamente no endereço, no número 1212, ah tá como a gente setou aqui como string ele acaba retornando uma string, ele faz um cast automático deixa eu ver se eu só usar isso aqui já vai resolver porque eu não faço o cast, dá na mesma, de todo jeito ele faz o cast automático olha só isso, é algo do próprio HP, veja que ele retorna, porque o getter em si que eu estou recebendo esse valor como string, ele retorna string e sempre vai fazer o cast independente do que tem aqui, então eu posso fazer isso aqui até mesmo porque o número também ele é string, na realidade, nosso número lá a gente definiu como string, então tá ok, tá tudo certo perfeito vamos criar agora um segundo cenário, onde ele precisa validar posso até remover esse espectro aqui para mim, porque ele tem que instalar uma exceção então vou criar um novo objeto de valor, mas aqui eu vou criar, por exemplo, com uma descrição com pouco texto, ou seja, um script com apenas dois critérios show, shows, exception aqui no caso com if, invalid, script, perfeito

**[04:13]** então aqui eu espero um shows e a gente espera um invalid argument, a gente podia obviamente ter uma exceção específica para o objeto de valores faria tudo certo é isso, vamos testar essa brincadeira aqui e vamos ver se ele vai passar deu um erro e vamos entender o porquê do erro vamos só colocar um dd aqui, para saber se caiu aqui dentro podia obviamente utilizar o xdebug e por aí vai vou colocar um mono para testar apenas este e vamos ver o mesmo erro testando nessa exceção aqui mesmo, invalid argument exception, aqui está certo vamos ver se importou ele aqui tem que importar esse cara importar ele aqui, use invalid argument exception visa

**[05:58]** vai ser throws mesmo está certo, vou copiar aqui para desencargo de consciência provavelmente não está entrando lá no nosso validation então vamos testar nosso objeto de valores no constructor, ensure is valid provavelmente não entra no meu cif vamos ver se ele entra aqui, antes o xdebug ajuda bastante, porque a gente conseguiria fazer um trace onde ele passou veja, já entrou coloquei menor do que 2, tem que ser menor igual a 2 por isso, com todos aqui é menor ou igual a 2, porque 2 já é motivo de exceção vamos ver agora já passou, meu critério de validação estava errado symbols on e deixo testar perfeito e agora vou fazer o mesmo para todos vai ser um trabalho bem repetitivo, agora vou mostrar essa aqui, no caso o próximo vai ser o city

**[07:44]** veja que eu vou passar um valor correto vou passar um valor inválido e vou pôs aqui para todos próximo que quando eu passar um state certo? state agora sim eu passo com 2 caracteres o zipcode ali também, a gente poderia ter uma validação poderia trazer algum pacote externo para validar o código ou para validar se o cep está válido, aí não teria problema o próximo é o country perceba que esse objeto de valor aqui, as validações dele estão bem simples obviamente a gente poderia ter validações mais complexas vou botar aqui para ver se quebrou alguma coisa o número a gente não está validando no caso do número a gente poderia até fazer aqui como o número pode ser nulo, aí eu verifico se formou um número faço um set número e externo número por

**[09:26]** quantidade de caracteres menor ou igual a 8 o objetivo é combinar mais um aqui, verificar se ele é menor ou igual a 8 e maior do que enfim dá para a gente criar infinidade, eu podia chamar um outro método para validar eu podia trabalhar aqui, trabalhar mais com refactor depois a gente vê isso eu podia jogar isso aqui para um método externo, para esse cara aqui não ficar com linguição de validações country zipcode e

---

← [Testar a nova validação de domínio para idade](../m11-finalizando-as-entidades/f340-m11-a05-testar-a-nova-validacao-de-dominio-para-idade.md) · [Validações no objeto de valor de endereço](../m11-finalizando-as-entidades/f340-m11-a07-validacoes-no-objeto-de-valor-de-endereco.md) →
