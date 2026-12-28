---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Acoplamento e saúde da aplicação ao longo do tempo"
aula: 12
titulo: "Handoff para Agentes e Inicio da Refatoração"
duracao: "08:34"
status: transcrita
conteudo_id: 18122
video_id: "567a9537-a463-492c-9b26-6dfbc2bb0120"
temas: []
---

# Handoff para Agentes e Inicio da Refatoração

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Acoplamento e saúde da aplicação ao longo do tempo](fc11-m02-acoplamento-e-saude-da-aplicacao-ao.md)

← [Iniciando Execução do Plano](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a11-iniciando-execucao-do-plano.md) · [Refatorando e Verificando Mudança no Gráfico](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a13-refatorando-e-verificando-mudanca-no-grafico.md) →

## Transcrição

**[00:01]** Bom, pessoal, o nosso agente aqui terminou e ele fez a instalação, ele conseguiu verificar aqui também o nível de cobertura em relação ao quanto que ele conseguiu trabalhar, mas eu acho que o maior ponto importante aqui que ele deixou claro aqui para a gente é essa nossa comparação de antes e depois. Porque ele fez a implementação dessa rede de segurança dos testes que a gente estava querendo, né? Então, ele realizou a nossa tarefa A, B e C aqui para a gente, mas ele não fez nenhuma refatoração, né? Uma coisa interessante é que ele pegou edge cases, que é o que eu tinha falado para vocês, né? E fez esse ajuste aqui. A única coisa que ele fez uma ressalva, que ele vai ter que resolver depois, é o teste que dá um skip em relação à parte de pagamento, tá?

**[00:54]** Eu tenho algumas opções aqui, tá? Que eu posso fazer agora, tá? Uma coisa eu poderia pedir pra ele já ir pra refatoração ali do meu piloto e depois fazer a verificação, tá? Mas eu vou querer criar uma nova, uma nova, uma nova janela, né? Uma nova sessão aqui pra mim. Tem, tá? Só pra você saber, existe uma, uma como que eu posso dizer, uma skill que é chamada de handoff? Deixa eu ver se eu tô com ela aqui, ó. Handoff. Eu acho que eu não tô com ela aqui. Eu vou instalar essa skill aqui junto com você pra você ver. Essa skill, tá?

**[01:41]** E galera, só tô dando um exemplo, mais uma coisa que você pode aprender, mas isso aqui não é obrigatório, tá? É muito mais algumas curiosidades. Tem uma skill que chama handoff. Que é o mesmo cara que fez o Grilled Me. Olha só, tem bastante gente, pelo menos nesse momento. Eu vou copiar aqui e vou instalar essa skill aqui pra mim, tá? O que que essa skill, ela faz no final das contas, tá? Ela pega tudo que aconteceu naquela janela e faz, e gera um arquivo aleatório, onde nesse arquivo, tá? Tem tudo que aconteceu na sessão anterior, como se fosse uma espécie, uma compactação, mas pra você conseguir passar pro próximo agente, tá? Então, a ideia ali no meio da história é, eu quero passar o que aconteceu aqui para uma outra sessão, para um agente, para não começar do zero. Como é que eu faço? Entendeu?

**[02:36]** E aí, então, eu estou instalando aqui o handoff. Então, essa skill ajuda bastante quando você não quer começar do zero totalmente, você pode dar um handoff e aí você pode até focar, escolher o handoff, passar mais detalhes ali. Então, eu vou dar um reload aqui, skills aqui para mim. E agora eu vou dar um handoff aqui para mim. Compactar a conversa para um outro agente poder conseguir trabalhar. Então, eu vou colocar. Ele pergunta, por que a última sessão vai ser utilizada? Minha próxima sessão vai ser utilizada para fazer a... Próxima sessão será usada para fazer...

**[03:23]** A refatoração piloto conforme o arroba plan.md. E vou dar um enter agora aqui para mim. Então, o que vai acontecer agora no meio da história? Ele vai entender tudo o que aconteceu, porque ele tem isso no contexto. Vai olhar também de novo o plan.md. E aí, provavelmente, ele vai gerar um arquivo para mim, temporário. E aí, nesse arquivo, ele vai trazer os detalhes. que aconteceram nessa sessão, pra que na próxima eu não comece ela do zero, tá? Então é basicamente isso que acontece. Ele tá falando, inclusive, que ele vai deixar o arquivo na parte temporária do meu sistema operacional, porque eu tô com bypass permission, senão ele iria fazer dentro do meu container ou dentro ali do meu projeto, tá? Então ele vai escrever agora esse documento, vamos aguardar um pouquinho aí.

