---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Nova feature - desafio inicial"
aula: 3
titulo: "Geração de script de assets"
duracao: "17:59"
status: transcrita
conteudo_id: 17991
video_id: "b5c74727-3f32-4303-bb3d-f4be008fa92b"
temas: []
---

# Geração de script de assets

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Nova feature - desafio inicial](fc09-m10-nova-feature-desafio-inicial.md)

← [Assets estáticos e problemas relacionados no contrato](../m10-nova-feature-desafio-inicial/fc09-m10-a02-assets-estaticos-e-problemas-relacionados-no.md) · [Implementando feature de upload](../m10-nova-feature-desafio-inicial/fc09-m10-a04-implementando-feature-de-upload.md) →

## Resumo da plataforma

### Fixtures grandes fora do controle de versão
Arquivos de teste pequenos podem ser versionados sem custo relevante, mas um vídeo de 2 GB introduz problemas de repositório, sincronização e armazenamento. A solução é manter apenas os artefatos leves no controle de versão e gerar o arquivo grande sob demanda. Isso preserva a reprodutibilidade dos testes sem inflar o projeto com binários desnecessários.

### Script avulso como parte da especificação da feature
Quando a feature depende de inputs estáticos específicos, esses artefatos precisam aparecer no contrato técnico da implementação. Aqui, além de samples menores e referências de thumbnail, surge uma exigência nova: um script separado para gerar `oversize-video.mp4` fora do repositório. Esse script vira parte do setup operacional da feature, não apenas um detalhe de infraestrutura.

### Arquivo esparso com `dd`
Um arquivo esparso representa um tamanho lógico grande sem ocupar blocos proporcionais em disco. Usando `dd` com `seek`, é possível criar um arquivo cujo tamanho reportado é 2 GB, embora o consumo físico seja próximo de zero. Isso é útil para testar validações baseadas em metadado de tamanho sem precisar armazenar um vídeo real desse porte.

### `ls` versus `du` na validação do resultado
Retomando o cenário do arquivo oversized, a verificação depende de distinguir tamanho aparente de uso real em disco. `ls -lh` mostra o tamanho lógico do arquivo, enquanto `du -h` mostra os blocos efetivamente alocados no file system. Em um arquivo esparso, essa diferença confirma que o script gerou um artefato grande para o sistema, mas barato para o disco.

### Limite da técnica no upload real
O arquivo esparso resolve o problema de armazenamento local, mas não elimina o custo de transmissão quando o upload realmente ocorre. Se a aplicação valida o tamanho a partir do fluxo enviado, os dados ainda precisam trafegar como stream para que o servidor observe o metadado e processe a entrada. Portanto, a técnica é excelente para fixture local, mas exige atenção ao comportamento do pipeline de upload.

### Harness para agentes em domínio específico
Harness, neste contexto, é o conjunto de instruções, scripts e referências que evita que o agente fique perdido durante a implementação. Lembra da documentação e do fluxo técnico já definidos anteriormente: agora eles são estendidos com um script operacional que o agente pode executar quando precisar de um arquivo acima de 2 GB. Sem esse suporte explícito, a automação tende a falhar justamente nas partes menos triviais do domínio.

### Registro do script em `agents.md`
Não basta criar o script; o agente precisa saber que ele existe e quando usá-lo. Por isso, o caminho do gerador de fixture oversized deve ser documentado de forma curta e objetiva em `agents.md` ou no arquivo equivalente usado pelo ambiente. Essa anotação transforma conhecimento implícito em instrução executável para testes futuros.

### Separação entre `main` e branch da feature
A documentação consolidada pode ser publicada em `main`, enquanto scripts e mudanças de implementação permanecem isolados no branch da feature. Essa separação reduz ruído no histórico principal e mantém claro o que já é especificação estável versus o que ainda está em desenvolvimento. No caso da fixture oversized, a ideia e o contrato podem entrar antes, mas a materialização técnica fica restrita ao branch `feature-03`.

## Transcrição

**[00:01]** Bom, pessoal, como é que eu falei no vídeo anterior? Nós temos essa situação em relação a vídeos, né? Então, o que eu quero fazer aqui? Eu quero, na realidade, facilitar a minha vida e ajudar aqui a desenvolver essa feature. E essa feature, na realidade, ela vai me ajudar durante todo o processo, porque o upload de vídeo vai ser utilizado em tudo quanto é lugar. Entendeu? Então, isso é como se fossem, vamos dizer, testes automatizados. Então, o que eu posso fazer? Eu posso colocar em modo planejamento, posso utilizar outros plugins aqui interessantes, mas o que eu vou fazer é o seguinte, eu vou colocar de uma forma bem simples aqui para IA, em modo planejamento aqui mesmo, eu vou colocar o seguinte, no meu arroba contract.md aqui, preciso...

