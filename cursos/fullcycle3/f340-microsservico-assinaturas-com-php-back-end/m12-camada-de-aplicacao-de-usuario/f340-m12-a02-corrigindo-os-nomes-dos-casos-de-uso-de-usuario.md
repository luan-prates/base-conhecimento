---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Aplicação de Usuário"
aula: 2
titulo: "Corrigindo os nomes dos casos de uso de usuário"
duracao: "08:11"
status: transcrita
conteudo_id: 13475
video_id: "1781a043-9e37-4160-959f-3beb5c398df6"
temas: []
---

# Corrigindo os nomes dos casos de uso de usuário

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Aplicação de Usuário](f340-m12-camada-de-aplicacao-de-usuario.md)

← [Comecando o capítulo de aplicação de usuário](../m12-camada-de-aplicacao-de-usuario/f340-m12-a01-comecando-o-capitulo-de-aplicacao-de-usuario.md) · [Corrigindo os casos de uso de usuário](../m12-camada-de-aplicacao-de-usuario/f340-m12-a03-corrigindo-os-casos-de-uso-de-usuario.md) →

## Transcrição

**[00:00]** então agora vamos corrigir aqui os erros do nosso user case como isto aqui, por exemplo, no momento de criar um user no user eu informo o nome, o last name e por aí vai então vamos primeiramente lá no nosso editor e corrigir o que tem nele eu tenho o name, eu tenho o last name deixa eu ver o que mais que eu tenho fabrica o nosso user então tem o name, tem o last name, eu tenho a age eu tenho o nosso endereço, posso utilizar o próprio headers aqui não tem problema e o endereço aqui, no momento que eu for retornar este endereço vamos pensar que no momento que eu for retornar ele lá para o nosso response eu poderia pegar este endereço e destinchar ele ou eu posso simplesmente passar o endereço o que a gente faz?

**[01:02]** pegar o nosso endereço poderia pegar propriedade e propriedade do endereço, enfim vamos ver o que a gente faz por enquanto o que eu tenho que ter aqui? endereço, headers, headers, beleza deixa eu ver a versão do PHP que eu tiver aqui depende da versão eu posso colocar um read only aqui read only aqui fazendo isso eu não preciso colocar em todas as propriedades do jeito que eu fiz automaticamente todas as propriedades deste cara aqui já é read only tudo bastante o que mais que eu tenho?

**[01:50]** o endereço, eu tenho aqui um bolto pode ser cpf objeto de valor ou tanto faz, vou receber um cpf objeto de valor ou um cnpj eu poderia até ter um user case para cada um por exemplo, eu poderia ter um user case que cria uma pessoa física eu poderia ter um user case que cria uma pessoa jurídica poderia aqui está ok e o id não precisa passar então basicamente este aqui é o create user está pronto, vamos para o nosso próximo vou em use case por use case delete está ok o edit já tem semelhante também se eu fosse seguir esta linha eu poderia ter um edit para cada um read only, eu jogo o read only aqui e importa os nossos objetos de valores certo, temos aqui o input para find all eu também podia passar este input para o nosso se eu tirar este input, eu poderia jogar ele para o nosso network e aproveitar ele no domínio seria certo também

**[03:39]** vamos usar o output aqui, agora a gente tem que trabalhar bem ele especialmente este aqui, trabalhar nele beleza deixa eu pegar aqui o nosso create pegar tudo o que a gente tem de propriedade basicamente vou retornar o nome também posso utilizar o read only aqui uma vez que definiu ele, vou mudar estes valores aqui no address eu posso retornar um array com endereço pode ser certo vamos pensar aqui, a gente pode retornar um array ou um string deste tipo aqui eu posso retornar um string facilitar e neste endereço vou colocar ele até para baixo aqui retorno um array com endereço public ele vai ser um array com um endereço obviamente eu podia passar propriedade por propriedade aqui do nosso array também se eu quiser pegar aqui, vamos pegar o nosso objeto de valor de endereço address posso retornar cada um destes valores aqui também, se eu quiser vou copiar aqui a vantagem de retornar dentro de um array é que eu consigo

**[05:19]** passar, prendendo a propriedade array lá no nosso objeto o endereço, que ficaria alinhado de forma correta teria o id, o nome, o lastname e por ai vai e por ultimo o endereço lastname porque eu vou deixar um array mesmo aqui e a gente monta o nosso address aqui então que é o que cria o objeto a partir da identidade então a gente faz retorno nome retorno lastname pegando aqui do nosso lastname retorno então a gente tem page tipo, porque não tem este type simplesmente um tipo devolve o value dele, pega um string, dou o valor e aqui eu pego o endereço e converto para array perfeito não é plano vamos ver aqui o nosso user ele tem um método que retorna o nome o name eu posso até retornar o lastname também o lastname é um valor aqui nós temos o name vou errar aqui que faltou também o nosso full name

**[07:00]** a combinação dos dois e perfeito então este editor aqui de saída está ok o nosso próximo editor é este daqui e está ok os nossos itens basicamente vai ser este carinha aqui deixa eu só pensar aqui se o nosso endereço, quando eu faço um toArray não vai dar certo porque eu não vou conseguir converter este endereço em si para um array o toArray aqui é do eloquente então o que a gente pode fazer retorno o array e aqui eu passo o valor para o valor então eu pego o endereço e por aí vai, e por último o number beleza a gente pegou propriedade por propriedade e retornou o que precisamos então no final da conventão o objeto depois a gente utiliza o JSONResource e retorna esses valores certinhos para a gente exatamente como nós precisamos então com isso os GTOs estão prontos e bora continuar

---

← [Comecando o capítulo de aplicação de usuário](../m12-camada-de-aplicacao-de-usuario/f340-m12-a01-comecando-o-capitulo-de-aplicacao-de-usuario.md) · [Corrigindo os casos de uso de usuário](../m12-camada-de-aplicacao-de-usuario/f340-m12-a03-corrigindo-os-casos-de-uso-de-usuario.md) →
