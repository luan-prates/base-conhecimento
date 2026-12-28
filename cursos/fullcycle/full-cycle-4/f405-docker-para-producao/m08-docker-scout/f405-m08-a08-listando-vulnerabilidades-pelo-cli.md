---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Docker Scout"
aula: 8
titulo: "Listando vulnerabilidades pelo CLI"
duracao: "13:06"
status: transcrita
conteudo_id: 16707
video_id: "d8cce5a1-f060-4a90-b77b-8e65f8715684"
temas: []
---

# Listando vulnerabilidades pelo CLI

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Docker Scout](f405-m08-docker-scout.md)

← [O que é CVSS e EPSS](../m08-docker-scout/f405-m08-a07-o-que-e-cvss-e-epss.md) · [Listando vulnerabilidades pelo CLI de forma resumida](../m08-docker-scout/f405-m08-a09-listando-vulnerabilidades-pelo-cli-de-forma.md) →

## Transcrição

**[00:01]** Nesta aula, nós vamos fazer análise de vulnerabilidades com o Docker Scout usando o Command Line. Diferente do Docker Desktop, é possível, através do Command Line, exportar as informações de vulnerabilidades para vários formatos diferentes, podendo integrar essas informações com outras ferramentas para ajudar com que o nosso ambiente seja mais seguro. Eu peguei uma imagem bem antiga de um Node.js, até mesmo com o framework Nest, para que a gente possa ter ainda mais vulnerabilidades. Inclusive, essa imagem tem uma vulnerabilidade crítica, que é essa que está aqui em 1. Eu já tinha feito anteriormente, antes da aula, até mesmo tem uma etapa que é copiada, que é a NodeModules, e essa vulnerabilidade tem a severidade de 9.1, Mas ela tem uma chance baixa de ser explorada, mas ela fica ali 50% acima de outras. Nós já conversamos sobre isso. Então não seria uma prioridade, mas obviamente podemos fazer a correção dela.

**[01:13]** Isso aqui que o DockerScout fez foi o que é feito via terminal, e aí ele pega essas informações e joga aqui para a interface. Para gerar um relatório de vulnerabilidade com o DockerScout no CLI, é necessário rodar o comando docker-scout cv is mais a imagem a ser analisada. É necessário e ele construa essas três informações aqui que são o sbon e o provenance que nós já vimos no capítulo anterior e o vex que é um padrão que significa Vulnerability, Sprayability, Exchange isso significa que ele vai gerar um documento para comunicar essa vulnerabilidade, não apenas dizer que tem essa CVE em questão. Não, ele vai declará-la, falar qual é a versão do software afetada, qual é o status, se está afetando ou não o software, se já está mitigado. Às vezes, essa vulnerabilidade nem tem uma correção ainda e podemos ter essas informações em relação ao status, na justificativa como essa vulnerabilidade foi encontrada, mas não afeta o software. Depois de estabelecidas essas três informações, vai ser exportada para um desses formatos que estão aqui, que são os suportados pelo Docker Scout. Com o packages, que é o padrão, ele vai retornar no formato de terminal. É bem bonito, é bem humanizado, que você consegue ler facilmente. Pode ser até exportado para um texto. Com o spdx, que é o formato ligado ao sbon, teremos aquele formato oficial. Com a listagem das vulnerabilidades,

**[03:15]** em relação aos componentes, então ele vai dizer quais os componentes estão presentes nessa imagem, qual as bondela, e quais estão com vulnerabilidade. Serve como um report, ele não mostra muitos detalhes, ele só fala que componente, a biblioteca, está com a vulnerabilidade. Já o sarif, é o formato que mais vai dar detalhes sobre as vulnerabilidades. Sarif significa Static Analysis Result Interchange Format. Ele vai dar tudo o que é necessário saber sobre aquela vulnerabilidade que é encontrada. Vai pegar os detalhes do VEX e outras informações. Isso é muito legal por permitir integração com outras ferramentas, como o DSAST, análise estática de código. Essas ferramentas vão acabar trabalhando com esse formato. Você pode exportar e gerenciar melhor ainda as vulnerabilidades encontradas.

**[04:16]** Podemos exportar para Markdown, um formato visual que você pode até colocar no browser. Tem umas setinhas para poder navegar entre os CVs, mas não tem muitos detalhes. O Sbone vai ser apenas um JSON mais simplificado em relação ao SPDX. E o GitLab, que vai permitir ter um formato com integração com o GitLab. O projeto que estou analisando nesta aula está na pasta scout-nestjs-project-insecure. Na verdade, apenas copiei o bake do otimizar-instruções e também o dockerfile. Na verdade, eu até tirei o curl que tinha, porque ele não iria fazer efeito. Na verdade, eu teria que copiar esse curl novamente, mas exatamente este projeto. Vamos brincar no terminal?