**[00:56]** de inputs estáticos conforme o documento preciso que você gere esses arquivos incluindo o thumbnail, porém o arquivo de 2 gigas, preciso ter um script que será utilizado para fazer a geração sob demanda, pois ele não ficará no meu controle de versão. Os outros scripts eu posso, porque os arquivos são pequenos, no meu controle de versão.

**[02:02]** Logo, preciso da geração desse script avulso. E vou dar um enter aqui para mim, na realidade, ele tirou do meu modo planejamento, né? Deixa eu colocar aqui. E uma coisa que é importante, por que eu estou falando isso, galera? Porque provavelmente esse script vai acabar caindo no meu agents.md para ele saber que toda vez que ele precisar testar um arquivo acima de 2GB, para ele executar aquele script, porque esse script vai gerar um arquivo e aí, baseado nesse arquivo, ele vai conseguir fazer o teste dele. E ele não precisa gerar esse arquivo o tempo todo.

**[02:49]** Então, esse aí é um ponto importante para a gente trabalhar. Ou até mesmo os próprios arquivos de vídeo, de sample e etc, podem ser gerados somente on demand. Mas, como é um arquivo de 250 KB e etc, um arquivo pequeno, eu acho que não tem problema desses caras estarem comitados ali no ambiente. Mas o arquivo de 2 GB, sem dúvidas, a gente tem que pensar ali no caso de como resolver esse tipo de coisa. Então, esse aí é um ponto importante para a gente. Deixa ele pensar como é que ele vai fazer, porque eu poderia aqui, nesse momento, também pegar e fazer um drop de um vídeo ali numa pasta e tudo mais, mas eu só estou querendo brincar aqui com as Possibilidades aqui com a IA para a gente. Eu poderia pegar esses arquivos colocados dessa forma e beleza, mas não, vamos ver como é que ela se sai aqui nesses aspectos aqui também.

**[03:39]** Deixa ela pensar bem como que ela pode trabalhar. E aqui ela trouxe as perguntas para mim. Primeiro, thumbnail, o que significa incluindo thumbnail? É o Placeholder Bundle JPEG, né? É basicamente o que ela vai precisar de um thumbnail. Apenas a referência, é isso mesmo. Eu não quero um thumbnail de exemplo. Agora eu quero ver como é que ela vai fazer o script de 2 GB, tá? Esse script de 2 GB, eu utilizaria um Data Duplicator e não criaria o vídeo em si, tá? Mas vamos ver como é que o nosso querido Claudio vai trabalhar. Aqui, um script avulso de geração de arquivos de 2 GB, oversize -video .mp4, fora do controle de versão, deve ser de que tipo? Um shell script DD sparse, onde eu tenho generation, oversize e fixture, usando o DD com o SIC para criar um arquivo esparso de 0 bytes em disco, tamanho reportado, ou um TypeScript que segue essa mesma convenção.

**[04:43]** Para criar um arquivo esparso. Bom, rapidinho, somente para você não ficar perdido, eu não sei se você já tem, já usou ou já trabalhou alguma coisa com o DD, tá? Mas, basicamente, DD significa, eu acredito que é Data Duplicator. É um comando que, basicamente, você consegue pegar um dado de uma origem e um dado de um destino, tá? E aí você consegue contar, inclusive, né? Contar... ou dar um seek nesse caso, para ver em qual posição que aquela informação está. Eu vou dar um exemplo rápido e simples aqui para vocês, que é o seguinte, se eu chegar aqui e dar um ls -la aqui, se você olhar aqui, eu tenho o tamanho dos meus arquivos, está vendo?

**[05:35]** Isso aqui é o apparent size, ou seja, o tamanho aparente do meu arquivo. Se eu der um do aqui na frente, tá? Aqui para mim. Sei lá, vou dar um do no meu package.json aqui para mim. Ele vai trazer um tamanho. Se eu colocar, dar um ls aqui nesse cara, menos la, né? Deixa eu colocar aqui, menos la. Ele vai trazer esse cara aqui para mim também. Então, o que eu estou querendo dizer com isso? Estou dizendo o seguinte, opa, os números não estão batendo. Ah, é do menos h, né? Menos H. Aqui, ó. 416 KB. E se eu der um ls -l, ele vai trazer um fluxo de ls -la, né?

**[06:25]** Ele vai ter que trazer também pra mim esse cara aqui parecido também pra mim em relação a tamanho. O que que, no final das contas, galera, isso aqui significa ali pra mim? Então, olha que legal. Aqui a gente parece que tem algo invertido. Por quê? Quando eu dou um ls aqui... Basicamente, ele conta byte a byte do tamanho do meu arquivo. Quando eu dou um do aqui, ele vê o quanto que ele está alocando em file system nos blocos meus. E aqui, nesse caso, ele deve estar fazendo algum arredondamento de bloco, por isso que os dados, os números, não vão bater um ls com um do, no final das contas. Porque file system... é diferente de contar byte a byte.

