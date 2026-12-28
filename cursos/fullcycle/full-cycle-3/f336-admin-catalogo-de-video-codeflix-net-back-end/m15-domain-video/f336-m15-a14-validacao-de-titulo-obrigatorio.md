---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 14
titulo: "Validação de título obrigatório"
duracao: "05:15"
status: transcrita
conteudo_id: 9505
video_id: "79fee6d9-4dff-4aee-a192-2d7d15ecc030"
temas: []
---

# Validação de título obrigatório

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Implementando a validação de títulos longos](../m15-domain-video/f336-m15-a13-implementando-a-validacao-de-titulos-longos.md) · [Validação da description](../m15-domain-video/f336-m15-a15-validacao-da-description.md) →

## Transcrição

**[00:00]** Opa! Pessoal, tudo bom? Seja muito bem-vindo e muito bem-vinda a mais uma aula. Nessa aula aqui a gente vai dar para o segmento, a gente fez a validação do título aqui, 245 caracteres, e agora a gente vai fazer outra validação, que é a validação do nosso título, que tem que ser fornecido, não pode ser em branco e nem nu. Então, eu vou vir aqui no nosso teste, na verdade no Video Validator Test, que é esse aqui, inclusive. Vou copiar esse carinha aqui, criar um novo teste, bem parecido, né? Vai ser Returns Errors When Title Is Not Provided, ou Is Empty, When Title Is Empty, ok? Então, beleza, aqui eu vou pegar esse cara, vou fazer um teste aqui, eu acho que ele não vai aceitar nu, né? Ah, ele até aceita, né? Apesar dele dar um erro, Finally Convert Nu Literal to Non-Nullable, ele até vai aceitar eu passar um nu aqui, então isso vai fazer com que a gente tenha que validar os dois, nu ou em branco. Na verdade aqui eu vou passar em branco, ok?

**[01:02]** Então, vou passar em branco aqui, e aí no Validation, eu espero que ele vá validar, né? E que ele tenha um erro, realmente, é somente a questão do título em branco até aqui, porque o restante eu estou pegando tudo itens válidos, ok? E o Title, aqui eu posso colocar o Title Is Required, ok? Então, o título é requerido, é obrigatório. Então, boa, vamos rodar esse teste aqui? Vamos lá, Return Error When Title Is Too Long, opa, esqueci de alterar. Return Error When Title Is Empty, na verdade esse é o correto, então vamos lá, fecha o Explorer, vem aqui e roda esse cara.

**[01:59]** Opa, e não passou, realmente, né? Porque o que ele está falando aqui, né? Ele esperava que viesse erros e não vieram, né? O Has Error estava falso. Ok, então agora a gente vai no nosso Validator, vou até fechar esses outros caras aqui, que por enquanto a gente não vai precisar. A gente vem aqui no nosso Validator, né? Porque está validando somente o título Assign 155, então eu coloco mais um carinha aqui. Inclusive esse carinha é o primeiro, né? Vou por aqui, String.IsNoWriteSpace, porque também eu não quero o título com espaço em branco, eu preciso de algum texto ali. Então aqui, opa, deixa eu fechar esse carinha aqui, beleza, vai pegar o título, ok?

**[02:44]** Então se o título for nu, ou em branco, ou espaço em branco, eu vou mandar aqui Title Is Required, ok? Então, perfeito, agora a gente já tem essa validação aí também. Vamos lá, vamos rodar. E passando, beleza. Então a gente já está validificando também o título ali que ele foi fornecer, né? Title Is Required. Aí a gente também tem a validação do título, né? De Assign 155 caracteres, tá? Tudo validadinho aqui. Então referente ao título é isso. Na próxima aula a gente parte para Description. Description também tem uma limitação de 4.000 caracteres, né? A gente não quer que ele ultrapasse 4.000 caracteres, então a gente tem que colocar ali uma validação parecida com essa. É obrigatório, mas não pode passar de 4.000.

**[03:35]** Porém, para ficar um pouquinho mais, né, até, eu diria, semântico e também um pouco mais legível a gente pode extrair esses carinhas aqui. Vem aqui. Porque até aqui não encontrou ponto, né? Aí eu tenho aqui Extract Method, ok. Bom, na verdade ele acabou não fazendo nada, né? Deixa eu vir aqui de novo. Extract Method. É, engraçado, ele não tá extraindo método nenhum aqui, não. Tentar mais uma vez. Qualquer coisa a gente extrai. Bom, se você der algum outro ponto aí, muito provavelmente você vai conseguir. Eu acho que aqui alguma coisinha que tá rolando no meu Visual Studio. Mas ok. Aqui eu vou criar um método, então, que vai ser exatamente isso.

**[04:24]** Validate Title, né? E aqui eu vou criar um Private. Void. Validate Title. É, void porque eu não preciso retornar nada, né? Eu já tenho tudo o que eu preciso. Então eu faço isso. E aqui eu clico no Validate Title, então, ok. Validate Title. E aí ele executa esse carinha. Ok. Bom, perfeito, então. Por hora é isso. Vamos rodar novamente aqui pra ver se a gente não quebrou nada, né? Se continua tudo ok, tudo belezinha passando. Perfeito. E na próxima aula a gente parte, então, para os testes da Description, beleza?

**[05:10]** Bom, muito obrigado por estar comigo em mais uma aula e até a próxima. Abração, valeu!

---

← [Implementando a validação de títulos longos](../m15-domain-video/f336-m15-a13-implementando-a-validacao-de-titulos-longos.md) · [Validação da description](../m15-domain-video/f336-m15-a15-validacao-da-description.md) →
