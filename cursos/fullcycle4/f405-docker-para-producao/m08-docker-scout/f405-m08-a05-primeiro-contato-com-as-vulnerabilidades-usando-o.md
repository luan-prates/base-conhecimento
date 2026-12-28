---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Docker Scout"
aula: 5
titulo: "Primeiro contato com as vulnerabilidades usando o Docker Desktop"
duracao: "04:25"
status: transcrita
conteudo_id: 16704
video_id: "a36b27f4-c8e6-46af-8779-ab4ecf30e49f"
temas: []
---

# Primeiro contato com as vulnerabilidades usando o Docker Desktop

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Docker Scout](f405-m08-docker-scout.md)

← [Como o scanner de vulnerabilidades funciona](../m08-docker-scout/f405-m08-a04-como-o-scanner-de-vulnerabilidades-funciona.md) · [O que é CVE e CWE](../m08-docker-scout/f405-m08-a06-o-que-e-cve-e-cwe.md) →

## Transcrição

**[00:01]** Nesta aula, nós vamos ter o primeiro contato com a análise de vulnerabilidades. Aqui nós vamos entender o relatório que vai ser dado e depois nós vamos entender mais detalhes das informações que o Docker Scout vai mostrar. Eu vou utilizar o Docker Desktop, como ele tem uma interface gráfica, vai ficar fácil para poder analisar qualquer imagem. Então, selecionado essa parte aqui do Docker Scout, como uma aba, podemos selecionar qualquer imagem que está presente na nossa máquina. Vamos pegar primeiramente o Alpine. E aqui, em Analisar Imagem, ele já mostra uma série de números referente ao que foi analisado. Nós vamos entender isso depois, mas vamos clicar aqui em View Packages and CVE, ou CVE. Aqui temos um panorama geral das camadas da imagem e certas vulnerabilidades.

**[01:15]** O DockerScout mostrou duas vulnerabilidades encontradas, que são essas CVIs mais uma série de números. Nós vamos aprender sobre isso na aula seguinte. E também mostrou sobre a severidade dessa falha. pontuando-a como baixa. Esse L em amarelo, esse tom de amarelo que está aqui, significa low. Então significa que ela é baixa. Além disso, ele consegue identificar todas as dependências e pacotes. Aqui nós só temos alpine. Então ele não vai pegar mais nada além do que o que foi instalado como apk. Eu acredito que, reduzindo um pouco aqui a minha tela, nós conseguimos ter uma visualização melhor dos componentes. Então, sempre coisas instaladas aqui com o próprio APK. Isso aqui é o S-Bone da imagem. Vamos voltar para a tela inicial. Eu vou selecionar o NestJS versão 01, a imagem mais antiga que nós tínhamos gerado aqui no curso.

**[02:26]** Na verdade, eu tinha até já executado-a. Mas podemos pegar, isso aqui já está analisado, ele faz um cache do que já foi analisado. A imagem é baseada no Debian. Vamos dar uma olhada no que ele identificou. São 25 vulnerabilidades, temos até a paginação para poder ver todas. Três de nível alto. 9 de nível médio e 13 de nível baixo também identificou 451 pacotes aí aqui nós já temos um cenário bem diferente porque ele vai mostrar pacotes de NPM. Não significa que esse crossSpawn aqui seja algo do próprio NodeModules. Pode ser algo do próprio Node.js também que acaba sendo rastreado. Então, aqui nós teríamos um pouco mais de trabalho para poder resolver essas vulnerabilidades. Ele até identificou que essa imagem está relacionada com a imagem nestjs-latest. Eu acredito até que elas sejam o mesmo dockerfile. Então, nós temos que entender o que são esses CVEs, como que eles são registrados, de onde que eles vêm, E como funciona essa parte aqui de criticidade, de severidade das falhas. Vai ser exatamente isso que nós vamos ver na aula seguinte. Eu fiz essa aula justamente para que a gente tenha esse primeiro contexto e entenda esse relatório de vulnerabilidades que o Docker Scout mostra.

---

← [Como o scanner de vulnerabilidades funciona](../m08-docker-scout/f405-m08-a04-como-o-scanner-de-vulnerabilidades-funciona.md) · [O que é CVE e CWE](../m08-docker-scout/f405-m08-a06-o-que-e-cve-e-cwe.md) →
