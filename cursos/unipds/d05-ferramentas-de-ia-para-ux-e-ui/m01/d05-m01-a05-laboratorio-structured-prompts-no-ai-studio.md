---
tipo: aula
curso: "Engenharia de Software em IA Aplicada"
disciplina: "Ferramentas de IA para UX e UI"
modulo: "Módulo 01"
aula: 5
titulo: "LABORATÓRIO: STRUCTURED PROMPTS NO AI STUDIO"
formato: video
duracao: "06:57"
status: transcrita
video_id: "6a01eadd6c429c0dc9da0cab"
temas: []
---

# LABORATÓRIO: STRUCTURED PROMPTS NO AI STUDIO

[Engenharia de Software em IA Aplicada](../../00-curso.md) › [Ferramentas de IA para UX e UI](../d05-ferramentas-de-ia-para-ux-e-ui.md) › [Módulo 01](d05-m01.md)

← [PREPARAÇÃO E SANITIZAÇÃO DE DATASETS](../m01/d05-m01-a04-preparacao-e-sanitizacao-de-datasets.md) · [PROMPT AS CODE & INTEGRAÇÃO](../m01/d05-m01-a06-prompt-as-code-integracao.md) →

## Transcrição

**[00:08]** Olá pessoal, bemvindo à nossa aula, e na última aula nós pegamos os dados da nossa Apple Store ou Google Store e isso antes anos eles tirando todos os dados sensíveis e ruídos que não seriam interessantes para a gestão nosso produto então agora o que a gente vai fazer a gente vai pegar esses dados e vamos transformar eles em tíquetes ou histórias pra melhorar o nosso produto, né? Retroalimentando todo o processo de desenvolvimento do nosso produto, que agora já está em produção. Sempre pesadelo, né? Do ponto de vista ou do Product Johner ou, enfim, do Tecleed, você tem 1 folha imensa de dados, de reviews do do seu produto, e você não sabe por onde começar, como priorizar, ou então como detalhar, ou como até unir, né, então pode ser que tenham problemas parecidos, né? E aí eu posso aglutinar tudo isso num ticket só. Então a gente vai usar aqui ALMA ia pra ajudar a gente nessa tarefa e aumentar a nossa produtividade.

**[01:11]** Nós temos aqui o nosso chat da última aula, né? Mas a gente guardou também o JSON caso seja necessário. E o que que a gente quer fazer aqui? Agora a gente queremos refinar isso, né, e a partir dessa, a partir dessas reclamações, eu quero priorizar e gerar 1 backlog de produto, tá bom? E como a gente faz isso? Claro, como a gente aprendeu as outras aulas usando meu systemprompter. Pra continuar com o mesmo contexto, eu vou usar o mesmo chat, mas de novo, eu poderia criar 1 novo e colocar os dados que a gente refinou e guardou. Então vou vim aqui ó, instruck shoot e vou vir aqui e vou criar 1 novo Tá bom então vou criar 1 novo pode mexer e vou colocar aqui meu System pronto que Então vou pegar aqui meus System prompt e vamos analisar ele juntos. Bom, seguinte, qual que é o papel? Então sempre eu começo com qual que é o papel? O que eu quero?

**[02:09]** Objetivo regra e formato de saída Esse é o básico para a gente ter 1 bom System prompt para a nossa produtividade Então qual que é o papel eu quero que ele atue como 1 tecleed e produt Manager de 1 aplicativo financeiro Qual que é o objetivo? Analisar 1 Array JSON de feedbacks sanitizados de usuários e extrair 1 backlog priorizado de engenharia e design. Regras de classificação, então qualquer regra para cada feedback você deve identificar a categoria né classifique exatamente como bug crítico e o iprovent ou new feature severidade então classifique como alta média ou baixa creches e telas brancas são sempre alta Ação proposta, escreva 1 recomendação técnica ou de design curta e direta para ti resolver problema. E aqui o formato de saída, então já é extremamente 1 Jason, não incluo, não inclua a formatação Markdown, retorne apenas o Array bruto com esta estrutura. E aqui eu tenho 1 estrutura, né? O tíquete, o feedback, categoria, severidade, o resumo, né, e 1 ação proposta. Claro, isso tudo depois a gente pode voltar, né? Então assim, né, 1 ciclo, né, a gente pode pegar isso e refinar como nós vimos nas nossas aulas de refinamento de requisito utilizando e a então tenho aqui o meu System prompt e aqui eu vou pedir para ele usar o mesmo use o Jason da metade para a mais executar e olha só e ele gerou né o nosso

**[03:53]** jeito como a gente pediu eu vou copiar ou pesa text ó e vou vir aqui o e criar e o meu backlog lembrando você pode colocar já no já colocar ele no formato Jason apresentar importar o gira ou para qualquer ferramenta está usando é importante vocês entenderem né as possibilidades que a gente tem com a ferramenta então aqui ele gerou como eu falei né com o Haiti do ticket e categorizou e priorizou é primeiros bancos críticos E0I willi improvement da primeira celebridade alta né tela em branco ao tentar realizar 1 transação via PIX e aqui ele tá falando ao investigar logs de rotas do PIX corrigir exceção não tratada no front end implementar 1 erro balder ou fallback amigável e de novo eu não estou dando o contexto para ele para analisar o backend já pouco ou foi o erro sei lá 1 time out enfim alguma coisa senão Eu quero só melhorar o produto com o x de frontend. Então, nesse caso, eu estou querendo é o que não foi tratado, porque a tela branca é 1 erro não tratado. Então assim, erros acontecem, né, nas aplicações. Evitamos em fazer 1 estresse, mas erros acontece. Mas não frontendi o erro tem que ser tratado Então se tem algum erro pelo menos que dá 1 tela sistema indisponível ou tente mais tenta novamente tem alguma tela de erro indicando que alguma coisa aconteceu errado tela branca é 1 coisa bem grave quando a gente fala de front end a bug crítico né crédito do aplicativo ou agendar transações para dias que não existem no mês e aqui eu coloco implementar validação no componente da da

**[05:35]** equipe limitando os dias de acordo com o mês selecionado e tratar a sessão da Candy de novo aqui é interessante ele indicou 1 correção 1 melhoria no front end porque não deixa eu tô por exemplo deixando ele colocar dia 31 de Fevereiro por exemplo e também né 1 ação 1 a sessão do backend porque ele está crachando com isso, com as informações, ele não vender crachá, deverá dar 1 erro 4, 4, 0 2, enfim, 1 erro de erro de input do usuário. O you inprovante, né, mede, então excesso de cliques para acessar e compartilhar o comprovante, porque o usuário ficou meio perdido, né? Então eu revisar o fluxo pós transação e cure 1 botão de acesso rápido ver compartilhar comprovante diretamente na tela de sucesso então nessa aula né porque nós vimos usando as backlog de melhorias do nosso produto. Lembrando que eu estou pegando 1 exemplo, utilizando a sua mlm, por exemplo, o germinar tem 1 jornada de contexto muito, muito grande, então eu consigo colocar aqui as opiniões e todas as reclamações do meu usuário no período grande e aí com isso eu consigo ter 1 backlog de no meu produto bem interessante Então essa é a aula de hoje e muito obrigado e até a próxima aula. Tchau tchau.

---

← [PREPARAÇÃO E SANITIZAÇÃO DE DATASETS](../m01/d05-m01-a04-preparacao-e-sanitizacao-de-datasets.md) · [PROMPT AS CODE & INTEGRAÇÃO](../m01/d05-m01-a06-prompt-as-code-integracao.md) →
