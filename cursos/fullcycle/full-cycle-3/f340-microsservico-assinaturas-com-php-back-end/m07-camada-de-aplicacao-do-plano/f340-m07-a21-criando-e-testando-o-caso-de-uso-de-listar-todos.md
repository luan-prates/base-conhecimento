---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Aplicação do Plano"
aula: 21
titulo: "Criando e testando o caso de uso de listar todos os planos"
duracao: "14:25"
status: transcrita
conteudo_id: 12805
video_id: "b53f9a75-9774-47a4-add1-a91a4cbcc128"
temas: []
---

# Criando e testando o caso de uso de listar todos os planos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Aplicação do Plano](f340-m07-camada-de-aplicacao-do-plano.md)

← [Criando e testando o caso de uso de remover um plano](../m07-camada-de-aplicacao-do-plano/f340-m07-a20-criando-e-testando-o-caso-de-uso-de-remover-um.md) · [Boas vindas ao laravel](../m08-comecando-com-o-laravel/f340-m08-a01-boas-vindas-ao-laravel.md) →

## Transcrição

**[00:00]** Continuando, se a gente abrir agora a nossa interface do repositório, a gente implementou praticamente todos. Para finalizar a gente pode fazer o nosso find all. Vamos lá. Aqui é o nosso get plans, unit test. Aqui a gente pegou o nosso paginate, certo? Só queria conferir isso. Poderia até ter chamado ele de get paginate. Poderia. Ficaria mais preciso, mas agora a gente tem que ver se fica com o nome mais claro ainda para ficar bem tranquilo de diferenciar. Eu chamei de find all, por exemplo, find all use case, find all plans, enfim. Vamos colocar aqui o nosso test, tend core, plan, use case. Eu chamei de find all plans, use case, unit test. Vamos dar o use aqui, vamos ver se a minha inteligência só me ajuda a completar. Maravilha. O nosso teste. Perfeito. Quase manda muito bem. Essa é outra forma de criar mock, mas vamos usar aqui. Vamos pegar aqui de algum

**[01:47]** outro plano do find, desse find aqui. A gente já mostrou bastante sobre esses conceitos, então a gente pode adiantar um pouquinho. Então a gente moca a interface, certo? Só para definir o que tem que ter o nosso parâmetro aqui, o nosso find all plans, use case. Faço o repositório. Tenho que dar um erro, porque esse cara não existe ainda. Beleza. Colocando o erro assim. Agora sim. Aqui eu vou chamar o method find all, uma vez. Por enquanto não está passando nenhum parâmetro. Aliás, lá a gente não espera nenhum parâmetro.

**[02:46]** Espera sim o filter. Poderia ter passado um editor para cá também. Poderia. Por ora vou passar nada não. E esse retorno, por enquanto vai tornar um array vazio, que está ok também. Depois a gente trabalha nos demais itens. Vamos criar esse cara aqui. Use case, tend core, application, use case. A gente quer o nosso find all. Vou copiar e adicionar um outro, só para dar uma adiantada boa. Ver o nome aqui certinho. Ok, method equite, por enquanto vou deixar ele zeradinho. Void aqui, não precisa retornar nada, só para não dar erro. Beleza, eu dou case, eu rodo aqui, não vai ter nenhuma falha, está tudo certo.

**[03:43]** Esse retorno aqui vai tornar vários planos, vamos ler o plano. Um plano A, plano 1 e a descripção para mim. Retorno plano 2 e 3. Só para ter alguma coisa. Beleza. Aí esse retorno aqui, vou ter que adicionar um editor de saída certinho para ele. Depois a gente valida esse ponto. Se eu rodar aqui, na verdade vai falhar, porque a gente não chamou o nosso find all. Vamos chamar aqui para passar. Vamos chamar aqui de int x, que é o que me retorna.

**[04:40]** No find all a gente tem que passar esses parâmetros, por enquanto eu não vou passar nada, perceba. Não passa nenhum filtro e menos ainda a ordem. Vou deixar a ordem de full, sendo desk. Beleza, só para não dar erro aqui. Se eu rodar isso aqui, vai dar um warner ali, porque não deu nenhuma inserção. Não deu nenhum warner, mas já está ok. Porque de certa forma já está uma inserção que o SPIOS está verificando que realmente morreu esse cara. Agora então eu já posso terminar a entrada. Na entrada aqui eu vou falar que eu posso ter um jit show de entrada. Acho interessante. Vamos chamar aqui um input. Acho que eu já tentei um jit show que tem esses mesmos parâmetros, que é justamente nesse paginate aqui. O jit show aqui é de input find all plans. Porque ele é bem específico.

**[05:50]** Aqui eu renomeio ele. Aqui que eu vou ter o filter e o order body. Deixando aqui por desk. Beleza? Então aqui no nosso teste eu vou falar que eu vou ter um new. Aqui a gente passa o filter, chamado a, e o order. Agora a gente quer fazer a implementação. Fala que eu vou receber esse cara daqui, chamado input. Ok, já parou o erro. Muito bom. No próximo passo eu verifico esse response. Expect. Aqui é o que eu espero. Esse response vai ser um jit show específico de saída. Então eu vou ter aqui um output. Output find all plans jit show. Aqui eu venho. Eu vou pegar esse outro jit show aqui, desse de plans.

