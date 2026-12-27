---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Nova feature - desafio inicial"
aula: 5
titulo: "Validando imlpementação"
duracao: "04:37"
status: transcrita
conteudo_id: 17993
video_id: "3293f541-e2da-4c60-8e9f-5d8c4a381bbd"
temas: []
---

# Validando imlpementação

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Nova feature - desafio inicial](fc09-m10-nova-feature-desafio-inicial.md)

← [Implementando feature de upload](../m10-nova-feature-desafio-inicial/fc09-m10-a04-implementando-feature-de-upload.md) · [Executando simplify](../m10-nova-feature-desafio-inicial/fc09-m10-a06-executando-simplify.md) →

## Resumo da plataforma

### Contrato como critério de verdade
A validação de uma entrega parcial começa pelo contrato, não pela interface. Retomando o cenário de upload já estabelecido, o comportamento correto nesta etapa não é concluir todo o processamento, mas permanecer em `validando` conforme definido anteriormente. Isso evita interpretar como falha algo que, na verdade, é o resultado esperado para um recorte incompleto da feature. Quando a implementação corresponde ao escopo combinado, o contrato vale mais do que a expectativa intuitiva de “ver tudo pronto”.

### Validação em ambiente publicado
Validar em ambiente publicado significa conferir a entrega no sistema em execução, usando a URL real exposta pelo processo. O fluxo operacional é direto: identificar a porta da web, abrir a tela de login, autenticar com um usuário válido e acessar a área de upload em `/app`. Esse tipo de validação importa porque confirma integração real entre front-end e back-end, em vez de apenas sugerir que o código parece correto localmente. A evidência aqui é comportamental: o sistema aceita a navegação, autentica e permite iniciar o upload.

### Upload manual como prova funcional
O teste manual do upload serve para verificar se a feature entregue realmente aceita um arquivo e registra o estado correspondente. Ao arrastar um arquivo para a interface, o ponto principal não é observar um fluxo completo de mídia, mas confirmar que o item entra no sistema e passa a exibir `validando`. Se o contrato desta etapa prevê permanência nesse estado, então esse resultado é sucesso parcial, não pendência acidental. A leitura correta da entrega depende de comparar o que apareceu na tela com o que foi prometido no escopo.

### Evidência visual não substitui persistência
Elementos visuais, como thumbnail aparecendo ou desaparecendo após atualizar a página, são sinais úteis, mas não encerram a validação. A interface pode refletir estados transitórios, cache, comportamento incompleto ou integração ainda parcial com etapas futuras. Por isso, a confirmação mais forte vem da persistência real dos artefatos gerados. Em uma feature de upload, ver algo na tela é indício; encontrar os arquivos corretos no disco é evidência operacional.

### Inspeção manual da pasta `uploads`
A pasta `uploads` funciona como prova concreta de que o sistema persistiu os artefatos esperados. A inspeção manual deve procurar pelo menos dois resultados: o arquivo de vídeo enviado, como o `.mkv`, e o thumbnail correspondente ao upload realizado. Também pode existir um thumbnail de teste produzido por automações anteriores, como o evaluator, então a leitura precisa distinguir artefatos do teste atual de resíduos de validações anteriores. O objetivo não é apenas “ver arquivos”, mas relacionar cada arquivo ao comportamento observado na interface.

### Artefatos persistidos e interpretação correta
Artefatos persistidos são os resultados materiais da execução da feature: arquivos gravados, thumbnails gerados e demais saídas que permanecem após a interação do usuário. Eles importam porque sobrevivem à atualização da página e permitem validar que houve efeito real no sistema. Quando o upload aparece como `validando` e os arquivos correspondentes existem em `uploads`, há coerência entre estado visual e persistência. Essa combinação sustenta a conclusão de que a entrega aderiu ao escopo parcial implementado.

### PR como pacote de validação
A pull request não serve apenas para juntar commits; ela consolida as evidências da entrega. Uma PR bem formada reúne critérios de aceitação, processo de implementação, artefatos utilizados e histórico de commits, permitindo revisar não só o código, mas também a justificativa da solução. Isso transforma a PR em um pacote de validação rastreável, útil para revisão humana final antes do merge. O merge deixa de ser um ato de confiança cega e passa a ser uma decisão baseada em evidências.