**[07:12]** No file system, ele vai contar por blocos. Mas a grande questão aqui é que quando eu uso um DD, eu consigo fazer um DD trabalhando com zero, um /dev/null e /dev/zero. O que isso significa? Ele vai pegar como se fosse um monte de zeros e gerar um arquivo de tamanho aparente de 2 GB, porém ele não vai ocupar nada em disco para mim. Ou seja, eu não vou gastar espaço em disco, tamanho de arquivo em disco. Ou seja, eu vou gerar um arquivo fake que não vai ocupar em disco, mas quando eu for olhar no header dele, ele vai constar para mim ali 2 GB. Então isso aí vai me ajudar bastante porque eu não vou precisar colocar em controle de versão. Então é uma boa, tá? A única coisa que a gente tem que tomar cuidado aí nesse caso é que quando ele for fazer o upload de verdade, apesar de que ele não vai ter o arquivo alocado em disco, ele vai ter que fazer a transferência do arquivo, para bater o metadado e ele ver o tamanho.

**[08:12]** E esses dados, ele vai ter que ser transferidos como stream ali. Então, isso aí a gente só tem que tomar cuidado, mas eu acho que essa ideia funciona bem, trabalhar com o DD aqui nesse caso, porque ele vai conseguir trabalhar. Vai ser alguma coisa meio que DD, if, /dev/null, /dev/zero. Daí para o tamanho, ele tem o input, o output, o count, daí o seek, ele bota lá para o final, mas daí isso aí é detalhe, eu não quero chegar nesse ponto aqui, a nossa intenção aqui não é aprender a desenvolver plataforma de vídeo, é entender um pouco mais sobre Harness. Então eu vou trabalhar aqui nessa pegada, aqui no script de 2 GB, aqui para ele conseguir trabalhar, porque é uma solução, vamos dizer, em tese que pode funcionar.

**[08:59]** Para fazer com que a gente não tenha que ficar comitando esses tipos de coisa, mas é importante ter esses scripts para eles gerarem esses arquivos estáticos que vão nos ajudar. Então, isso aí é interessante para a gente saber ali também como que a gente pode fazer, tá? E enquanto que ele vai fazer isso, inclusive, depois, na hora que ele for fazer isso, eu vou fazer um commit dessa especificação no main. Mas, esse script, esse tipo de coisa, eu vou fazer só no branch da feature 03. Então, aqui, ele trouxe, né? Committed features, gerar um sample. Aqui, ele está gerando um FFmpeg, criando um arquivo da duração.

**[09:50]** Um unsupported, ele vai gerar um bad code. E o .gitignore, no oversized vídeo. E o committed placeholder, e aqui o generate oversize aqui pra gente, que é um script, ele vai criar um arquivo esparso, usando o dd e seek, if /dev/null, off o output, bs igual a 1, count, dando um seek de ali um byte em cima de 2 gigas, aí ele vai trabalhar, então ele vai criar e vai fazer beleza aqui pra mim, beleza, eu vou fazer o seguinte, eu vou dar um enter aqui, E vou pedir para ele fazer essa implementação. Então, galera, não sei se vocês percebem, mas, assim, você tem que entender, de forma geral, de desenvolvimento.

**[10:41]** Você tem que ter alguma base. Dependendo do tipo de software que você vai desenvolver. Se você nunca trabalhou com vídeo, ou se você nunca trabalhou com esse tipo de domínio, não vai ser a IA que vai fazer a mágica. Ou ela pode até fazer, mas o problema é quando você não tem ideia do que ela está fazendo. Então, esses tipos de coisa têm que ajudar a gente a entender o quanto que, em alguns momentos, antes de eu desenvolver uma feature, antes de analisar uma coisa, eu tenho que ter base. Por isso que simplesmente sair gerando a Task Writer, Implementer e etc., pode funcionar muitas vezes dependendo do tipo de feature. Você vai gerar um bando de CRUD ali, nossa, isso aí vai ser fácil. O grande ponto ali mesmo é quando você tem esse tipo de desafio.

**[11:28]** Então, se isso não está documentado, se isso não está claro, isso aí pode gerar uma consequência bem grande ali para o projeto. Então, é basicamente isso. Então, aqui ele fez as fixtures estáticas, versionadas, que até se passa features, combinei o versionado, script avulso, generate oversize feature, aqui para mim gera sob demanda e etc. Para materializar, eu rodo o script aqui para a gente. E ele não vai guardar nada no disco. Então, eu vou colocar, rode o script oversize aqui para mim. Vou pedir para ele executar. E vamos lá, ó. O script detectou o arquivo que já existia, ele já tinha rodado, né?

