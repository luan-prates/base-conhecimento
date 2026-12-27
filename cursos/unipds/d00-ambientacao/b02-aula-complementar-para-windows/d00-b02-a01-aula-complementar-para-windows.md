---
tipo: aula
curso: "Engenharia de Software em IA Aplicada"
disciplina: "Ambientação"
modulo: "Aula complementar para Windows"
aula: 1
titulo: "Aula Complementar para Windows"
formato: video
duracao: "15:04"
status: transcrita
video_id: "6a048f0d51d167f5260d27cb"
temas: []
---

# Aula Complementar para Windows

[Engenharia de Software em IA Aplicada](../../00-curso.md) › [Ambientação](../d00-ambientacao.md) › [Aula complementar para Windows](d00-b02-aula-complementar-para-windows.md)

← [Boas-Vindas](../b01-boas-vindas-da-coordenacao/d00-b01-a01-boas-vindas.md) · [COMECE POR AQUI](../b03-comece-por-aqui/d00-b03-a01-comece-por-aqui.md) →

## Transcrição

**[00:20]** Fala meu povo, meu nome é Wesley, e essa aula complementar foi feita especialmente pra alunos que com certeza já passaram por algum desses problemas aqui dentro do hino. E é importante ponto resolver, é importante entender por que problemas acontecem. E eu vou dividir essa aula em 3 partes, como configurar o wsl e porque essa é a nossa recomendação oficial, entender e resolver os problemas no window sem usar wsl, de bônus como usar 1 skill que eu criei para personalizar os exemplos do seu próprio jeito dentro do Windows, então bora lá, o wcl é 1 subsistema que permite rodar 1 ambiente Linux diretamente no Windows e com isso a gente consegue executar e reproduzir os exemplos de forma fiel ao que os professores ensinam durante as aulas, então vamos abrir o repositório da UNPDS, eu deixei todos os comandos que a gente vai usar já aqui, vamos clicar em configurar wsl aqui no final, e basicamente a gente só vai copiar e colar o que eu já deixei pronto aqui, então eu vou abrir o powershell como admin pra deixar mais baixo, vamos organizar visualmente, Maravilha.

**[01:38]** 1º comando eu, habilico o WFL, habilico os recursos que o WFL 2 precisa, o Windows suporta caminhos de diretório de arquivo, de até 260 caracteres, então com esse comando a gente tira essa limitação do Windows. Então vamos lá, 1º comando, 2º grupo, para. E 3º comando. Maravilha, agora eu posso instalar wfla. E essa etapa costuma demorar 1 pouquinho, no final ele vai pedir pra reiniciar o Windows.

**[02:27]** E agora que terminou de reiniciar, a gente abre de volta ao powershell, a gente vai digitar dando pra ver se aquilo funcionou direitinho. Perfeito, no meu caso ele instalou 24, se ele instalou 26 ou 1 versão mais atualizada, não tem problema, e agora eu vou configurar meu usuário e minha senha. E pronto, eu estou dentro do Linux, dentro do Windows, e agora que o HDL está pronto, a gente vai instalar o que a gente precisa pras aulas, vou voltar lá no repositório da PDS, aqui agora só, fazer a mesma coisa de antes.

**[03:23]** Aqui ele está atualizando tudo e reparando alguma coisa se tiver quebrado também. Agora vamos garantir que o Git e o Python estejam instalados, e agora a gente vai instalar o node através do MVM Copiar esse comando aqui de baixo. E apesar de nas disciplinas 1 2 e 3 o professor usar o load 22, pro Windows eu recomendo instalar a versão 24. Maravilha. Agora que está tudo pronto, vou fazer 1 teste para garantir que realmente tudo funcionou se instalando o.

**[04:22]** Vamos ver. Esse é 1 comando bem demorado, então se ele for até o final, isso significa ter esse esforço todo e deu certo, mas caso não funcione, não se preocupa que na próxima parte onde eu vou mostrar os problemas do Windows, eu vou trazer 1 alternativa pra fazer o vou trazer 1 alternativa pra fazer o sensor funcional mesmo com conflitos no Windows. Quando a gente instala 1 ferramenta que por baixo dos planos é 1 binário executável, ela normalmente é montada com base no sistema operacional e em arquitetura do processador, e para esses binário funcionarem a gente precisa garantir que no Windows tenha alguns recursos instalados, O problema é quando o binário para o nosso computador simplesmente não existe.

**[05:11]** E esse infelizmente é muito comum, e nesse caso, a gente pode substituir todas as referências por exemplo do quem forflow node, pelo quem for flow JavaScript nos exemplos afetados que são os 2 exemplos 00E por ser voltado pra navegador essa alternativa ela é 100 por 100 feita em JavaScript e vai rogar sem nenhum problema de binário em qualquer computador, porém com 1 curto significativo em performance, mas não vai afetar o resultado dos exemplos pra aula. Então agora vamos instalar os recursos antes de continuar, os comandos também estão no repositório não em pds, é só também voltar lá pro final, vir aqui em problemas comuns no Windows, e aqui a gente vai ter, todos os comandos que a gente precisa executar, então vamos lá.

**[06:09]** 1º comando vai instalar recursos do visual estúdio. Tudo isso que está aparecendo na tela eu não estou clicando em nada tá? Só esperar mesmo. Agora vamos garantir o na versão mais atualizada. Aqui é a mesma coisa, eu não vou clicar em nada, ele vai instalar sozinho. Nesse último, eu recomendo você instalar a versão meia 4, mesmo que o seu processador for diferente, se já for meia 4, só instala ele, se for outro aí você instala também, então por exemplo, ah o meu é o arm meia 4 no caso de fato é, então pra mim vale a pena eu instalar tanto o meia 4 como o arm meia 4, é mais 1 questão de compatibilidade mesmo, e agora vamos instalar 1 de fato, vou vir aqui no topo e vou baixar também via nvn, pegar direto no release do tirando, Tá certo Vou desabilitar tudo, não quero receber notificações perfeito Agora que o nvm está instalado vamos instalar o node 24, pela mesma motivação que eu expliquei no WSL não tem binário

