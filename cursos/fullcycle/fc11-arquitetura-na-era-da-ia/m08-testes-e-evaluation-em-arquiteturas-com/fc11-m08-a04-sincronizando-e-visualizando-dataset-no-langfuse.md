---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Testes e Evaluation em Arquiteturas com IA"
aula: 4
titulo: "Sincronizando e visualizando dataset no Langfuse"
duracao: "06:36"
status: transcrita
conteudo_id: 18783
video_id: "a907058e-95c8-45be-9db5-a372664054a2"
temas: []
---

# Sincronizando e visualizando dataset no Langfuse

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Testes e Evaluation em Arquiteturas com IA](fc11-m08-testes-e-evaluation-em-arquiteturas-com.md)

← [Validando dataset para sincronização com o Langfuse](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a03-validando-dataset-para-sincronizacao-com-o.md) · [Testes determinísticos em aplicações com IA](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a05-testes-deterministicos-em-aplicacoes-com-ia.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior eu mostrei para vocês a estrutura do nosso dataset e tudo mais, e aqui eu só queria mostrar na realidade a integração entre o Aço, a sincronização com o LangFuse. Então se você olhar aqui, eu tenho o nome do meu dataset, a descrição, eu tenho o caminho onde ficam os meus arquivos, os meus casos aqui, aqui basicamente o modelo de como fica o meu data model com todos os meus campos. Ele vai carregar, beleza, load cases, ele vai validar o dataset, que foi o que a gente acabou fazendo, mas aqui nesse vídeo eu queria falar mais sobre esse cara, que é o nosso sync dataset. Esse sync dataset, o que ele vai fazer? Ele vai fazer a autenticação lá no Langfuse, inclusive se ele não conseguir, ele vai dar um erro, e aqui ele vai rodar um create dataset.

**[00:48]** Nesse create dataset, a gente tem um loop. E para cada item daquele JSON, ele vai passar lá o dataset name, o ID daquele case, a pergunta e a resposta esperada. Isso aqui é um ponto importante, tá? Por quê? Porque a gente vai pegar aquelas informações e quando a gente coloca ali como resposta esperada, quando nós formos rodar qualquer teste ou experimento em relação àquele dataset, eu tenho isso aí como ponto da verdade. Ou seja, qualquer coisa que a IA responder, ela tem que, de forma geral, bater com o que eu estou esperando. Então, é uma forma de eu fazer aqueles meus testes semânticos. Então, quando eu for rodar qualquer coisa contra a IA, o meu ponto de referência, no final das contas, vai ser esse caso onde eu tenho essa expected output.

**[01:40]** E eu tenho aqui tags com os meus metadados, normalmente, caso ele produza. Então, depois disso, eu dou um flush. E tudo mais, se eu tenho validate only, ele não vai fazer o sync ali para a gente. Então, se eu chegar aqui e rodar... Cadê o meu camarada? Evolve o dataset, o que vai acontecer? Olha só, ele fez a validação e agora ele pegou o nome do dataset e fez o sync lá com o meu Langfuse. Então, se eu acessar o meu Langfuse de forma geral... eu tenho aquele meu projeto que eu tinha antes, que é o FCIA e o FCIA RAG, mas se você olhar aqui, no menu aqui do Langfuse, o Langfuse é muito grande, né?

**[02:28]** Mas normalmente, sei lá, em módulos, em momentos anteriores, a gente pode ter falado de prompts ou qualquer coisa desse tipo, ou da parte de tracing, mas aqui a gente está focado principalmente em avaliação. Se eu for em datasets, você vai ver que ele está vazio. Eu posso criar manualmente ou posso fazer isso via API. Então, na hora que eu faço isso via API, deixa eu dar uma atualizada agora aqui, ele vai trazer aquilo que a gente subiu. Um ponto importante é a independência. O que isso significa no final das contas? Eu posso rodar isso quantas vezes quiser. Ele não vai duplicar. Ele vai alterar os dados existentes. Isso é importante para você manter o seu dataset consistente. Ele pode ir crescendo, você pode adicionar casos, mas você não destrói nada aqui em cima. E aí, quando eu clico nesse dataset, eu vou ver aqui os meus itens.

**[03:16]** Então, eu tenho o ID do meu item. Uma dica que eu dou, você pode usar normalmente os IDs com prefixos referentes à intenção do que você tem naquele momento. Então, por exemplo, eu tenho ambíguo, ou seja, são perguntas ambíguas. As perguntas negativas, a pergunta, nesse caso, sobre as empresas, pergunta sobre o produto. Então, a parte sobre billing, sobre plano, sobre SLA e tudo mais. Então, você acaba separando. E nesse caso aqui, você vai perceber que eu tenho input e o expected output. Então, se eu entro nesse cara aqui, vamos lá, o que eu tenho? A pergunta e o output que eu espero, por exemplo, da minha IA seja essa.

**[04:02]** E os metadados são esses caras aqui que eu estou trazendo. Metadados, no caso, são tags que são importantes aqui para mim que eu vou trabalhar. Então, no final das contas aqui, eu tenho tudo isso. Colocado bonitinho aqui para mim nesse meu dataset. E aí, uma vez que eu tenho isso registrado, aí que a coisa começa a fazer mais sentido, porque a gente tem essas informações para trabalhar. Inclusive, a dica que eu dou é assim, quando a gente está desenvolvendo, a gente está muito acostumado a trabalhar e sair desenvolvendo, programando. Utilizando IA hoje em dia e tudo mais. Mas o grande ponto aqui, que você sempre tem que pensar, é o seguinte. Uma das coisas mais importantes para que tudo isso funcione é até...

**[04:50]** muito bem feitos, tá? Então, e ter esses datasets muito bem feitos é algo complexo, ainda mais quando você tem, sei lá, um agente que faz muita coisa, né? Ou um agente responde coisas extremamente variadas, mas mesmo que seja no mesmo escopo. Então, criar esses datasets é tão importante quanto você programar e rodar os testes em cima, tá? Então, eu tenho esse dataset com esses itens, mas assim, eles estão consistentes, eu fiz bastante verificações para fazer sentido na hora da gente rodar as aulas aqui do nosso curso, mas saiba que no dia a dia, esses datasets, eles podem ser bem grandes, eles podem ter muita informação, tem que ser feita de uma forma extremamente intencional, então assim, não ignorem isso, porque um dataset mal feito faz com que...

**[05:45]** todo o resto acabe desencadeando. E eu vou te dizer, na maioria dos casos que eu peguei aqui e que eu pego nos meus projetos, às vezes eu gasto 80% do tempo criando ou tendo um dataset muito bom, então tem que falar com gente da área de produto, tem que entender, sei lá, com alguém na área de vendas, pegar o histórico de um CRM e ver como é que, sei lá, a sua equipe de suporte estava respondendo e aí como que você quer trabalhar, por exemplo. Então, isso aí. é um ponto extremamente importante e eu espero que você leve isso em consideração. Tá? Eu faço questão de frisar, qualidade do dataset, ele é tudo basicamente quando a gente vai trabalhar com esses tipos de testes, evaluation e etc, beleza? Então tá aqui nosso dataset, vamos seguir aí com os próximos passos.

---

← [Validando dataset para sincronização com o Langfuse](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a03-validando-dataset-para-sincronizacao-com-o.md) · [Testes determinísticos em aplicações com IA](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a05-testes-deterministicos-em-aplicacoes-com-ia.md) →