**[12:23]** E ele colocou onde mesmo? Ele colocou em back-end, né? App, back-end, scripts, generate, aqui, oversize, aqui foi o script que ele criou, e os testes, pictures, e aqui o oversize-video.mp4, tá? Então, esse cara aqui que é o interessante de a gente tentar... Entender. Quer ver? Vamos olhar aqui, principalmente pela curiosidade. Se eu colocar um do menos H, do menos H, apps, back-end, fixtures. Opa, tá difícil. Fixtures, testes, fixtures, oversize, vídeo.mp4.

**[13:14]** Olha só, tá zero bytes em disco. Mas se eu der um ls menos... Olha só o tamanho do vídeo que ele tá trazendo aqui pra mim, né? Se colocar o "-lh", dá pra gente ver, ó. Tamanho de 2 GB aqui pra mim no vídeo. Então, isso aqui, galera, é interessante pra gente ver, porque a gente pode rodar esse tipo de script pra gente conseguir trabalhar. Então, vamos pro que importa agora aqui pra gente, tá? Primeira coisa que eu vou fazer, eu vou dar um commit. Somente nas minhas documentações aqui para mim. Para que eu tenha a feature 3 colocada.

**[14:01]** E estou dando um commit direto no main. Eu não vou gerar por request aqui. Espero que você esteja entendendo o meu objetivo aqui. Não quero gerar commit... Deixa eu colocar aqui no... Somente no docs. Ele estava querendo adicionar os outros caras ainda. Os outros caras eu vou adicionar no outro branch. que eu vou criar, tá? Então, isso aí é um ponto importante. Será que ele já comitou? Não é possível. Deixa eu olhar aqui. Barra docs. Cara, não tá comitado, tá? Cara, eu acho que já tá comitado. E o apps backend features não. Beleza.

**[14:47]** Ótimo. Então, o que eu vou fazer agora? Eu vou dar um git checkout -b. Eu vou dar um git checkout -b. Eu vou colocar aqui, ó, feature 03 aqui pra mim. E agora eu vou dar um commit aqui para mim, para ele fazer o commit desse restante das coisas aqui para mim. Outra coisa aqui que está me incomodando... Será que ele comitou os testes? Cara, ele comitou os testes e a fixture para mim lá no main naquela primeira vez. Mas beleza, eu vou fechar o olho aqui, tá, galera? Uma coisa que está me incomodando é o gitignore. no Playwright CLI, tá?

**[15:40]** Maravilha, então ele tá adicionando e tem mais uma coisa aqui que pra mim é importante agora, tá? Que é o Cloud MD. Vou colocar adicione de forma curta no cloud.md. Vou colocar agents.md pra ele não ficar procurando link simbólico. Agents.md. O script de geração de vídeo oversized. Oversized. Por quê? Porque eu quero agora que o meu agente, na hora que ele for fazer os testes, ele também saiba que esse script existe, né? Então, isso aí, pra mim, é importante ele colocar.

**[16:30]** Então, vamos ver onde que ele adicionou. Pras testes, né? Então, ele colocou aqui, 2 gigas. Aqui, ó. 2 gigas, upload fixtures. Tá, gitignore, generate on demand, barra. Generate Oversize a fixtures.sh. Beleza. Então, a minha A, ela já sabe agora que eu consigo ter essa informação aqui, caso ele precise trabalhar. Então, isso aqui eu já estou feliz de estar colocado. Eu vou comitar essa minha alteração aqui no cloud.md. Não estou passando por PR, tá, galera? Estou botando aqui e nem preciso PR, né? Porque eu estou em um outro branch agora aqui para mim. Beleza? Agora, o que eu vou fazer no próximo vídeo?

**[17:17]** A gente vai iniciar o processo de desenvolvimento e a gente vai ver como é que o agente vai se portando, tá? Porque é aquela história. Não tem milagre, galera. Não tem milagre. Simplesmente, o que a gente vai fazer é o passo a passo. Mas perceba, tudo que a gente está fazendo e a gente está, vamos dizer, gastando esse tempo agora, é pra quê? É exatamente pra que quando a IA for desenvolver, ela não fique perdida. Isso é harness, tá? Ou seja... é o que eu preciso fornecer para ajudá-la ali. E se estiver faltando algo, a gente vai perceber se ela cometer erro, a gente vai entender qual que é esse erro e daí a gente vai trabalhando daqui para frente. Então, até o próximo vídeo.

---

← [Assets estáticos e problemas relacionados no contrato](../m10-nova-feature-desafio-inicial/fc09-m10-a02-assets-estaticos-e-problemas-relacionados-no.md) · [Implementando feature de upload](../m10-nova-feature-desafio-inicial/fc09-m10-a04-implementando-feature-de-upload.md) →
