---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Finalizando as entidades"
aula: 15
titulo: "Testar a entidade plan cost"
duracao: "09:55"
status: transcrita
conteudo_id: 13465
video_id: "c9f520a7-be31-4d78-8655-2fda26b51705"
temas: []
---

# Testar a entidade plan cost

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Finalizando as entidades](f340-m11-finalizando-as-entidades.md)

← [Validar a entidade plan cost](../m11-finalizando-as-entidades/f340-m11-a14-validar-a-entidade-plan-cost.md) · [Criar o agregado de user subscription](../m11-finalizando-as-entidades/f340-m11-a16-criar-o-agregado-de-user-subscription.md) →

## Transcrição

**[00:00]** então agora bora criar o nosso teste para avaliar essa entidade aqui vamos lá e já vem aqui dentro de testes e unit core vamos criar o nosso novo com a mesma estrutura, então a gente tem que criar o nosso testes maravilha e que eu vou pegar aqui do nosso plano por exemplo nosso plano teste, só para copiar dele aqui, ctrl c e colo aqui e a validação dele obviamente é muito mais simples, não preciso validar tudo isso daqui, vamos testar aqui, acessar todas as propriedades então aqui eu vou chamar o nosso plano então aqui eu vou criar um plano em caos válido, enfiar aqui um on, que está apenas aqui aqui no primeiro parâmetro eu passo o price, o preço aqui eu vou passar um preço assim, e nosso período de recorrência, a gente pega o nosso enum

**[02:01]** vou pegar o mês beleza, o período de recorrência desse plano é esse daqui eu vou tentar acessar essas propriedades, não vou validar tipos aqui, até poderei eu pego o price, e o price precisa ser igual ao preço que eu devolvi eu não pode modificar esse cara, não faz sentido poderia, dependendo do cenário e agora a gente pega a recorrência tem que ser igual a isso daqui e o ID não pode ser NULL o ID tem que ser String, eu vou ver se o valor é um UID ele tem esse, se não me engano tem esse cara eu vou subir o ID, o joelho a gente remove o próximo aqui é o Recurrence, ele tem que ser um enum por ser só como a gente está acertando o tipo ali, já segura que é um enum vamos rodar esse teste aqui para ver o pequeno caba no fim retorna um String, quando a gente faz o desid ali

**[03:52]** então aqui está ok, dessa forma basta remover essa verificação e vamos ver, passou, maravilha tem um warning aqui, nosso Idress Test eu já removei esse cara, esse Idress Test, só para ter desencarro porque eu acabei importando aqui em cima, não tem nada de errado só que ele fala, não tem por que você importar ele perfeito, já removei esse warning, maravilha o nosso primeiro teste aqui está feito, justicei todas as propriedades vamos testar um segundo sinal, onde a gente passa o nosso ID vou copiar aqui, colo aqui, aqui a gente vai passar o nosso ID muito bom, faço o nosso Plan Cost, ID, vale do valor, perfeito remover esse warning ali, acho que vai passar, vou limpar ele agora e vamos para o próximo depois a gente testa o teste que vai ser bem simples, só para verificar se eu vou passar um valor inválido se ele não vai aceitar vou pegar aqui o nosso Plan Cost novamente só que eu vou passar um valor inválido eu vou passar um valor assim

**[05:43]** isso aqui não pode aceitar e o texto aqui, que a gente definiu um texto bem genérico, inválido Price eu podia até passar o Price aqui, fazer um sprintf Price is not valid, ele passa o preço certinho falando que esse preço não é válido eu consigo aqui até validar, Price Price, o valor do preço, is not valid Price perfeito vamos dar aqui e vamos ver se todos passam se passar a nossa avaliação da entidade está feitinha, está perfeita ó, teve um erro aqui, olha sem qual esse nome também não ficou legal, né when price is wrong os outros passaram, esse aqui que pegou vou testar no AntiValidationException, está certo e é isso está falando aqui que o valor é passado o valor precisa ser float, mas a gente passou em string, aí o erro foi meu também então vamos fazer o esquema

**[07:23]** passar um float, ele já me obriga a passar um float com várias casas decimais, só para instalar a exceção a ideia é verificar se aquela nossa expressão regular está ok e não estourou a expressão regular porque tem várias casas antes do ponto agora sim, só a mensagem está diferente aqui eu só mudo a mensagem, para validar essa mensagem também está ok e de tudo, se precisar mudar, muda apenas a expressão regular no geral está ok tem o padrão de dinheiro também, que a gente poderia combinar aqui na nossa entidade está certo certo aqui eu vou passar um valor bem maior para ele quebrar, seja um valor monetário que ele não aceita mas como eu disse, a gente poderia combinar com um padrão de dinheiro o que foi errado?

**[08:44]** isNotValid, isNotValid price é uma questão da mensagem, como ele faz um um %s ali, acabou no fim com o s, não funcionou bem e ele pega um string com um f ele vai conseguir pegar price agora pegou só que não está considerando depois as casas, está considerando apenas 4 casos decimais enfim, então eu não preciso validar em si a mensagem, porque de certa forma já validou o que importa para mim é que a validação funcionou, então posso até remover aqui isso não vou validar a mensagem, vou validar apenas a exceção perfeito, então com isso funcionou e a nossa entidade de custos do plano também está feita e testada é isso aí e bora continuar Legendas pela comunidade Amara.org

---

← [Validar a entidade plan cost](../m11-finalizando-as-entidades/f340-m11-a14-validar-a-entidade-plan-cost.md) · [Criar o agregado de user subscription](../m11-finalizando-as-entidades/f340-m11-a16-criar-o-agregado-de-user-subscription.md) →