**[07:51]** pra node 22 no Windows do Ken forflow. Então nvm, os stellt, 24. E agora nvn e os 24 também, maravilha. E agora 1 coisa também é, se for a 1º vez que você instalou, provavelmente você vai tomar 1 erro quando eu digitar, 1 script do do npn. Então pra resolver esse erro aqui de permissão de stripts, é só pegar no mesmo arquivo, no mesmo documento, e ele dá permissão pra stripts aqui. Maravilha então quando eu fizer agora, está como funcionou.

**[08:39]** Obviamente aqui deu 1 erro porque eu digitei 1 comando aleatório só pra testar. Agora que está realmente tudo instalado de recursos e o também, vamos testar a instalação com aqui também. Provavelmente vai demorar, enquanto o wsl funcionou perfeitamente, no Windows ele estourou o comando, então nesse caso existe sim algumas alternativas baseadas nos MBA, mas honestamente eu não recomendo, que realmente você fez tudo e não funcionou, a gente troca no projeto todas as referências, ao TensorFlow Node, pelo TensorFlow, JavaScript.

**[09:42]** Então, é só vir aqui, ele vai estar o node, e a gente substitui pelo j s normal, e claro, instala a clube de novo então só pra garantir agora vamos testar com 0JSE é isso, aqui você pode ver o porquê a gente recomenda o wsl, porque enquanto no outro a gente só estuda aprende executa, aqui você tem que parar pra entender porque que o Windows não funciona pra procurar ah deu esse erro corrijo e aí no final ou você vai fazer 1 gambiarra ou você vai ter que instalar 1 alternativa diferente do que tem no exercício de fato então essa abstração toda ela pode comprometer o estudo mas é claro que cada pessoa cada aluno pode fazer do jeito que achar melhor, então dito isso eu vou mostrar outros conflitos mais básicos agora que também ocorrem no Windows pra quem quer manter o Windows em WSL por algum motivo.

**[10:56]** Ainda no mesmo documento, a gente também vai ter outros exemplos de conflito no Windows então por exemplo usar variáveis online não funciona, por padrão no Windows então, de forma baixa eu recomendo instalar o e atualizar os seus stripts. 1 outro problema é, quando a gente coloca aspas em argumento, no Windows é obrigatório que seja aspas duplo, então você garante de escapar, com essa mudança aqui qualquer erro que você tiver por conta de aspas simples, você já resolve. Comandos que são exclusivos de sistema como o RM, e tudo mais, você pode escalar o SHX e a mesma ideia do crossMB você vai colocar ele antes do comando por exemplo, SHXRM, a mesma coisa pro SHLHMod aqui, E 1 coisa também que eu fiz é, eu mapeei todos os exemplos onde isso acontece pra cada exemplo que eu estou citando.

**[11:58]** A mesma ideia acontece com o lobby, 1 outra coisa se você estiver usando o powershell ele não vai funcionar alguns operadores nesse caso eu recomendo você usar o powershell que é arcoalizado e não o que vem instalado na máquina, então você pode instalar ele por aqui. E agora você vai ter 1 2º que é 1, Windows que é o que a gente já está usando aqui, no 2º é, e nesse aqui ele vai ter a versão 7 e nesse aqui os operadores vão funcionar. 1 outra coisa legal que eu quis trazer pra vocês é, pra vocês não terem que fazer na mão ou por exemplo, alguém pode preferir usar CMD o outro não vai querer usar PowerShell personalizar vai querer usar o que vem no Windows e assim por diante.

**[12:54]** Então, da mesma forma que aqui você tem várias alternativas nesse outro documento, eu criei 1 skill, que já tem toda essa documentação mastigada dentro dela, e com isso você pode usar 1 LNM que você quiser pra simplesmente, falar, 1 exemplo tal não está funcionando no Windows, e a expectativa é que ela te mostre alguma das alternativas pra você escolher qual você gosta mais do Windows, por exemplo, você poderia ter 1 do repositório dos exercícios, instalar a a aqui, vamos ver o porque eu não instalei o Git no Windows. Então aqui eu escolho qual é o que eu quero, é feito tudo, E agora quando eu vier aqui nos agentes olha só, eu tenho a, bonitinha, já com todos os exemplos mapeados, com isso poderia por exemplo pegar o cloud, o o que for, e fazer 1 como eu mostrei aqui.

**[13:59]** Por exemplo pego o caso do e coloco o e qual é o exemplo que está dando erro. Ou, ah, deu erro nesse exemplo aqui. Window fin caminho então ele já vai dar alguma solução pra você, baseado no préconhecimento que tem nas skills, dessa forma você consegue ter 1 pouco mais de autonomia do que simplesmente, ou só wsl ou só CMD ou só power shell, você faz o que você achar melhor pro seu cenário. Por hora eu mapeei todos os possíveis conflitos desde 1 módulo 1 até o 4, e caso fugirem mais problemas ou mais conflitos, tanto o documento vai ser atualizado de forma mais rápida, como também se for necessário, a gente pode gravar mais 1 aula posteriormente com os novos problemas e as novos folufães.

---

← [Boas-Vindas](../b01-boas-vindas-da-coordenacao/d00-b01-a01-boas-vindas.md) · [COMECE POR AQUI](../b03-comece-por-aqui/d00-b03-a01-comece-por-aqui.md) →
