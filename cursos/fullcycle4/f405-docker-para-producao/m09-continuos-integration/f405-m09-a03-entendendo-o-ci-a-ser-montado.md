---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Continuos Integration"
aula: 3
titulo: "Entendendo o CI a ser montado"
duracao: "07:08"
status: transcrita
conteudo_id: 16849
video_id: "7a163754-8085-446c-b8a5-670303b8cf53"
temas: []
---

# Entendendo o CI a ser montado

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Continuos Integration](f405-m09-continuos-integration.md)

← [Sobre o Github Actions](../m09-continuos-integration/f405-m09-a02-sobre-o-github-actions.md) · [Primeira definição do Github Actions](../m09-continuos-integration/f405-m09-a04-primeira-definicao-do-github-actions.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos falar sobre a implementação da esteira de integração contínua. Eu quero que você entenda os fundamentos, porque como eu falei na última aula, Mais do que entender a técnica que será implementada, eu quero que você entenda os conceitos, os fundamentos, porque aí você vai poder fazer a sua esteira de integração contínua no GitHub Actions ou em outro lugar, conforme for do seu desejo ou atendendo às necessidades do negócio. Quando nós estamos falando de uma esteira, é justamente porque terá várias etapas que terão que ser executadas para que gere exatamente a release, que será a nova versão do software que será publicada em produção.

**[00:51]** Mais abaixo temos as etapas que iremos implementar juntos da esteira da integração contínua. Então, são várias etapas. Significa que cada um desses pontos será algo que vai equivaler ao descrito no arquivo YAML que iremos montar. Na verdade, teremos mais algumas. Mas aqui é a visão de alto nível. Quero que você entenda esses fundamentos, porque aqui estamos utilizando todos os conceitos que vimos aqui no curso, que estudamos juntos. Entendendo esses conceitos, você vai montar a sua esteira conforme seja necessário, porque cada aplicação vai ser de um jeito, vai ter uma necessidade. A ideia é justamente criar uma versão de imagem para rodar testes, avaliar se está tudo ok. Qualquer uma das etapas, se falhar, vai ter que ser verificado o que aconteceu, voltar lá para o desenvolvimento e subir um novo commit para rodar todas as etapas novamente. Então, tem essa imagem prévia do CI, rodou os testes, fez a análise de vulnerabilidades. Então, teremos o build da imagem final e o push para o registro.

**[02:21]** Então, começaremos criando esse build for CI, que é justamente usando aquela ideia do multi-stage build. Podemos ter, entre as etapas iniciais, ou etapa inicial, um stage CI que vai gerar uma prévia dessa aplicação com ferramentas de desenvolvimento, ferramentas de teste, para que nós possamos rodar uma bateria de testes. Deu certo. partiremos para subir os containers para que nós possamos testar essa aplicação. Então, teremos um compose.ci.yaml. Essa aplicação pode ter banco de dados, ferramenta de mensageria, qualquer coisa que seja, subiremos todos os containers para, sim, rodar essa bateria de testes.

**[03:15]** Aqui nós iremos simular, eu não quero focar em testes, porque não é um curso de testes e também nem de integração contínua, mas podemos rodar todos os testes pertinentes a essa aplicação. Logo em seguida, iremos fazer um build para análises. Como assim um build para análises? Aqui faremos um build no stage final, já para que possamos fazer a análise das CVEs. Esse build aqui não terá as born, aquele provenance max, mode max, que nós já vimos. Por quê? Se eu fizer o build com essas duas opções, O armazenamento do docker engine não vai suportar ter a imagem armazenada com esses dois e vai dar erro. Então, nós geraremos a imagem final sem label, sem nada disso, mais clean possível, somente com o básico para que possamos fazer análise das CVs. Aqui, rodaremos o Docker Scout colocando critérios para as vulnerabilidades críticas e altas, permitindo que vulnerabilidades médias e baixas estejam presentes na imagem, porque isso é muito comum. Depois teremos um relatório para poder fazer a gestão disso e ver quais vulnerabilidades estão presentes para poder fazer a solução. Se caso encontrar vulnerabilidades críticas ou altas, quebra a esteira. Teremos que resolvê-las. Se não encontrou essas vulnerabilidades, geraremos um relatório Sarif, que vimos lá no capítulo Docker Scout,

**[05:11]** subindo esse relatório no próprio GitHub, porque aí podemos ver todas as vulnerabilidades diretamente no próprio repositório e fazer a gestão disso. Eu já aviso que esse recurso aqui é pago, mas eu quero já deixar ciente como uma opção para que você possa fazer a sua gestão. Claro que nós podemos fazer a gestão lá no próprio Docker Scout, online da Docker ou com outras ferramentas, mas o próprio GitHub já faz essa gestão também. É necessário que você tenha uma organização mais um plano pago. Isso aqui pode ser desativado no código que eu vou compartilhar e no momento que você puder testar, se quiser testar, só ativar o código e fazer todo o processo e ver o relatório. Depois de tudo isso, faremos o build final e aí o push para o registry. Usaremos o próprio Docker Hub. Aí podemos pensar assim, poxa, aqui há três builds, isso não vai tornar o meu CI lento? Porque eu tenho um build do CI lá em cima, um build para análise, um build final. Podemos ter mais builds, na verdade. O ponto é que usaremos os recursos do build kit, que já aprendemos, como um mau de cache, permitindo armazenar o cache das etapas, das dependências, para que sucessivos builds executem cada vez mais rápido, porque isso é perfeitamente comum. Então, aqui,

**[06:53]** Uniremos todos os fundamentos aprendidos durante o curso, ganhando não só uma imagem com qualidade, mas gerando uma integração contínua eficiente com o menor tempo possível.

---

← [Sobre o Github Actions](../m09-continuos-integration/f405-m09-a02-sobre-o-github-actions.md) · [Primeira definição do Github Actions](../m09-continuos-integration/f405-m09-a04-primeira-definicao-do-github-actions.md) →