**[05:12]** Eu vou rodar o comando docker scout cvs help. E aqui nós teremos algumas dicas de como mostrar essas vulnerabilidades, de como fazer exportes. Mas eu quero mostrar as flags, as opções. Nós temos muitas opções em termos de escolher os formatos que eu disse anteriormente. de incluir o IPSS, que é o score e o percentual em relação à chance dessa vulnerabilidade ser explorada. Podemos adicionar também a localização dos pacotes, fazer filtragem de CVIs e várias outras opções. Nós vamos nos concentrar no que é fundamental que você saiba para que depois você explore mais opções.

**[06:03]** Vamos rodar o docker-scout-cvi, passando a imagem nestjs, que é aquela que eu analisei anteriormente. Ao dar o Enter, ele vai mostrar aquelas três informações base que precisam ser analisadas. Na verdade ele retornou rápido, que eu já tinha executado antes, então ele está aproveitando o cache uma vez que a imagem não mudou. Ele identificou 555 pacotes no sbon e 34 vulnerabilidades. Aqui em cima ele mostra o cenário geral da imagem, qual é o digrest e a plataforma, mais aquele diagrama das vulnerabilidades. Críticas, alta, média e baixa. Aqui ele vai mostrando cada vulnerabilidade. Aquela crítica do SHA-JS está sendo mostrada com a sua devida CVI. Um link para ver mais detalhes dela lá no Docker Scout.

**[07:15]** Qual é a versão afetada, qual é a versão corrigida e o CVSS. Se eu passar esse mesmo comando com a opção "--CVSS", ele vai acrescentar as probabilidades. E tem mais duas opções para poder mudar como que ele vai mostrar ali o percentual. Pronto. Agora ele já vai acrescentar as duas informações. Esse formato que estamos vendo é o packages. Se você quiser guardar isso em algum arquivo, basta colocar, dependendo do sistema operacional, um operador para que você consiga mandar isso para qualquer arquivo que você queira. Vamos adicionar mais opções. Nesse comando é possível adicionar a opção "-location", para ver aonde está exatamente o componente afetado, como no caso da NodeModules, que é uma pasta muito grande. Então isso aqui é legal. E é possível também até adicionar "--multistage", para que ele mostre também as vulnerabilidades das outras etapas que não são somente a final, que é a imagem gerada pelo docker build. Aqui nós já vemos o caminho. Na verdade, ele não mostra exatamente o arquivo em si. Mas lembra que nós dissemos que ele vai fazer uma análise de metadados? Ele está analisando o package.json. Ele está mostrando que nós podemos encontrar essa informação vendenciado por.

**[09:07]** Eu acredito que não tenha mudado as vulnerabilidades, pelo tanto de vulnerabilidades, porque antes eram 34, se eu não me engano, e não mudou ter acrescentado isso aqui. Mas é interessante se eu quiser ter um panorama geral. Vou aguardar. Novamente, não mudou nada, a mesma coisa. Mas vamos para os outros formatos. Nós podemos passar o ''--format markdown'', e se eu quiser já fazer o output dessa forma eu posso, .md, ou posso passar a opção ''--output'', também tanto faz. Vamos fazer exatamente dessa forma.

**[10:01]** Dependendo do formato, nem todas as opções vão estar presentes no resultado final. Ele acaba descartando. Vai ser o caso do Markdown. Markdown, como eu já havia dito, não temos muitos detalhes. É legal ver as vulnerabilidades. Mas não temos aqui detalhes, o location não tem influência, só tem a vulnerabilidade em si, um pouco da descrição dela. Mas já é interessante. É um formato que pode ser usado em muitas ocasiões. Mas eu quero mostrar primeiramente o SPDX. Nós podemos gerar o S-Bond já com essas vulnerabilidades.

**[10:56]** Ele vai gerar exatamente o que nós já vimos no capítulo anterior, mas ele vai acrescentando as CVEs nos pacotes. Pronto. Vamos dar uma olhada no arquivo. Então, temos aqui o spdx, mais a sua devida versão, e aqui começa os pacotes. Então, o pacote que tem vulnerabilidade, é só pesquisar pela cvi, tem um link apontando para o docker scout. Então, isso aqui é legal, porque você já gera o sbone com essas vulnerabilidades, mas nós podemos usar o sarf. Como eu havia falado, vai ser o que mais vai ter detalhes.

**[11:54]** Vamos ver aqui o retorno que ele vai mostrar. Ele pega aqui o Westbourne. Eu coloquei errado. Poderia até ver o próprio arquivo. Mas vamos exportar novamente. E ver que ele é bem diferente do SPDX. Então ele é focado nas vulnerabilidades, teremos a identificação dela, várias informações, como a versão afetada, se é baixa, se é crítica, se é alta. Temos o CVSS.

**[12:45]** Esse formato de informações que é o VEX que ele está utilizando para poder fazer esse report. Eu posso pegar esse relatório e integrar com outras ferramentas. Nós podemos gerar múltiplos documentos ao mesmo tempo para várias situações, várias ocasiões distintas.

---

← [O que é CVSS e EPSS](../m08-docker-scout/f405-m08-a07-o-que-e-cvss-e-epss.md) · [Listando vulnerabilidades pelo CLI de forma resumida](../m08-docker-scout/f405-m08-a09-listando-vulnerabilidades-pelo-cli-de-forma.md) →