**[04:23]** Prontinho. Ele falou aqui do handoff que ele acabou de criar aqui pra mim. Eu vou colocar aqui, traga o conteúdo gerado. Só pra eu ver o handoff dele. Obviamente que eu poderia dar um catch no caminho e eu mesmo pegar pelo terminal, mas vamos colocar dessa forma mesmo aqui. A gente já tá mexendo com a IA e eu não tô nesse momento preocupado com os meus tokens, tá? Nesse momento eu tô dando aula, tá, galera? Token é algo que você sempre deve tentar economizar de forma geral, tá? Então, vamos ver aqui o que ele vai colocar. Bom, ele gerou aqui, ele trouxe aqui para mim o texto do Randolph.

**[05:09]** Basicamente, é a compactação dele, né? Próxima sessão, refatoração piloto, etapa D do Docs Plan. Executar a fase D, especificação aqui, princípio que rege tudo. Não esquecer, rede de segurança trava o comportamento atual. Estado atual, ele trouxe o estado atual, arquivos novos e alterados, ele trouxe o plano de execução, o RAID, ele vai trabalhar, por exemplo, com o TDD, provavelmente, transformar o SKIP, ele vai o GREEN, em relação a fazer passar o teste, a verificação, depois o GREEN, armadilhas conhecidas, que ele trouxe, as skills sugeridas, eu tenho o SUPERPOWERS, aqui tem o Test Driven Development, que é uma etapa explícita pra trabalhar com o TDD, fazer os commits e etc, e etc, e etc. Comandos úteis. Então, é isso que ele gerou naquele handoff, tá? Então, isso aí é interessante.

**[06:05]** E o handoff, ele tá em qual arquivo que ele trouxe aqui pra gente? Nesse caminho aqui, ó. Tá? Então, o que que eu vou fazer agora aqui nesse momento é, eu vou dar um commit aqui pra mim, tá? Somente pra ele comitar a... o que a gente criou aqui com plano e coisa desse tipo, e ele também mexeu nos testes, e ele também instalou, né, A parte lá de cobertura de código também, mudou o package.json, Então deixa ele fazer o commit ali pra gente. Eu não tô trabalhando com múltiplos branches, Mas pelo menos vamos comitar de uma parte pra outra Só pra gente também não forçar a barra, tá? Então, tá aqui feito. Agora o que eu vou fazer? Eu vou limpar essa seção, tá?

**[06:51]** Então eu posso colocar baseado no end of e vou passar o caminho do arquivo e no arroba plan.md, Realize a refatoração aqui piloto. Estou colocando assim um prompt extremamente simples, né? Após refatorar, reanalyze. Após refatorar, Verifique sempre todos os testes aqui pra mim.

**[07:46]** Meu cloud.md provavelmente não está dizendo sempre quando você fizer, rode os testes novamente, etc. Então, vamos botar esse cara pra rodar agora aqui e vamos ver o que vai acontecer ali pra gente. Agora a gente vai ter que esperar um pouco. Agora um ponto importante é, ele vai ler... o arquivo, vê o código relevante e ele vai chamar a skill que vai trabalhar com o TDD pra ele fazer esse ciclo de TDD aqui nesse nosso aspecto. Então ele já carregou a skill aqui que ele precisava, está lendo os arquivos e o que eu vou fazer agora, eu vou parar o vídeo aqui enquanto ele está mexendo, Assim que ele terminar a gente começa no próximo vídeo só pra ele não ficar gigante aqui pra gente. Então vamos nessa.

---

← [Iniciando Execução do Plano](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a11-iniciando-execucao-do-plano.md) · [Refatorando e Verificando Mudança no Gráfico](../m02-acoplamento-e-saude-da-aplicacao-ao/fc11-m02-a13-refatorando-e-verificando-mudanca-no-grafico.md) →