**[07:35]** CTRL SHIFT S. Salvei ele com o nome de output find jit show. Renomei o nome da class. Na saída aqui. Certo? Aqui eu retorno os itens. E apenas os itens que eu preciso né? É, já que eu estou retornando todos os itens, essas outras informações vão se levantar. O total eu vou retornar também. Maravilha. Lembrando que a gente vai converter item por item para esse outro tipo de output jit show aqui. Para não retornar essas próprias entidades. Poderia, não estaria errado não. Beleza? Importar essa class. Será que vai falhar? Porque aqui não está retornando nada. Agora sim. Então o que a gente faz? Eu retorno um nil. Output jit show. Aqui nos itens.

**[08:34]** Por enquanto eu simplesmente pego nossas entidades retornadas e mando elas. E no total eu mando um nil. Só isso. Isso que a gente vai fazer passar. Se tiver algum erro. É importante a gente ir rodando os testes aqui para ver se não quebrou nada. Está quebrando aqui. Por causa do instance of. Indefinido o método. Instance of. Deixa eu ver se está errado. Subi. Instance of. Roda aqui de novo. Passou. Agora a questão de ponto mais estrito. Onde a gente verifica cada item retornado. A gente converteu. Poderia verificar se retornou as entidades. Sem erro.

**[09:31]** Mas eu vou verificar se converteu cada item. Igual a gente fez aqui. Fazer um remap. Eu verifico se cada item retornado é uma instância de output jit show. Isso aqui já vai falhar. Tem que falhar porque os itens estão tornando uma instância da entidade. Olha só. Falhou. Para garantir que está convertendo. Agora eu vim aqui e mudo a nossa implementação. Então eu vou converter essas entidades. Faço um remap. Remap. Pego a entidade. Converto. Já foi. Autocompletou aqui para mim.

**[10:19]** Vamos ver aqui. Perfeito. E a quantidade aqui também a gente pode validar isso também. Acho interessante. Eu faço um total. O total eu mando de acordo com o que eu tenho aqui. Então 3. Tem que retornar um total de 3. Subi. Vai que ele retornou por algum motivo a implementação em raio. 4 ou 5. Um valor diferente do que tem que retornar. Perfeito. Está passando certinho. O total também está certinho. Tanto os itens e o total estão perfeitos. Assim como tem que ser.

**[11:06]** Inclusive aqui a gente poderia ter essa mais criteriosa. Embora acho que não faz sentido. Onde eu poderia verificar por exemplo. Até que eu testarei o próprio DTO. Embora a gente já testou indiretamente lá nesse aqui. A gente já testou aqui. Eu verificaria se o name ele não colocou o name em uppercase e lowercase. Se ele não mudou o cratério. Ou concatenou alguma coisa no final. Ou no início. Ou fez um trim. Enfim. A gente já validou isso de certa forma aqui. Eu diria que a gente vai testar o próprio output de DTO. Validar se esse cara aqui. Esse método que faz a conversão. A gente validaria se ele não fez nenhuma cagadinha aqui. Não precisa. Porque se eu fizer. Ele já vai expor a exception ali. Em outro teste. Então a gente já tem um ciclo completo. Onde a gente abrangeu todos esses cenários daqui. Se eu preferir analisar. Vou só fazer um segundo teste aqui.

**[12:06]** Aqui a gente podia também trabalhar com os datasets. Para receber retornos diferentes. Eu quero receber esses plans através de datasets. Seria uma opção interessante. Para não ter que fazer isso aqui. Por hora que está o que para a gente? Vamos chamar aqui de ifemptplans. Faltou a questão dos filtros também. O autocomplete que me ajudou a pensar nisso. Minha ideia nesse caso aqui é simplesmente tornar um array vazio. Aqui o total tem que ser zero. E está tudo certo. Esse teste que nem vai funcionar por ele. Porque é um array vazio. Para ver quando não tem dados. Se ele não quebra nada.

**[12:53]** Aqui faltou a questão dos filtros. Porque aqui agora a gente pode usar um xpsis também. O que o nosso findall espera? Espera para mente o filter. Vou até crescer o jogo aqui para cima. Para ver se está passando os valores certinhos. Então, o gto recebe o nosso gto. Agora que eu passo no primeiro planeta vai passar o nosso filter. E no segundo ele passa o nosso orderby. Deve falhar. Falhou porque não deu match. Aqui a gente não utiliza esse cara. Veja que ele ia bastar um batido.

**[13:41]** Isso é importante. Então, eu passo o filter e o orderby. Agora vai passar. Agora a gente garantiu também que está passando os valores corretos para o repositório para poder filtrar estes dados. A questão de filtrar ou não os valores, depois a gente vai na prática com um teste de integração. Onde a gente vai no banco, verifica se retorna os filtros certinhos. Enfim, como a gente trabalha com mock, então fica meio inválido fazer esse teste de filtro. Mas, a questão dos parâmetros, a questão da redundância, a questão dos detalhes específicos de cada parâmetro, valores, etc. Está tudo ok. Isso é o que a gente precisa e bora continuar.

---

← [Criando e testando o caso de uso de remover um plano](../m07-camada-de-aplicacao-do-plano/f340-m07-a20-criando-e-testando-o-caso-de-uso-de-remover-um.md) · [Boas vindas ao laravel](../m08-comecando-com-o-laravel/f340-m08-a01-boas-vindas-ao-laravel.md) →