### Revisão humana final e fechamento da entrega
Mesmo com automação, ambiente funcional e PR pronta, a validação final continua sendo uma decisão humana. O ponto central é verificar se o comportamento observado corresponde exatamente ao recorte prometido: upload funcionando, status em `validando` e arquivos persistidos em disco. Se essas evidências batem com o contrato, a entrega pode ser considerada correta para esta fase e a branch pode ser encerrada após o merge. Revisar assim evita cobrar da implementação atual responsabilidades que pertencem a features futuras.

## Transcrição

**[00:01]** Bom pessoal, ele criou ali a nossa feature, né? E eu não vi como é que a coisa ficou, então tô vendo aqui agora junto com vocês, ele criou inclusive a PR, tá? E eu vou colocar aqui, me passe a URL do ambiente. E vamos ver em qual porta ele colocou, somente pra eu lembrar e tudo mais. Vamos ver agora aqui, ele tá falando que tá rodando na porta 40. 38 e etc, meu ambiente já foi encerrado, na realidade ele já foi encerrado, vamos aguardar, e pronto, ele trouxe aqui para mim, então a web está acessando aqui, o login está aqui, e o login após, após o login vai cair no barra app, e o back-end está trabalhando aqui nessa porta, então eu vou já mandar ele cair aqui para mim no login, vamos lá, vou colocar ali admin, arroba, arroba, admin.com, admin.

**[01:06]** Ele fez o login e está aqui a parte para eu fazer os meus uploads ali de forma geral. Então, eu quero fazer, na realidade, um teste aqui para a gente brincar com os nossos uploads e etc. Então, nesse momento, o que eu vou fazer? Eu vou arrastar um arquivo aqui dentro. que é um dos arquivos que eu estou usando, inclusive, aqui no sistema. E aqui, ele deu aqui, validando, organizando aqui documentações e etc. aqui para mim. E aparentemente, ele fez o upload aqui do arquivo para mim. Deixa eu atualizar agora aqui. Ele está aqui nesse processo aqui, validando, aqui nesse caso para mim. E antes ele tinha, inclusive, aparecido o thumbnail, e aqui ele não está aparecendo mais o thumbnail para mim.

**[02:04]** E agora, o que acontece é o seguinte. Agora, provavelmente ele vai ficar nesse validando, porque aqui era apenas o upload do vídeo, a infraestrutura para o upload. O restante das coisas, provavelmente a parte de transcrição e todas essas coisas, vão entrar em outras features aqui. Vamos olhar aqui, inclusive, a nossa documentação. Vou colocar validando aqui. Ele espera que realmente o status fique como validando. O tempo inteiro ele fala, porque provavelmente essa feature vai se grudar com outras features aqui. Então, em tese, a gente está ok com isso aqui. Uma outra coisa que a gente não pode também esquecer é em relação a o que ele pode ter aprendido durante um processo e outro e coisas desse tipo.

**[02:58]** E eu mudei para cá e ele criou aqui essa pasta 'uploads' e se eu olhar aqui, dentro de 'uploads' deve ter um thumbnail aqui de teste dele, provavelmente que ele criou na hora do evaluator, né? Não tem um arquivo aqui dentro, obviamente, porque o arquivo ele tá esquipado e é aquele arquivo de vídeo, então ele trouxe aqui esse thumbnail, mas aqui que é o ponto importante, né? Onde eu tenho o thumbnail do vídeo que eu subi. Ah, e tá aqui, ó. Aqui o thumbnail do vídeo que eu subi, e aqui tá o vídeo... que eu subi, .mkv, que foi com essa extensão. Então, aparentemente, galera, eu estou confiando que tudo isso está ok ali para mim, mas eu já tenho a minha pull request pronta.

**[03:50]** Então, ele gerou aqui para mim, se eu quiser acessar a pull request, aqui no GitHub, onde ele mostrou quais foram os critérios de aceitação. Qual foi o processo de implementação. Quais foram os artefatos utilizados. E aqui foram todos os commits que foram realizados aqui para mim. E eu posso ali, no caso, fazer o merge do meu pull request. Eu vou fazer o merge do meu pull request. E vou dar um delete branch. A gente vai entrar em outros aspectos daqui a pouquinho, já inclusive. Mas a gente fala disso no próximo vídeo. Beleza? Então, vamos nessa.

---

← [Implementando feature de upload](../m10-nova-feature-desafio-inicial/fc09-m10-a04-implementando-feature-de-upload.md) · [Executando simplify](../m10-nova-feature-desafio-inicial/fc09-m10-a06-executando-simplify.md) →
