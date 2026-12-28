---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Integração contínua"
modulo: "Iniciando com CI"
aula: 1
titulo: "Criando software exemplo"
duracao: "05:28"
status: transcrita
conteudo_id: 6780
video_id: "250f4659-9b8e-47b6-aac5-4360a5f3a436"
temas: []
---

# Criando software exemplo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Integração contínua](../f304-integracao-continua.md) › [Iniciando com CI](f304-m03-iniciando-com-ci.md)

← [Código-fonte](../m02-codigo-fonte/f304-m02-a01-codigo-fonte.md) · [Criando primeiro workflow](../m03-iniciando-com-ci/f304-m03-a02-criando-primeiro-workflow.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai fazer o seguinte, eu vou desenvolver um programa muito simples aqui em Go, também vou criar um teste muito simples aqui em Golang também, pra que? Para que a gente possa criar um repositório no GitHub, subir isso lá para o GitHub também. E depois que nós fizermos isso, nós vamos configurar uma action no GitHub para que nós possamos fazer esse processo de teste aí com integração contínua. Legal? Então vamos lá pra gente dar uma brincada e ter os primeiros contatos com isso aqui. Bom, primeiro passo que eu vou fazer aqui, eu vou criar um programa muito, mas muito simples aqui com o Gol mesmo. Vou criar um programa de fazer uma conta de somar aqui pra gente, tá? Então vou colocar aqui package gol, package main, vou criar aqui uma função principal main, que ela vai ser chamada, vou criar também uma função chamada aqui de soma, aqui pra mim, onde recebe A, que é um inteiro, recebe B, que é um inteiro e retorna um inteiro também, que é o retorno dele, A mais B.

**[01:16]** Legal? Então está aqui essa paradinha aqui pra mim, está feita, isso aqui está aparecendo porque toda a função no Gol que é exportada, ou seja, que ela é pública, a gente tem que colocar uma descrição, nós temos que documentar o que essa função faz, legal? Mas não é o nosso problema agora aqui. Agora o que eu vou fazer? Eu vou mandar imprimir o valor da soma de algo que a gente colocar aqui. Então vou colocar assim, soma é 10 mais 10, legal? Maravilha aqui, vou pedir pro Gol rodar esse programa, então vou dar um gol run math.gol e ele imprimiu 20 aqui também, aqui bonitão pra mim, legal?

**[02:03]** Agora que ele fez isso e imprimiu aqui esse valor e está funcionando, mesmo assim eu quero garantir que o meu código funciona, e por caso disso eu vou criar um outro arquivo aqui chamado de math-test aqui pra mim, legal? .gol E esse arquivinho aqui, math-test, eu vou colocar ele dentro do próprio package main mesmo, não tem problema, nesse nosso caso, package main, tá? E o que eu vou fazer nesse cara aqui? Eu vou criar uma função chamada test-soma, legal? Onde eu recebo um T do meu pacote testing, aqui .gol, onde a gente vai realizar o teste aqui. Se você perceber, o meu próprio Visual Studio Code, eu tenho aqui o plugin do Gol instalado, a extensão de Gol instalado, consigo até rodar esse teste clicando aqui no run test. Como que eu rodo um teste aqui muito simples com o Golang? Eu vou fazer o seguinte, eu vou falar que um total é igual a soma de, sei lá, 15 mais 15, legal? E o total disso a gente sabe que é 30, né? Então eu vou colocar o seguinte, e se o total for diferente de 30, quer dizer que tem alguma coisa errada, então eu vou colocar um erro aqui, falar que o meu teste não passou. Então eu vou colocar o seguinte, T.error, deixa eu só somar aqui, T.error, vou colocar error f, o error f eu consigo passar o argumento, eu vou colocar aqui, resultado da soma é inválido,

**[03:51]** e daí eu posso colocar assim, resultado, eu vou falar que esse é o resultado, o valor esperado era esse valor que era ser esperado, eu vou colocar um vírgula, vou colocar o resultado que é o total, e o valor que era esperado era 30, então daí ele vai substituir o total por esse porcentagem d, que é um dígito, e vai trocar esse d aqui também pelo 30, legal? Ou seja, ele vai tentar fazer a soma, se a nossa soma não der muito certo, não vai funcionar, então vou clicar aqui em Run Test, e passou aqui o nosso teste, se eu tivesse colocado aqui, sei lá, 35, ou tivesse mudado o valor aqui da soma, sei lá, para 11, e eu rodar meu teste, ele ia falar que não passou, o resultado da soma é inválido, o resultado é 26, o esperado era 30, legal? Nesse nosso caso aqui, eu vou deixar 15, então é pra funcionar que o nosso resultado está passando o nosso programa, maravilha, eu estou muito feliz e contente, porque agora a gente tem o nosso primeiro programinha. No nosso próximo vídeo, nós vamos criar o repositório, comitar essas alterações no nosso repositório, colocar tudo isso lá no GitHub, e depois nós vamos começar o processo de sempre, fechou? Então vamos que vamos!

---

← [Código-fonte](../m02-codigo-fonte/f304-m02-a01-codigo-fonte.md) · [Criando primeiro workflow](../m03-iniciando-com-ci/f304-m03-a02-criando-primeiro-workflow.md) →
